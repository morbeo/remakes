#!/usr/bin/env node
// Reads the room files of your own copy of The Amazing Spider-Man (DOS, 1990, CGA build) and
// lists or renders the rooms. Nothing from the original is stored in this repository; see RE.md.
//
//   node amazing-spiderman/tools/spl.js rooms                 # table of rooms: name, exits, gravity
//   node amazing-spiderman/tools/spl.js json  > rooms.json    # the same, with tile maps, as JSON
//   node amazing-spiderman/tools/spl.js render 1 2 3          # PNG of each room (default: all)
//   node amazing-spiderman/tools/spl.js sheet                 # one PNG with every room
//
// Options: --game DIR (folder with ROOMS.SPL etc.; default $SPIDEY_DIR or ./game), --out DIR (default ./out),
// --scale N (default 2).
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');

const USAGE = 'usage: spl.js [rooms|json|render|sheet] [room numbers] [--game DIR] [--out DIR] [--scale N]';
const PAL = [[0, 0, 0], [85, 255, 255], [255, 85, 255], [255, 255, 255]]; // CGA mode 4, palette 1, high intensity
const W = 32, H = 22, TILE = 8; // room is 32x22 tiles of 8x8 px = 256x176

function args(argv) {
  const o = { cmd: 'rooms', rooms: [], game: process.env.SPIDEY_DIR || 'game', out: 'out', scale: 2 };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '-h' || a === '--help') { console.log(USAGE); process.exit(0); }
    else if (a === '--game') o.game = argv[++i];
    else if (a === '--out') o.out = argv[++i];
    else if (a === '--scale') o.scale = Math.max(1, parseInt(argv[++i], 10) || 1);
    else if (/^\d+$/.test(a)) o.rooms.push(+a);
    else if (['rooms', 'json', 'render', 'sheet'].includes(a)) o.cmd = a;
    else { console.error(`unknown argument: ${a}\n${USAGE}`); process.exit(2); }
  }
  return o;
}

function readGame(dir) {
  const find = name => {
    const hit = fs.existsSync(dir) && fs.readdirSync(dir).find(f => f.toLowerCase() === name.toLowerCase());
    if (!hit) { console.error(`${name} not found in ${path.resolve(dir)} (use --game DIR or SPIDEY_DIR)`); process.exit(1); }
    return fs.readFileSync(path.join(dir, hit));
  };
  return { rooms: find('ROOMS.SPL'), backs: find('BACKS.SPL'), blocks: find('BLOCKS.CGA'), scenery: find('SCENERY.CGA') };
}

// .SPL archive: big-endian word offsets (the first one is the table size), then packed entries.
// Each entry starts with four bytes: a fill byte and three escape bytes E1 E2 E3. Any other byte is a literal.
//   E1 n   n<0x80: repeat the previous byte n+2 times    n>0x80: copy 256-n bytes from one row (32 bytes) back
//   E2 n   n<0x80: write the fill byte n+2 times         n>0x80: copy 257-n bytes from b back (next byte b)
//   E3 n b n<0x80: copy n+2 bytes from 0x200+b back      n>0x80: copy 257-n bytes from 0x100+b back
//   Ex 80  the escape byte itself
function unpack(buf, idx) {
  const off = i => buf.readUInt16BE(i * 2), count = off(0) / 2 - 1;
  if (idx < 0 || idx >= count) return null;
  const a = off(idx), b = off(idx + 1), o = [];
  if (b - a <= 2) return o;
  const [fill, e1, e2, e3] = buf.subarray(a, a + 4);
  const copy = (back, n) => { const s = o.length - back; for (let k = 0; k < n; k++) o.push(o[s + k]); };
  for (let i = a + 4; i < b;) {
    const c = buf[i];
    if (c !== e1 && c !== e2 && c !== e3) { o.push(c); i++; continue; }
    const n = buf[i + 1];
    if (n === 0x80) { o.push(c); i += 2; }
    else if (c === e1) { if (n < 0x80) for (let k = 0; k < n + 2; k++) o.push(o[o.length - 1]); else copy(W, 256 - n); i += 2; }
    else if (c === e2) { if (n < 0x80) { for (let k = 0; k < n + 2; k++) o.push(fill); i += 2; } else { copy(buf[i + 2], 257 - n); i += 3; } }
    else { if (n < 0x80) copy(0x200 + buf[i + 2], n + 2); else copy(0x100 + buf[i + 2], 257 - n); i += 3; }
  }
  return o;
}

const s8 = v => (v > 127 ? v - 256 : v);
function room(g, n) {
  const m = unpack(g.rooms, n);
  if (!m || m.length < 0x2e6) return null;
  const name = Buffer.from(m.slice(0x2ce, 0x2e6)).toString('latin1').trim();
  return {
    n, name,
    set: m[0x2c0] >> 2,               // film set 0-7 (0 also for the "Take" rooms between sets)
    backdrop: m[0x2c1],               // entry in BACKS.SPL drawn behind empty tiles
    exits: { up: m[0x2c2], right: m[0x2c3], down: m[0x2c4], left: m[0x2c5] }, // 0 = none
    gravity: { y: s8(m[0x2c7]), x: s8(m[0x2c8]) }, // added to velocity every frame, in 1/4 px
    header: m.slice(0x2c6, 0x2ce),
    tiles: m.slice(0, W * H),         // bits 0-5 block, bits 6-7 collision class
    objects: m.slice(0x2e6),
  };
}

function rgbaRoom(g, r) {
  const back = unpack(g.backs, r.backdrop) || [], px = Buffer.alloc(W * TILE * H * TILE * 3);
  const tile = (src, t, cx, cy) => {
    for (let y = 0; y < 8; y++) for (let bx = 0; bx < 2; bx++) {
      const b = src[t * 16 + y * 2 + bx] || 0;
      for (let k = 0; k < 4; k++) {
        const c = PAL[(b >> (6 - 2 * k)) & 3], p = ((cy * 8 + y) * W * TILE + cx * 8 + bx * 4 + k) * 3;
        px[p] = c[0]; px[p + 1] = c[1]; px[p + 2] = c[2];
      }
    }
  };
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const v = r.tiles[y * W + x] & 0x3f;
    if (v) tile(g.blocks, v, x, y); else if (back.length) tile(g.scenery, back[y * W + x], x, y);
  }
  return { w: W * TILE, h: H * TILE, px };
}

function png(img, scale) {
  const w = img.w * scale, h = img.h * scale, raw = Buffer.alloc((w * 3 + 1) * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const s = (Math.floor(y / scale) * img.w + Math.floor(x / scale)) * 3, d = y * (w * 3 + 1) + 1 + x * 3;
    img.px.copy(raw, d, s, s + 3);
  }
  const crcT = Array.from({ length: 256 }, (_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; });
  const crc = b => { let c = 0xffffffff; for (const x of b) c = crcT[(c ^ x) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
  const chunk = (t, d) => { const l = Buffer.alloc(4), td = Buffer.concat([Buffer.from(t), d]), c = Buffer.alloc(4); l.writeUInt32BE(d.length); c.writeUInt32BE(crc(td)); return Buffer.concat([l, td, c]); };
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(h, 4); ihdr[8] = 8; ihdr[9] = 2;
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', zlib.deflateSync(raw)), chunk('IEND', Buffer.alloc(0))]);
}

function main() {
  const o = args(process.argv.slice(2)), g = readGame(o.game);
  const total = g.rooms.readUInt16BE(0) / 2 - 1;
  const list = (o.rooms.length ? o.rooms : [...Array(total).keys()]).map(n => room(g, n)).filter(Boolean);
  if (o.cmd === 'rooms') {
    console.log('room set exits(U R D L)   gravity(y,x)  name');
    for (const r of list) console.log(`${String(r.n).padStart(4)} ${String(r.set).padStart(3)}  ${[r.exits.up, r.exits.right, r.exits.down, r.exits.left].map(v => String(v).padStart(2)).join(' ')}   ${String(r.gravity.y).padStart(4)},${String(r.gravity.x).padStart(3)}    ${r.name}`);
  } else if (o.cmd === 'json') {
    console.log(JSON.stringify(list, null, 1));
  } else {
    fs.mkdirSync(o.out, { recursive: true });
    if (o.cmd === 'render') for (const r of list) { const f = path.join(o.out, `room${String(r.n).padStart(2, '0')}.png`); fs.writeFileSync(f, png(rgbaRoom(g, r), o.scale)); console.log(f); }
    else {
      const cols = 8, rows = Math.ceil(total / cols), cw = W * TILE + 4, chh = H * TILE + 4;
      const sheet = { w: cols * cw, h: rows * chh, px: Buffer.alloc(cols * cw * rows * chh * 3, 255) };
      for (const r of list) {
        const im = rgbaRoom(g, r), ox = (r.n % cols) * cw, oy = Math.floor(r.n / cols) * chh;
        for (let y = 0; y < im.h; y++) im.px.copy(sheet.px, ((oy + y) * sheet.w + ox) * 3, y * im.w * 3, (y + 1) * im.w * 3);
      }
      const f = path.join(o.out, 'rooms.png'); fs.writeFileSync(f, png(sheet, 1)); console.log(f);
    }
  }
}
main();
