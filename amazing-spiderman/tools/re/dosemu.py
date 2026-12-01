"""Just enough DOS, BIOS and CGA around the Unicorn CPU emulator to boot SPIDEY.EXE headless.

It loads the MZ image, applies relocations and answers the calls the game makes: INT 21h file I/O, time and
vectors; INT 10h mode set; INT 16h keyboard; the CGA status port and the PIT. Timer ticks and keyboard
scancodes are injected as hardware interrupts between slices of instructions. CGA memory can be saved as a PNG.
Snapshots pickle the whole machine so a trace can restart from a known frame.

Only reads the files of your own copy of the game. Needs: pip install unicorn pillow
"""
import collections, os, pickle, struct
from unicorn import Uc, UcError, UC_ARCH_X86, UC_MODE_16, UC_HOOK_INTR, UC_HOOK_INSN, UC_HOOK_CODE
from unicorn.x86_const import *

LOAD = 0x1000                      # load segment of the image; the PSP sits 0x10 paragraphs below
DATA_SEG = 0x0FB3                  # the game's DS, relative to the image
CGA_PAL = [(0, 0, 0), (85, 255, 255), (255, 85, 255), (255, 255, 255)]
REGS = [UC_X86_REG_EAX, UC_X86_REG_EBX, UC_X86_REG_ECX, UC_X86_REG_EDX, UC_X86_REG_ESI, UC_X86_REG_EDI,
        UC_X86_REG_EBP, UC_X86_REG_ESP, UC_X86_REG_EIP, UC_X86_REG_EFLAGS, UC_X86_REG_CS, UC_X86_REG_DS,
        UC_X86_REG_ES, UC_X86_REG_SS]


class Machine:
    def __init__(self, game_dir):
        self.dir = game_dir
        self.u = u = Uc(UC_ARCH_X86, UC_MODE_16)
        u.mem_map(0, 0x110000)
        exe = open(self.path('SPIDEY.EXE'), 'rb').read()
        h = struct.unpack('<14H', exe[:28])
        u.mem_write(LOAD * 16, exe[h[4] * 16:])
        for i in range(h[3]):
            off, seg = struct.unpack('<HH', exe[h[12] + i * 4:h[12] + 4 + i * 4])
            a = (LOAD + seg) * 16 + off
            u.mem_write(a, struct.pack('<H', struct.unpack('<H', u.mem_read(a, 2))[0] + LOAD))
        psp = LOAD - 0x10
        u.mem_write(psp * 16, b'\xcd\x20' + bytes(254))
        for reg, v in ((UC_X86_REG_CS, h[11] + LOAD), (UC_X86_REG_IP, h[10]), (UC_X86_REG_SS, h[7] + LOAD),
                       (UC_X86_REG_SP, h[8]), (UC_X86_REG_DS, psp), (UC_X86_REG_ES, psp)):
            u.reg_write(reg, v)
        for v in range(256):       # every vector starts as an IRET stub at F000:2v
            u.mem_write(0xF0000 + v * 2, b'\xcf\x90')
            u.mem_write(v * 4, struct.pack('<HH', v * 2, 0xF000))
        self.files, self.nextfh = {}, 5
        self.keys, self.scan = collections.deque(), collections.deque()
        self.port60 = self.retrace = self.ticks = 0
        self.pit, self.mode, self.done, self.log = 0xFFFF, 3, False, []
        u.hook_add(UC_HOOK_INTR, self._int)
        u.hook_add(UC_HOOK_INSN, self._in, None, 1, 0, UC_X86_INS_IN)
        u.hook_add(UC_HOOK_INSN, self._out, None, 1, 0, UC_X86_INS_OUT)

    # helpers
    def path(self, name):
        for f in os.listdir(self.dir):
            if f.lower() == name.lower():
                return os.path.join(self.dir, f)
        return None

    def r(self, reg): return self.u.reg_read(reg)
    def w(self, reg, v): self.u.reg_write(reg, v)
    def ds(self, off, n=1): return bytes(self.u.mem_read((DATA_SEG + LOAD) * 16 + off, n))
    def set_ds(self, off, data): self.u.mem_write((DATA_SEG + LOAD) * 16 + off, bytes(data))
    def ip(self): return '%04x:%04x' % (self.r(UC_X86_REG_CS) - LOAD, self.r(UC_X86_REG_IP))

    def _cstr(self, seg, off):
        b = bytes(self.u.mem_read(seg * 16 + off, 80))
        return b.split(b'\0')[0].decode('latin1')

    def _cf(self, on):
        f = self.r(UC_X86_REG_EFLAGS)
        self.w(UC_X86_REG_EFLAGS, f | 1 if on else f & ~1)

    def _int(self, u, no, _):
        ax = self.r(UC_X86_REG_AX); ah = ax >> 8
        if no == 0x21:
            ds, dx, bx, cx = (self.r(x) for x in (UC_X86_REG_DS, UC_X86_REG_DX, UC_X86_REG_BX, UC_X86_REG_CX))
            if ah == 0x3D:
                name = self._cstr(ds, dx); p = self.path(name)
                if not p:
                    self.log.append(('open-fail', name)); self.w(UC_X86_REG_AX, 2); self._cf(1); return
                fh = self.nextfh; self.nextfh += 1
                self.files[fh] = [open(p, 'rb').read(), 0, name]
                self.w(UC_X86_REG_AX, fh); self._cf(0); self.log.append(('open', name))
            elif ah == 0x3C:
                fh = self.nextfh; self.nextfh += 1
                self.files[fh] = [b'', 0, self._cstr(ds, dx)]; self.w(UC_X86_REG_AX, fh); self._cf(0)
            elif ah == 0x3F:
                f = self.files[bx]; data = f[0][f[1]:f[1] + cx]; f[1] += len(data)
                u.mem_write(ds * 16 + dx, data); self.w(UC_X86_REG_AX, len(data)); self._cf(0)
                self.log.append(('read', f[2], len(data), '%04x:%04x' % (ds - LOAD, dx)))
            elif ah == 0x40:
                self.w(UC_X86_REG_AX, cx); self._cf(0)      # writes (high scores) are dropped
            elif ah == 0x3E:
                self.files.pop(bx, None); self._cf(0)
            elif ah == 0x42:
                f = self.files[bx]; f[1] = [0, f[1], len(f[0])][ax & 0xFF] + ((cx << 16) | dx)
                self.w(UC_X86_REG_AX, f[1] & 0xFFFF); self.w(UC_X86_REG_DX, f[1] >> 16); self._cf(0)
            elif ah == 0x2C:                                  # time of day, derived from the 18.2 Hz tick count
                cs = int(self.ticks * 100 / 18.2065); s = cs // 100
                self.w(UC_X86_REG_CX, (12 << 8) | (s // 60 % 60)); self.w(UC_X86_REG_DX, ((s % 60) << 8) | (cs % 100))
            elif ah == 0x09:
                self.log.append(('print', self._cstr(ds, dx).split('$')[0]))
            elif ah == 0x25:
                u.mem_write((ax & 0xFF) * 4, struct.pack('<HH', dx, ds))
            elif ah == 0x35:
                o, s = struct.unpack('<HH', u.mem_read((ax & 0xFF) * 4, 4))
                self.w(UC_X86_REG_BX, o); self.w(UC_X86_REG_ES, s)
            elif ah in (0x00, 0x4C):
                self.done = True; u.emu_stop()
            else:
                self.log.append(('int21', hex(ah)))
        elif no == 0x10:
            if ah == 0x00: self.mode = ax & 0xFF
            elif ah == 0x0F: self.w(UC_X86_REG_AX, (80 << 8) | self.mode); self.w(UC_X86_REG_BX, 0)
        elif no == 0x16:
            if ah in (0x00, 0x10):
                self.w(UC_X86_REG_AX, self.keys.popleft() if self.keys else 0)
            elif ah in (0x01, 0x11):
                f = self.r(UC_X86_REG_EFLAGS)
                if self.keys: self.w(UC_X86_REG_AX, self.keys[0]); self.w(UC_X86_REG_EFLAGS, f & ~0x40)
                else: self.w(UC_X86_REG_EFLAGS, f | 0x40)
            elif ah == 0x02: self.w(UC_X86_REG_AX, 0)
        elif no == 0x11:
            self.w(UC_X86_REG_AX, 0x0020)
        elif no == 0x20:
            self.done = True; u.emu_stop()

    def _in(self, u, port, size, _):
        if port == 0x3DA: self.retrace ^= 9; return self.retrace       # toggles display-enable and vertical retrace
        if port == 0x60: return self.port60
        if port == 0x40: self.pit = (self.pit - 0x137) & 0xFFFF; return self.pit & 0xFF
        if port == 0x201: return 0xF0                                   # no joystick
        return 0 if port == 0x61 else 0xFF

    def _out(self, u, port, size, value, _):
        pass

    def _push(self, v):
        sp = (self.r(UC_X86_REG_SP) - 2) & 0xFFFF
        self.w(UC_X86_REG_SP, sp); self.u.mem_write(self.r(UC_X86_REG_SS) * 16 + sp, struct.pack('<H', v))

    def irq(self, vector):
        """Deliver a hardware interrupt if interrupts are enabled and the game hooked the vector."""
        o, s = struct.unpack('<HH', self.u.mem_read(vector * 4, 4))
        if s == 0xF000 or not self.r(UC_X86_REG_EFLAGS) & 0x200:
            return False
        self._push(self.r(UC_X86_REG_EFLAGS) & 0xFFFF); self._push(self.r(UC_X86_REG_CS)); self._push(self.r(UC_X86_REG_IP))
        self.w(UC_X86_REG_EFLAGS, self.r(UC_X86_REG_EFLAGS) & ~0x200)
        self.w(UC_X86_REG_CS, s); self.w(UC_X86_REG_IP, o)
        return True

    def run(self, n):
        try:
            self.u.emu_start(self.r(UC_X86_REG_CS) * 16 + self.r(UC_X86_REG_IP), 0xFFFFFFFF, count=n)
        except UcError as e:
            self.log.append(('cpu-error', str(e), self.ip())); self.done = True

    def tick(self):
        """One 18.2 Hz BIOS tick: bump 0040:006C, then feed a queued scancode (IRQ1) and the timer (IRQ0)."""
        self.ticks += 1
        t = struct.unpack('<I', self.u.mem_read(0x46C, 4))[0] + 1
        self.u.mem_write(0x46C, struct.pack('<I', t))
        if self.scan and self.r(UC_X86_REG_EFLAGS) & 0x200:
            self.port60 = self.scan.popleft(); self.irq(9)
        self.irq(8)

    def screen(self, path, scale=2):
        from PIL import Image
        vram = bytes(self.u.mem_read(0xB8000, 0x4000))
        im = Image.new('RGB', (320, 200)); px = im.load()
        for y in range(200):
            row = (y & 1) * 0x2000 + (y >> 1) * 80
            for x in range(80):
                b = vram[row + x]
                for i in range(4): px[x * 4 + i, y] = CGA_PAL[(b >> (6 - 2 * i)) & 3]
        im.resize((320 * scale, 200 * scale), Image.NEAREST).save(path)

    def save(self, path):
        pickle.dump(dict(mem=bytes(self.u.mem_read(0, 0x110000)), regs=[self.r(x) for x in REGS], ticks=self.ticks,
                         files=self.files, retrace=self.retrace, pit=self.pit, log=self.log), open(path, 'wb'))

    @classmethod
    def load(cls, game_dir, path):
        st = pickle.load(open(path, 'rb')); m = cls(game_dir)
        m.u.mem_write(0, st['mem'])
        for reg, v in zip(REGS, st['regs']): m.w(reg, v)
        for k in ('ticks', 'files', 'retrace', 'pit', 'log'): setattr(m, k, st[k])
        return m


class Frames:
    """Steps the game one frame at a time: stops just after the frame-rate wait in the main loop (2ce9:0357)."""
    FRAME_IP = 0x0357

    def __init__(self, m):
        self.m, self.frame, self._hit, self._skip = m, 0, False, False
        a = (0x2CE9 + LOAD) * 16 + self.FRAME_IP
        m.u.hook_add(UC_HOOK_CODE, self._hook, None, a, a)

    def _hook(self, u, addr, size, _):
        if self._skip:
            self._skip = False; return
        self.frame += 1; self._hit = self._skip = True; u.emu_stop()

    def step(self, held=()):
        """Hold the given scancodes for one frame (written straight into the game's key-state table)."""
        table = bytearray(128)
        for k in held: table[k] = 0xFF
        self.m.set_ds(0x968A, table)
        self._hit, n = False, 0
        while not self._hit and n < 400 and not self.m.done:
            self.m.run(3000); n += 1
            if n % 7 == 0: self.m.tick()

    def actor(self, i=0):
        a = self.m.ds(0x92B2 + i * 0x32, 0x32)
        x = struct.unpack('<h', a[1:3])[0]; vx, vy = struct.unpack('<bb', a[0x18:0x1A])
        return dict(x=x, y=a[3], ori=a[4], anim=a[5], state=struct.unpack('<H', a[0x12:0x14])[0], vx=vx, vy=vy,
                    room=self.m.ds(0x7F)[0], raw=a)
