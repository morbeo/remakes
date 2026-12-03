#!/usr/bin/env python3
"""Read the game tables out of your own copy of Liero 1.33-1.36 (LIERO.EXE, LIERO.CHR, LIERO.SND).

Nothing from the original is stored in this repository; this script only reads the files you point it at.

Usage:
  python3 liero/tools/liero_re.py dump                  # every table as JSON on stdout
  python3 liero/tools/liero_re.py weapons               # weapon table as Markdown
  python3 liero/tools/liero_re.py constants             # physics constants (raw 16.16 and per-second)
  python3 liero/tools/liero_re.py masks                 # dirt-effect masks: size and radius of each
  python3 liero/tools/liero_re.py sprites --out out     # out/large.png, out/small.png, out/masks.png
  python3 liero/tools/liero_re.py sounds [--out out]    # list LIERO.SND, optionally write WAV files
  python3 liero/tools/liero_re.py js                    # compact JS weapon table for the remake

Options:
  --dir PATH   folder with LIERO.EXE (default: $LIERO_DIR, else the current folder)

The data is laid out as parallel arrays (one array per field, 40 weapons, 24 particle types, 14 special objects)
in LIERO.EXE's data segment. The file offsets match the ones OpenLiero's TC tool uses (src/tc_tool/common_exereader.cpp);
see liero/RE.md for what each field does at run time.
"""
import argparse, json, math, os, struct, sys, zlib
from pathlib import Path

FPS = 70           # the game logic runs at 70 frames per second
ONE = 65536        # positions and speeds are 16.16 fixed point

# ---- constants: (name, kind, offsets) -------------------------------------------------------------------------
# kind s24: low 16 bits at off[0], signed high byte at off[1] (the value is built from two instruction operands)
# kind s32: low word at off[0], signed high word at off[1]
CONSTANTS = [
    ("NRInitialLength", "s32", (0x32D7, 0x32DD)), ("NRAttachLength", "s32", (0xA679, 0xA67F)),
    ("MinBounceUp", "s24", (0x3B7D, 0x3B74)), ("MinBounceDown", "s24", (0x3B00, 0x3AF7)),
    ("MinBounceLeft", "s24", (0x3A83, 0x3A7A)), ("MinBounceRight", "s24", (0x3A06, 0x39FD)),
    ("WormGravity", "s24", (0x3BDE, 0x3BD7)), ("WalkVelLeft", "s24", (0x3F97, 0x3F9D)),
    ("MaxVelLeft", "s24", (0x3F8C, 0x3F83)), ("WalkVelRight", "s24", (0x4018, 0x401E)),
    ("MaxVelRight", "s24", (0x400D, 0x4004)), ("JumpForce", "s24", (0x3327, 0x332D)),
    ("MaxAimVelLeft", "s24", (0x30F2, 0x30E9)), ("AimAccLeft", "s24", (0x30FD, 0x3103)),
    ("MaxAimVelRight", "s24", (0x311A, 0x3111)), ("AimAccRight", "s24", (0x3125, 0x312B)),
    ("NinjaropeGravity", "s24", (0xA895, 0xA89B)), ("NRMinLength", "s24", (0x3206, 0x31FD)),
    ("NRMaxLength", "s24", (0x3229, 0x3220)), ("BonusGravity", "s24", (0x72C3, 0x72C9)),
    ("BObjGravity", "s24", (0x744A, 0x7450)),
    ("WormFricMult", "s16", (0x39BD,)), ("WormFricDiv", "s16", (0x39C7,)),
    ("WormMinSpawnDistLast", "s16", (0x242E,)), ("WormMinSpawnDistEnemy", "s16", (0x244B,)),
    ("WormSpawnRectX", "s16", (0x4913,)), ("WormSpawnRectY", "s16", (0x4925,)),
    ("WormSpawnRectW", "s16", (0x490B,)), ("WormSpawnRectH", "s16", (0x491D,)),
    ("AimFricMult", "s16", (0x3003,)), ("AimFricDiv", "s16", (0x300D,)),
    ("NRThrowVelX", "s16", (0x329B,)), ("NRThrowVelY", "s16", (0x32BF,)),
    ("NRForceShlX", "s16", (0xA8AD,)), ("NRForceDivX", "s16", (0xA8B7,)),
    ("NRForceShlY", "s16", (0xA8DA,)), ("NRForceDivY", "s16", (0xA8E4,)),
    ("NRForceLenShl", "s16", (0xA91E,)), ("BonusBounceMul", "s16", (0x731F,)),
    ("BonusBounceDiv", "s16", (0x7329,)), ("BonusFlickerTime", "s16", (0x87B8,)),
    ("BonusDropChance", "s16", (0xBECA,)), ("SplinterLarpaVelDiv", "s16", (0x677D,)),
    ("SplinterCracklerVelDiv", "s16", (0x67D0,)), ("BonusSpawnRectW", "s16", (0x2311,)),
    ("BonusSpawnRectH", "s16", (0x231F,)), ("BloodLimit", "u16", (0xE686,)),
    ("AimMaxRight", "u8", (0x3030,)), ("AimMinRight", "u8", (0x304A,)),
    ("AimMaxLeft", "u8", (0x3066,)), ("AimMinLeft", "u8", (0x3080,)),
    ("BonusExplodeRisk", "u8", (0x2DB2,)), ("BonusHealthVar", "u8", (0x2D56,)),
    ("BonusMinHealth", "u8", (0x2D5D,)), ("LaserWeapon", "u8", (0x7255,)),
    ("FirstBloodColour", "u8", (0x2388,)), ("NumBloodColours", "u8", (0x2381,)),
    ("NRPullVel", "s8", (0x31D0,)), ("NRReleaseVel", "s8", (0x31F0,)),
]

# ---- per-weapon parallel arrays (40 entries each). "-1" means the stored byte is index+1 (0 = none) ----------
W_BLOCK1 = (112806, [("detectDistance", "u8"), ("affectByWorm", "bool"), ("blowAway", "u8")])
W_BLOCK2 = (112966, [
    ("gravity", "s16"), ("shadow", "bool"), ("laserSight", "bool"), ("launchSound", "u8-1"), ("loopSound", "bool"),
    ("exploSound", "u8-1"), ("speed", "s16"), ("addSpeed", "s16"), ("distribution", "s16"), ("parts", "u8"),
    ("recoil", "u8"), ("multSpeed", "s16"), ("delay", "s16"), ("loadingTime", "s16"), ("ammo", "u8"),
    ("createOnExp", "u8-1"), ("dirtEffect", "u8-1"), ("leaveShells", "u8"), ("leaveShellDelay", "u8"),
    ("playReloadSound", "bool"), ("wormExplode", "bool"), ("explGround", "bool"), ("wormCollide", "u8"),
    ("fireCone", "u8"), ("collideWithObjects", "bool"), ("affectByExplosions", "bool"), ("bounce", "u8"),
    ("timeToExplo", "s16"), ("timeToExploV", "s16"), ("hitDamage", "u8"), ("bloodOnHit", "u8"),
    ("startFrame", "s16"), ("numFrames", "u8"), ("loopAnim", "bool"), ("shotType", "u8"), ("colorBullets", "u8"),
    ("splinterAmount", "u8"), ("splinterColour", "u8"), ("splinterType", "u8-1"), ("splinterScatter", "u8"),
    ("objTrailType", "u8-1"), ("objTrailDelay", "u8"), ("partTrailType", "u8"), ("partTrailObj", "u8-1"),
    ("partTrailDelay", "u8"),
])
W_NAMES = 0x1B676          # 40 Pascal strings in 14-byte fields

N_BLOCK = (111430, [
    ("detectDistance", "u8"), ("gravity", "s16"), ("speed", "s16"), ("speedV", "s16"), ("distribution", "s16"),
    ("blowAway", "u8"), ("bounce", "u8"), ("hitDamage", "u8"), ("wormExplode", "bool"), ("explGround", "bool"),
    ("wormDestroy", "bool"), ("bloodOnHit", "u8"), ("startFrame", "u8"), ("numFrames", "u8"), ("drawOnMap", "bool"),
    ("colorBullets", "u8"), ("createOnExp", "u8-1"), ("affectByExplosions", "bool"), ("dirtEffect", "u8-1"),
    ("splinterAmount", "u8"), ("splinterColour", "u8"), ("splinterType", "u8-1"), ("bloodTrail", "bool"),
    ("bloodTrailDelay", "u8"), ("leaveObj", "u8-1"), ("leaveObjDelay", "u8"), ("timeToExplo", "s16"),
    ("timeToExploV", "s16"),
])
N_NAMES = ["worm 1 parts", "worm 2 parts", "dirt crumb", "small particle", "medium particle", "large particle",
           "blood", "shell case", "cluster bomblet", "large nuke", "rain bullet", "small nuke", "napalm fireball",
           "dirt clod", "banana bomblet", "hopper 1", "hopper 2", "hopper 3", "hopper 4", "hopper 5", "flag 1",
           "flag 2", "hopper 6", "hopper 7"]

S_BLOCK1 = (115218, [("startSound", "u8-1"), ("numSounds", "u8"), ("animDelay", "u8"), ("startFrame", "u8"),
                     ("numFrames", "u8"), ("detectRange", "u8"), ("damage", "u8"), ("blowAway", "s32")])
S_BLOCK2 = (115368, [("shadow", "bool"), ("shake", "u8"), ("flash", "u8"), ("dirtEffect", "u8-1")])
S_NAMES = ["large explosion", "medium explosion", "small explosion", "rain smoke", "zap flash", "nuke smoke",
           "flashing pixel", "spawn flash", "small explosion (silent)", "tiny explosion (silent)",
           "medium explosion (smaller)", "large explosion (smaller)", "medium explosion (bigger)", "unused"]

PALETTE = 132774           # 256 x RGB, 6 bits per channel
MATERIALS = 0x1C2E0        # 5 bitsets of 256 bits: dirt, dirt2, rock, background, see-shadow
MAT_WORM = 0x1AEA8         # 6th bitset: worm pixels
TEXTURES = {"nDrawBack": (0x1C208, "bool"), "mFrame": (0x1C1EA, "u8"), "sFrame": (0x1C1F4, "u8"), "rFrame": (0x1C1FE, "u8")}
BONUS_TIMERS = 0x1C1E2     # [frame][min, range] u16
AI_PARAMS = 0x1AEEE + 2    # 2 x 7 u16: toggle odds per control, indexed [pressed][control]


class Exe:
    def __init__(self, path):
        self.b = Path(path).read_bytes()
        if self.b[:2] != b"MZ":
            sys.exit(f"{path}: not an MZ executable")

    def read(self, kind, off):
        b = self.b
        if kind in ("u8", "u8-1", "bool"):
            v = b[off]
            return v - 1 if kind == "u8-1" else (v != 0 if kind == "bool" else v), off + 1
        if kind == "s8":
            return struct.unpack_from("<b", b, off)[0], off + 1
        if kind == "s16":
            return struct.unpack_from("<h", b, off)[0], off + 2
        if kind == "u16":
            return struct.unpack_from("<H", b, off)[0], off + 2
        if kind == "s32":
            return struct.unpack_from("<i", b, off)[0], off + 4
        raise ValueError(kind)

    def arrays(self, block, n):
        off, fields = block
        rows = [dict() for _ in range(n)]
        for name, kind in fields:
            for r in rows:
                r[name], off = self.read(kind, off)
        return rows, off

    def pascal(self, off, field=None):
        n = self.b[off]
        return self.b[off + 1: off + 1 + n].decode("latin-1")


def const(exe, kind, offs):
    b = exe.b
    if kind == "s24":
        return struct.unpack_from("<H", b, offs[0])[0] + (struct.unpack_from("<b", b, offs[1])[0] << 16)
    if kind == "s32":
        return struct.unpack_from("<H", b, offs[0])[0] + (struct.unpack_from("<h", b, offs[1])[0] << 16)
    return exe.read(kind, offs[0])[0]


def load(d):
    exe = Exe(d / "LIERO.EXE")
    out = {"constants": {n: const(exe, k, o) for n, k, o in CONSTANTS}}
    w1, _ = exe.arrays(W_BLOCK1, 40)
    w2, _ = exe.arrays(W_BLOCK2, 40)
    weapons = []
    for i in range(40):
        w = {"id": i, "name": exe.pascal(W_NAMES + 14 * i)}
        w.update(w1[i]); w.update(w2[i])
        weapons.append(w)
    out["weapons"] = weapons
    out["weaponOrder"] = sorted(range(40), key=lambda i: weapons[i]["name"])
    n, _ = exe.arrays(N_BLOCK, 24)
    for i, r in enumerate(n):
        r["id"], r["label"] = i, N_NAMES[i]
    out["nobjects"] = n
    s1, _ = exe.arrays(S_BLOCK1, 14)
    s2, _ = exe.arrays(S_BLOCK2, 14)
    out["sobjects"] = [dict(id=i, label=S_NAMES[i], **s1[i], **s2[i]) for i in range(14)]
    tex = [dict() for _ in range(9)]
    for name, (off, kind) in TEXTURES.items():
        for t in tex:
            t[name], off = exe.read(kind, off)
    out["textures"] = tex
    out["bonusTimers"] = [[struct.unpack_from("<H", exe.b, BONUS_TIMERS + 2 * (2 * i + j))[0] for i in range(2)] for j in range(2)]
    out["bonusSObjects"] = [exe.b[0x1C1E0] - 1, exe.b[0x1C1E1] - 1]
    out["aiParams"] = [[struct.unpack_from("<H", exe.b, AI_PARAMS + 2 * (7 * i + j))[0] for j in range(7)] for i in range(2)]
    out["palette"] = [[(exe.b[PALETTE + 3 * i + c] & 63) * 255 // 63 for c in range(3)] for i in range(256)]
    flags = [0] * 256
    for bit in range(5):
        bits = exe.b[MATERIALS + 32 * bit: MATERIALS + 32 * bit + 32]
        for j in range(256):
            flags[j] |= ((bits[j >> 3] >> (j & 7)) & 1) << bit
    bits = exe.b[MAT_WORM: MAT_WORM + 32]
    for j in range(256):
        flags[j] |= ((bits[j >> 3] >> (j & 7)) & 1) << 5
    out["materials"] = flags
    return out


def chr_sprites(d):
    """LIERO.CHR: 10-byte header, 110 16x16, 4 bytes, 130 7x7, 4 bytes, 26 4x4. Stored column by column."""
    b = (d / "LIERO.CHR").read_bytes()
    off = 10
    sets = {}
    for name, size, count in (("large", 16, 110), ("small", 7, 130), ("text", 4, 26)):
        spr = []
        for _ in range(count):
            px = [0] * (size * size)
            for x in range(size):
                for y in range(size):
                    px[y * size + x] = b[off]; off += 1
            spr.append(px)
        sets[name] = (size, spr)
        off += 4
    return sets


def png(path, w, h, rgb_rows):
    raw = b"".join(b"\0" + bytes(r) for r in rgb_rows)
    def chunk(t, data):
        return struct.pack(">I", len(data)) + t + data + struct.pack(">I", zlib.crc32(t + data) & 0xffffffff)
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def sheet(path, size, sprites, pal, cols=16, scale=2):
    rows = (len(sprites) + cols - 1) // cols
    W, H = cols * (size + 1) * scale, rows * (size + 1) * scale
    img = [[255] * (W * 3) for _ in range(H)]
    for i, s in enumerate(sprites):
        ox, oy = (i % cols) * (size + 1) * scale, (i // cols) * (size + 1) * scale
        for y in range(size):
            for x in range(size):
                c = pal[s[y * size + x]]
                for sy in range(scale):
                    for sx in range(scale):
                        p = (ox + x * scale + sx) * 3
                        img[oy + y * scale + sy][p:p + 3] = c
    png(path, W, H, img)


def mask_stats(d, data):
    large = chr_sprites(d)["large"][1]
    rows = []
    for i, t in enumerate(data["textures"]):
        m = large[t["mFrame"]]
        clear = [(k % 16, k // 16) for k, v in enumerate(m) if v in (6, 10)]
        edge = sum(1 for v in m if v in (1, 2))
        r = math.sqrt(len(clear) / math.pi) if clear else 0
        rows.append(dict(effect=i, mask=t["mFrame"], adds=not t["nDrawBack"], cleared=len(clear), edge=edge,
                         radius=round(r, 2), texture=t["sFrame"], variants=t["rFrame"]))
    return rows


def sounds(d):
    b = (d / "LIERO.SND").read_bytes()
    n = struct.unpack_from("<H", b, 0)[0]
    out = []
    for i in range(n):
        name, off, ln = struct.unpack_from("<8sII", b, 2 + 16 * i)
        out.append((i, name.rstrip(b"\0").decode("latin-1"), off, ln))
    return b, out


# Names used in the remake where the original's is a brand or too distinctive.
RENAME = {"CHIQUITA BOMB": "FRUIT BOMB", "ZIMM": "RICOCHET", "LARPA": "SPLITTER", "BOUNCY LARPA": "BOUNCY SPLITTER",
          "HELLRAIDER": "RAINMAKER", "GRASSHOPPER": "HOPPER", "RB RAMPAGE": "RUBBER RAMPAGE", "GREENBALL": "SLIMEBALL"}


def to_js(d, data):
    """The tables the remake embeds: weapon, particle and explosion arrays, constants, colours, hole radii."""
    def table(rows, keys):
        return {"k": keys, "r": [[int(r[k]) for k in keys] for r in rows]}
    wkeys = [k for k, _ in W_BLOCK1[1]] + [k for k, _ in W_BLOCK2[1]]
    nkeys = [k for k, _ in N_BLOCK[1]]
    skeys = [k for k, _ in S_BLOCK1[1]] + [k for k, _ in S_BLOCK2[1]]
    used = sorted({w["colorBullets"] for w in data["weapons"]} | {w["splinterColour"] for w in data["weapons"]}
                  | {n["colorBullets"] for n in data["nobjects"]} | {n["splinterColour"] for n in data["nobjects"]})
    used = sorted(set(used) | {c - 1 for c in used if c})
    hex_ = lambda c: "#%02x%02x%02x" % tuple(c)
    out = {
        "names": [RENAME.get(w["name"], w["name"]) for w in data["weapons"]],
        "W": table(data["weapons"], wkeys), "N": table(data["nobjects"], nkeys), "S": table(data["sobjects"], skeys),
        "C": data["constants"], "bonusTimers": data["bonusTimers"], "bonusSObjects": data["bonusSObjects"],
        "col": {str(i): hex_(data["palette"][i]) for i in used if i},
        "holes": [r["radius"] for r in mask_stats(d, data)], "adds": [r["adds"] for r in mask_stats(d, data)],
    }
    return "const LDATA = " + json.dumps(out, separators=(",", ":")) + ";"


def per_sec(v, frames=FPS):
    return v / ONE * frames


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["dump", "weapons", "constants", "masks", "sprites", "sounds", "js"])
    ap.add_argument("--dir", default=os.environ.get("LIERO_DIR", "."), help="folder with LIERO.EXE (default: $LIERO_DIR or .)")
    ap.add_argument("--out", help="output folder for sprites / sounds")
    a = ap.parse_args()
    d = Path(a.dir)
    if not (d / "LIERO.EXE").is_file():
        sys.exit(f"LIERO.EXE not found in {d.resolve()}; pass --dir or set LIERO_DIR")
    data = load(d)

    if a.cmd == "dump":
        json.dump({k: v for k, v in data.items() if k != "palette"}, sys.stdout, indent=1)
        print()
    elif a.cmd == "constants":
        for k, v in data["constants"].items():
            kind = next(t for n, t, _ in CONSTANTS if n == k)
            extra = f"   = {v / ONE:.4f} px/frame" if kind in ("s24", "s32") else ""
            print(f"{k:24} {v:>10}{extra}")
    elif a.cmd == "weapons":
        cols = ["name", "speed", "gravity", "parts", "distribution", "delay", "ammo", "loadingTime", "hitDamage",
                "blowAway", "recoil", "bounce", "timeToExplo", "createOnExp", "dirtEffect", "splinterAmount", "splinterType", "shotType"]
        print("| # | " + " | ".join(cols) + " |")
        print("|---" * (len(cols) + 1) + "|")
        for i in data["weaponOrder"]:
            w = data["weapons"][i]
            print(f"| {i} | " + " | ".join(str(w[c]) for c in cols) + " |")
    elif a.cmd == "masks":
        for r in mask_stats(d, data):
            print(r)
    elif a.cmd == "sprites":
        out = Path(a.out or "out"); out.mkdir(parents=True, exist_ok=True)
        pal = data["palette"]
        for name, (size, spr) in chr_sprites(d).items():
            sheet(out / f"{name}.png", size, spr, pal)
        print(f"wrote {out}/large.png, small.png, text.png")
    elif a.cmd == "sounds":
        b, lst = sounds(d)
        for i, name, off, ln in lst:
            print(f"{i:3} {name:8} {ln:7} bytes  {ln / 22050:.2f} s")
        if a.out:
            out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
            import wave
            for i, name, off, ln in lst:
                if not ln:
                    continue
                pcm = bytes((x + 128) & 255 for x in b[off:off + ln])   # signed 8-bit -> WAV unsigned 8-bit
                with wave.open(str(out / f"{i:02}_{name}.wav"), "wb") as wf:
                    wf.setnchannels(1); wf.setsampwidth(1); wf.setframerate(22050); wf.writeframes(pcm)
            print(f"wrote {len(lst)} WAV files to {out}")
    elif a.cmd == "js":
        print(to_js(d, data))

if __name__ == "__main__":
    main()
