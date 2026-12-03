#!/usr/bin/env python3
"""Reverse-engineering helpers for your own copy of The Amazing Spider-Man (DOS, 1990, CGA build).

  spidey_re.py disasm  [-o listing.asm]        recursive-descent disassembly of SPIDEY.EXE (needs capstone)
  spidey_re.py states  [ADDR ...]              dump Spidey's movement scripts as a state graph (no deps)
  spidey_re.py boot    [-o ingame.pkl]         boot headless to the first room and save a snapshot (unicorn, pillow)
  spidey_re.py trace   PLAN [--from ingame.pkl] step frames holding keys and print Spidey's position each frame

PLAN is a list of KEYS*FRAMES separated by spaces, keys from R L U D F (fire), '.' for none:
  spidey_re.py trace "R*12 .*3 U*2 .*12 RU*3"

--game DIR points at the folder with SPIDEY.EXE (default $SPIDEY_DIR or ./game). Output goes to ./out.
Nothing from the original is written into the repository; keep the outputs local.
"""
import argparse, os, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SCAN = {'R': 0x4D, 'L': 0x4B, 'U': 0x48, 'D': 0x50, 'F': 0x39}
DS_FILE_OFF = 0xFB30  # data segment, as an offset into the load image


def exe_image(game):
    from dosemu import Machine
    p = Machine.path(type('x', (), {'dir': game})(), 'SPIDEY.EXE')
    if not p: sys.exit(f'SPIDEY.EXE not found in {os.path.abspath(game)} (use --game DIR or SPIDEY_DIR)')
    d = open(p, 'rb').read()
    return d, d[struct.unpack('<H', d[8:10])[0] * 16:]


def cmd_disasm(a):
    from capstone import Cs, CS_ARCH_X86, CS_MODE_16
    from capstone.x86 import X86_OP_IMM, X86_GRP_JUMP, X86_GRP_CALL
    exe, img = exe_image(a.game)
    hdr = struct.unpack('<14H', exe[:28])
    md = Cs(CS_ARCH_X86, CS_MODE_16); md.detail = True
    seen, labels, funcs = {}, {}, set()
    work = [(hdr[11], hdr[10])]; funcs.add(work[0])
    for s in a.seed or []:
        seg, off = (int(x, 16) for x in s.split(':')); work.append((seg, off)); funcs.add((seg, off))
    while work:
        seg, off = work.pop()
        while True:
            lin = seg * 16 + off
            if lin in seen or lin >= len(img): break
            ins = next(md.disasm(img[lin:lin + 16], off), None)
            if ins is None: break
            seen[lin] = (seg, ins); m, ops = ins.mnemonic, ins.operands
            if ins.group(X86_GRP_JUMP) or ins.group(X86_GRP_CALL):
                if m in ('lcall', 'ljmp') and len(ops) == 2:
                    t = (ops[0].imm, ops[1].imm); work.append(t); funcs.add(t); labels.setdefault(t, []).append((seg, off))
                elif ops and ops[0].type == X86_OP_IMM:
                    t = (seg, ops[0].imm & 0xFFFF); work.append(t); labels.setdefault(t, []).append((seg, off))
                    if m == 'call': funcs.add(t)
                if m in ('jmp', 'ljmp'): break
            if m in ('ret', 'retf', 'iret', 'hlt'): break
            off += ins.size
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    with open(a.out, 'w') as f:
        last = None
        for lin in sorted(seen):
            seg, ins = seen[lin]; k = (seg, ins.address)
            if last is not None and lin != last: f.write('\n')
            if k in labels or k in funcs:
                xr = ' '.join('%04x:%04x' % x for x in labels.get(k, [])[:6])
                f.write(f'\n{"FUNC" if k in funcs else "L"}_{seg:04x}_{ins.address:04x}:   ; xref {xr}\n')
            f.write(f'  {seg:04x}:{ins.address:04x}  {ins.bytes.hex():<14} {ins.mnemonic} {ins.op_str}\n')
            last = lin + ins.size
    print(f'{len(seen)} instructions -> {a.out}')


def cmd_states(a):
    _, img = exe_image(a.game)
    D = img[DS_FILE_OFF:]
    s8 = lambda v: v - 256 if v > 127 else v
    w = lambda p: struct.unpack('<H', D[p:p + 2])[0]

    def probes(p):
        out = []
        while D[p] != 0x80: out.append((s8(D[p]), s8(D[p + 1]), s8(D[p + 2]))); p += 3
        return out, p + 1

    def parse(p):
        st = {'flags': D[p]}; p += 1
        st['probes'], p = probes(p)
        st['fallback'] = w(p); p += 2
        if st['flags'] & 2: p += 2
        st['enter'] = (s8(D[p]), s8(D[p + 1])); p += 2
        steps = []
        while D[p] != 0x80:
            an, dx, dy, ori = D[p], s8(D[p + 1]), s8(D[p + 2]), D[p + 3]; p += 4
            if st['flags'] & 2: p += 2
            _, p = probes(p)
            steps.append((an, dx, dy, ori))
        p += 1
        st['steps'], t = steps, w(p)
        st['next'] = w(p + 2)
        if D[t] != 0xFF: st['goto'] = t
        else:
            st['trans'], q = [], t + 1
            while D[q] != 0xFF: st['trans'].append((D[q], w(q + 1))); q += 3
        return st

    todo, seen = [int(x, 16) for x in (a.addr or ['9b5e'])], {}
    while todo:
        p = todo.pop()
        if p in seen or not 0x9000 <= p < 0xB000 or D[p] == 0xFF: continue
        try: seen[p] = s = parse(p)
        except IndexError: continue
        todo += [s['fallback']] + [t for _, t in s.get('trans', [])] + ([s['goto']] if 'goto' in s else [])
    for p in sorted(seen):
        s = seen[p]
        print(f"{p:04x} flags={s['flags']:02x} enter={s['enter']} probes={s['probes']} blocked->{s['fallback']:04x}")
        print('     steps ' + ' '.join(f'[anim {an:02x} {dx:+d},{dy:+d} o{ori:x}]' for an, dx, dy, ori in s['steps']))
        if 'goto' in s: print(f"     then {s['goto']:04x}")
        else: print('     on ' + ' '.join(f'{c:02x}->{t:04x}' for c, t in s['trans']))


def boot(game):
    from dosemu import Machine
    m = Machine(game)
    # video menu: 4 = CGA; language: 1 = English; main menu: hold 1 = play
    for i in range(800):
        if i == 5: m.keys.append(0x0534)
        if i == 120: m.keys.append(0x0231)
        if i == 200: m.scan.append(0x02)
        if i == 260: m.scan.append(0x82)
        m.run(20000); m.tick()
        if m.done: sys.exit(f'game exited early: {m.log[-3:]}')
    return m


def cmd_boot(a):
    m = boot(a.game)
    os.makedirs('out', exist_ok=True)
    m.save(a.out); m.screen('out/boot.png')
    print(f'room {m.ds(0x7F)[0]}; snapshot {a.out}; screen out/boot.png')


def cmd_trace(a):
    from dosemu import Machine, Frames
    m = Machine.load(a.game, a.snapshot) if os.path.exists(a.snapshot) else boot(a.game)
    f = Frames(m); plan = []
    for tok in a.plan.split():
        keys, _, n = tok.partition('*')
        plan += [tuple(SCAN[k] for k in keys.upper() if k in SCAN)] * int(n or 1)
    os.makedirs('out', exist_ok=True)
    for i, held in enumerate(plan):
        f.step(held); s = f.actor()
        name = ''.join(k for k, v in SCAN.items() if v in held) or '.'
        print(f"{i:3d} {name:4s} x={s['x']:4d} y={s['y']:4d} ori={s['ori']} anim={s['anim']:02x} state={s['state']:04x} room={s['room']}")
        if a.shots and i % a.shots == 0: m.screen(f'out/trace_{i:03d}.png')
    if a.save: m.save(a.save)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--game', default=os.environ.get('SPIDEY_DIR', 'game'), help='folder with SPIDEY.EXE and data files')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('disasm'); p.add_argument('-o', '--out', default='out/listing.asm'); p.add_argument('--seed', nargs='*', help='extra entry points SEG:OFF')
    p = sub.add_parser('states'); p.add_argument('addr', nargs='*', help='script addresses in the data segment (hex)')
    p = sub.add_parser('boot'); p.add_argument('-o', '--out', default='out/ingame.pkl')
    p = sub.add_parser('trace'); p.add_argument('plan'); p.add_argument('--from', dest='snapshot', default='out/ingame.pkl')
    p.add_argument('--shots', type=int, default=0, help='save a screenshot every N frames'); p.add_argument('--save', help='snapshot to write at the end')
    a = ap.parse_args()
    {'disasm': cmd_disasm, 'states': cmd_states, 'boot': cmd_boot, 'trace': cmd_trace}[a.cmd](a)


if __name__ == '__main__':
    main()
