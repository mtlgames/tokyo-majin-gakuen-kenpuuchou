"""Text burned into the Mobiclip movies (majin_kenpuu.mods: opening staff credits + title logo): frames redrawn in
English and the movie re-encoded (D27). Spec: script/movies.json, cards as the PS1 repo's tools/fmv.py
(same video as its MAJINOP.STR): "frames" [first, last], "box" (Japanese letters, wiped), "lines", optional
"text_box", "role" (smaller first line), "size", "gap", "font", "kind" (letter colour test: red/white), "erase"
(rects wiped whole), "glow". Per frame the English fades with the Japanese letter energy it replaces.

  movies.py make [NAME]    decode, redraw, encode -> work/movies/NAME/patched.mods (+ stamp)
  movies.py sheet NAME     before/after sheet of 3 frames per card -> work/movies/NAME/sheet.png

Decode/encode: mobipeg (github.com/quatric/mobipeg, its ffmpeg.exe in tools/mobipeg/, gitignored). Its mobiclip
decoder gives yuv420p planes that are really YCgCo (to_rgb); the encoder takes RGB (see make for what plays).
build.py and the debug builds swap in patched.mods (swap(rom)); a stale or missing one is refused.
"""
import hashlib
import json
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bgtext  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / 'script' / 'movies.json'
WORK = ROOT / 'work' / 'movies'
FFMPEG = ROOT / 'tools' / 'mobipeg' / 'ffmpeg.exe'
W, H = 256, 192
FS = W * H * 3 // 2
BITRATE = '320k'        # original kenpuu: 6.9 MB / 154 s, audio included

KIND = {
    'red': lambda r, g, b: (r - np.maximum(g, b) >= 18) & (r >= 36),
    'white': lambda r, g, b: np.minimum(np.minimum(r, g), b) >= 60,
}


def spec():
    return json.loads(SPEC.read_text('utf-8'))['files']


def stamp(name, entry):
    h = hashlib.sha1(json.dumps(entry, sort_keys=True, ensure_ascii=False).encode())
    h.update(Path(__file__).read_bytes())
    h.update(name.encode() + BITRATE.encode())
    return h.hexdigest()


def ff(*args):
    r = subprocess.run([str(FFMPEG), '-hide_banner', '-loglevel', 'error', '-y', *map(str, args)],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f'ffmpeg {args}: {r.stderr[-2000:]}')


def tables(data):
    """Offsets of the sound codebooks and the key frame table, number of key frames."""
    return struct.unpack_from('<III', data, 0x24)


def chunks(data):
    """[(sound blocks, body)] of a .mods file, one per picture. Body: picture, 4 bytes more in a key frame, sound."""
    pos, out = struct.unpack_from('<I', data, tables(data)[1] + 4)[0], []
    for _ in range(struct.unpack_from('<I', data, 8)[0]):
        info, = struct.unpack_from('<I', data, pos)
        out.append((info & 0x3FFF, data[pos + 4:pos + 4 + (info >> 14)]))
        pos += 4 + (info >> 14)
    return out


def is_key(body):
    return body[1] >> 7


def rebuilt(data, new):
    """The .mods file with these chunks in place of its own (header and sound codebooks stay)."""
    books, keys, _ = tables(data)
    out, table = bytearray(data[:struct.unpack_from('<I', data, keys + 4)[0]]), []
    for i, (blocks, body) in enumerate(new):
        if is_key(body):
            table.append((i, len(out)))
        out += struct.pack('<I', len(body) << 14 | blocks) + body
    struct.pack_into('<IIII', out, 0x20, max(len(b) for _, b in new) + 4, len(out), len(out) + keys - books, len(table))
    return bytes(out + data[books:keys] + b''.join(struct.pack('<II', *t) for t in table))


def padded(data):
    """The film with 4 zero bytes after every chunk, the only way mobipeg may read one: it takes a chunk that happens to
    end like its own encoder's size mark for marked (10 chunks of majin_oboro) and cuts picture and sound in the wrong
    place. v1.0 and v1.1 lost 53 s of sound to that, and 339 pictures were damaged."""
    return rebuilt(data, [(n, b + bytes(4)) for n, b in chunks(data)])


def picture_ends(data):
    """Per chunk, how many bytes the picture takes: the player reads the sound from there on."""
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d, 'padded.mods')
        tmp.write_bytes(padded(data))
        r = subprocess.run([str(FFMPEG.with_name('ffprobe.exe')), '-v', 'error', '-select_streams', 'v', '-show_entries',
                            'frame_tags=mobiclip_consumed_bytes', '-of', 'csv=p=0', str(tmp)], capture_output=True, text=True)
    ends = [int(x.strip(', ')) for x in r.stdout.split()]
    if r.stderr.strip() or len(ends) != len(chunks(data)):
        raise SystemExit(f'ffprobe: {len(ends)} of {len(chunks(data))} pictures decoded; {r.stderr[-500:]}')
    return ends


def with_sound(old, old_ends, video):
    """The film `old` with the pictures `video`, its own sound right behind each (a key frame: 4 bytes in between)."""
    new = []
    for (blocks, was), end, pic in zip(chunks(old), old_ends, video, strict=True):
        word, sound = (was[end:end + 4], was[end + 4:]) if is_key(was) else (bytes(4), was[end:])
        body = pic + (word if is_key(pic) else b'') + sound
        new.append((blocks, body + bytes(-len(body) % 4)))
    return rebuilt(old, new)


def sound_faults(old, old_ends, new, new_ends):
    """What is wrong with the sound of film `new`: nothing if every chunk has the sound packet of `old`, byte for byte,
    where the player looks for it."""
    a, b = chunks(old), chunks(new)
    faults = [] if len(a) == len(b) else [f'{len(b)} chunks, the original has {len(a)}']
    if old[slice(*tables(old)[:2])] != new[slice(*tables(new)[:2])]:
        faults.append('other sound codebooks')
    bad = []
    for i, ((n, was), end, (m, now), at) in enumerate(zip(a, old_ends, b, new_ends)):
        sound, rest = was[end + 4 * is_key(was):], now[at + 4 * is_key(now):]
        if n != m or not rest.startswith(sound) or rest[len(sound):].strip(b'\0'):
            bad.append(i)
    return faults + ([f'wrong or no sound in {len(bad)} of {len(a)} chunks, first {bad[0]}, last {bad[-1]}'] if bad else [])


def orig(name):
    """work/movies/NAME/orig.mods (from the original ROM) and clean.yuv (raw YCgCo 4:2:0 frames)."""
    d = WORK / name
    d.mkdir(parents=True, exist_ok=True)
    if not (d / 'orig.mods').exists():
        import ndspy.rom
        import build
        r = ndspy.rom.NintendoDSRom.fromFile(str(build.rom_path()))
        (d / 'orig.mods').write_bytes(r.getFileByName(name))
    if not (d / 'clean.yuv').exists():
        (d / 'orig.padded.mods').write_bytes(padded((d / 'orig.mods').read_bytes()))
        ff('-i', d / 'orig.padded.mods', '-map', '0:v', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', d / 'clean.yuv')
    return d


def to_rgb(f):
    y = f[:W * H].reshape(H, W).astype(np.int32)
    cg = f[W * H:W * H * 5 // 4].reshape(H // 2, W // 2).repeat(2, 0).repeat(2, 1).astype(np.int32) - 128
    co = f[W * H * 5 // 4:].reshape(H // 2, W // 2).repeat(2, 0).repeat(2, 1).astype(np.int32) - 128
    t = y - cg
    return np.clip(np.dstack([t + co, y + cg, t - co]), 0, 255).astype(np.int32)


def inpaint(img, hole):
    """Fill hole pixels from their known neighbours, ring by ring (onion peel)."""
    img = img.astype(np.float64)
    hole = hole.copy()
    while hole.any():
        known = ~hole
        acc = np.zeros_like(img)
        n = np.zeros(hole.shape)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                acc += np.roll(np.roll(img * known[..., None], dy, 0), dx, 1)
                n += np.roll(np.roll(known, dy, 0), dx, 1)
        ring = hole & (n > 0)
        img[ring] = acc[ring] / n[ring][:, None]
        hole &= ~ring
    return img


def dilate(m, r):
    return np.asarray(Image.fromarray(m.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(2 * r + 1))) > 0


def card_frames(frame, card):
    """{frame: new RGB uint8 array} for one card (PS1 fmv.card_frames without move/reveal/letters_from)."""
    x0, y0, x1, y1 = card['box']
    first, last = card['frames']
    kind = card.get('kind', 'red')
    imgs = {k: frame(k) for k in range(first, last + 1)}
    inbox = np.zeros((H, W), bool)
    inbox[y0:y1 + 1, x0:x1 + 1] = True
    letters = {k: KIND[kind](*im.transpose(2, 0, 1)) & inbox for k, im in imgs.items()}
    strict = np.logical_or.reduce(list(letters.values()))
    # the letters' soft glow (dim red) next to them goes too, else a dark ghost of the kanji stays
    glow = np.logical_or.reduce([(im[..., 0] - np.maximum(im[..., 1], im[..., 2]) >= 5) & (im[..., 0] >= 16)
                                 for im in imgs.values()]) if kind == 'red' else np.zeros_like(strict)
    hole = (dilate(strict, 2) | (glow & dilate(strict, 6))) & inbox
    for ex0, ey0, ex1, ey1 in card.get('erase', ()):
        hole[ey0:ey1 + 1, ex0:ex1 + 1] = True
    energy = {k: float((im[..., 0] - np.maximum(im[..., 1], im[..., 2]) if kind == 'red'
                        else im.min(axis=2))[hole].clip(0).sum()) for k, im in imgs.items()}
    ref = float(np.median([e for e in energy.values() if e > 0]))
    peak = min(energy, key=lambda k: abs(energy[k] - ref))
    pk = imgs[peak][letters[peak]]
    lum = pk.sum(axis=1)
    ink = pk[lum >= np.percentile(lum, 90)].mean(axis=0)
    tb = card.get('text_box', card['box'])
    font, size, width = card.get('font', 'texgyrepagella-bold.otf'), card.get('size', 14), tb[2] - tb[0] + 1
    lines = card['lines']
    fl = [bgtext.layout(lines, font, size, width)] * len(lines)
    if 'role' in card:
        lines = [card['role']] + lines
        fl = [bgtext.layout([card['role']], font, card.get('role_size', round(size * 0.7)), width)] + fl
    mask = bgtext.render(lines, fl, tb, top=card.get('top'), gap=card.get('gap', 0), size=(W, H))
    a_txt = np.asarray(mask, dtype=np.float64) / 255
    a_glow = np.clip(np.asarray(mask.filter(ImageFilter.GaussianBlur(card.get('glow', 2))), np.float64) / 255
                     * 1.6, 0, 1) * 0.55
    out = {}
    for k, im in imgs.items():
        if card.get('fill'):        # big erase over a dark backdrop: one flat colour (inpaint smears the glow)
            base = im.astype(np.float64)
            base[hole] = np.median(im[~hole], axis=0)
        else:
            base = inpaint(im, hole)
        t = min(1.0, energy[k] / energy[peak]) if energy[peak] else 0
        for a, col in ((a_glow * t, ink * 0.45), (a_txt * t, ink)):
            a = np.clip(a, 0, 1)[..., None]
            base = base * (1 - a) + col * a
        out[k] = np.clip(base.round(), 0, 255).astype(np.uint8)
    return out


def patch_fill(im, hole, step):
    """Fill hole pixels with the pixel step, 2*step ... px away (left, right, up, down, in turn) that is not in the
    hole: keeps a texture (foliage) where inpaint would smear; the rest falls back to inpaint."""
    img = im.astype(np.float64)
    todo = hole.copy()
    for n in range(1, 6):
        for dy, dx in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            sy, sx = dy * step * n, dx * step * n
            src = np.roll(np.roll(img, sy, 0), sx, 1)
            ok = np.roll(np.roll(~hole, sy, 0), sx, 1) & todo
            img[ok] = src[ok]
            todo &= ~ok
    return inpaint(img, todo) if todo.any() else img


def static_frames(frame, card):
    """Card for still text over moving footage (majin_oboro): the letters are the pixels that pass the colour
    test in >= "stable" (0.5) of the "letters_from" frames, so footage of the same colour that moves is not wiped.
    Per frame only the letters lit in it are wiped ("reveal": the Japanese types in column by column, the English
    lines appear in order with it). Optional "test" [min r-max(g,b), min r] for red / [min channel] for white,
    "grow" (px around letters, 2), "fade" [[frame, alpha], ...] (else letter count / peak), "ink", "glow_ink",
    "glow" (blur px), "glow_alpha", "align", "fill" (flat colour instead of inpaint)."""
    first, last = card['frames']
    la, lb = card['letters_from']
    x0, y0, x1, y1 = card.get('box', (0, 0, W - 1, H - 1))
    kind = card.get('kind', 'red')
    th = card.get('test', [40, 90] if kind == 'red' else [150])
    test = ((lambda r, g, b: (r - np.maximum(g, b) >= th[0]) & (r >= th[1])) if kind == 'red'
            else (lambda r, g, b: np.minimum(np.minimum(r, g), b) >= th[0]))
    inbox = np.zeros((H, W), bool)
    inbox[y0:y1 + 1, x0:x1 + 1] = True
    imgs = {k: frame(k) for k in range(min(first, la), max(last, lb) + 1)}
    lit = {k: test(*im.transpose(2, 0, 1)) & inbox for k, im in imgs.items()}
    stable = (sum(lit[k].astype(np.int32) for k in range(la, lb + 1)) >= card.get('stable', .5) * (lb - la + 1))
    grow = card.get('grow', 2)
    hole_all = dilate(stable, grow) & inbox
    for ex0, ey0, ex1, ey1 in card.get('erase', ()):
        hole_all[ey0:ey1 + 1, ex0:ex1 + 1] = True
    energy = {k: int((lit[k] & stable).sum()) for k in imgs}
    peak_e = float(np.median([energy[k] for k in range(la, lb + 1)]))
    full = next((k for k in range(first, last + 1) if energy[k] >= .97 * peak_e), la)
    if 'ink' in card:
        ink = np.array(card['ink'], np.float64)
    else:
        pk = np.concatenate([imgs[k][lit[k] & stable] for k in range(la, lb + 1)])
        lum = pk.sum(axis=1)
        ink = pk[lum >= np.percentile(lum, 90)].mean(axis=0)
    glow_ink = np.array(card['glow_ink'], np.float64) if 'glow_ink' in card else ink * .45
    tb = card.get('text_box', card.get('box', (0, 0, W - 1, H - 1)))
    lines, fl = card['lines'], None
    fl = [bgtext.layout(lines, card.get('font', 'texgyrepagella-bold.otf'), card.get('size', 14), tb[2] - tb[0] + 1)]
    fl = fl * len(lines)

    def alphas(only=None):
        ls = lines if only is None else [t if i == only else '' for i, t in enumerate(lines)]
        m = bgtext.render(ls, fl, tb, top=card.get('top'), gap=card.get('gap', 0), align=card.get('align', 'c'),
                          size=(W, H))
        a = np.asarray(m, np.float64) / 255
        g = np.clip(np.asarray(m.filter(ImageFilter.GaussianBlur(card.get('glow', 2))), np.float64) / 255 * 1.6,
                    0, 1) * card.get('glow_alpha', .55)
        return a, g
    whole = alphas()
    per_line = [alphas(i) for i in range(len(lines))] if card.get('reveal') else None
    fade = card.get('fade')
    out = {}
    for k in range(first, last + 1):
        im = imgs[k]
        hole = (dilate(lit[k] & stable, grow + 1) & hole_all) if card.get('reveal') else hole_all
        if card.get('fill'):
            base = im.astype(np.float64)
            base[hole] = np.median(im[~hole], axis=0)
        elif card.get('copy'):
            base = patch_fill(im, hole, card['copy'])
        else:
            base = inpaint(im, hole)
        t = (float(np.interp(k, [f for f, _ in fade], [v for _, v in fade])) if fade
             else min(1.0, energy[k] / peak_e) if peak_e else 0)
        if per_line and k < full:
            n = len(lines)
            ts = [min(1.0, max(0.0, t * n - j)) for j in range(n)]
            a_txt = sum(a * tj for (a, _), tj in zip(per_line, ts))
            a_glow = sum(g * tj for (_, g), tj in zip(per_line, ts))
        else:
            a_txt, a_glow = whole[0] * t, whole[1] * t
        for a, col in ((a_glow, glow_ink), (a_txt, ink)):
            a = np.clip(a, 0, 1)[..., None]
            base = base * (1 - a) + col * a
        out[k] = np.clip(base.round(), 0, 255).astype(np.uint8)
    return out


def redrawn(name, entry):
    d = orig(name)
    raw = np.memmap(d / 'clean.yuv', np.uint8, 'r')
    edited = {}

    def frame(k):
        return edited[k].astype(np.int32) if k in edited else to_rgb(raw[k * FS:(k + 1) * FS])
    for card in entry['cards']:
        edited.update((static_frames if 'letters_from' in card else card_frames)(frame, card))
    return d, raw, edited, frame


def to_ycgco(im):
    """RGB -> (Y, Cg, Co) planes as the decoder gives them (inverse of to_rgb), chroma 2x2-averaged."""
    r, g, b = (im[..., i].astype(np.float64) for i in range(3))
    sub = lambda c: c.reshape(H // 2, 2, W // 2, 2).mean(axis=(1, 3))     # noqa: E731
    return (r + 2 * g + b) / 4, sub((2 * g - r - b) / 4 + 128), sub((r - b) / 2 + 128)


# mobipeg's yuv420p input (Y, U, V) -> decoded planes (Y, Cg, Co), measured with flat frames (fit error < 0.6):
#   Y' = .8578 Y + .1424 U + .1562 V - 22.103;  Cg = -.5833 (U + V) + 277.327;  Co = -.7499 U + .5 V + 159.986
ENC = np.array([[.8578, .1424, .1562], [0, -.5833, -.5833], [0, -.7499, .5]])
ENC_B = np.array([-22.103, 277.327, 159.986])


def enc_input(y, cg, co):
    """yuv420p bytes the encoder turns into these decoded planes (saturated reds clip at V 255)."""
    m = np.linalg.inv(ENC[1:, 1:])
    u, v = np.einsum('ij,jhw->ihw', m, np.stack([cg - ENC_B[1], co - ENC_B[2]]))
    up = lambda c: c.repeat(2, 0).repeat(2, 1)     # noqa: E731
    yi = (y - ENC[0, 1] * up(u) - ENC[0, 2] * up(v) - ENC_B[0]) / ENC[0, 0]
    return b''.join(np.clip(p, 0, 255).round().astype(np.uint8).tobytes() for p in (yi, u, v))


def make(name, entry):
    """Tested in game (SDK 1.0.2 player, 2026-12-09): planes go in through enc_input (the encoder's own colour
    conversion lifted blacks ~13 and turned YCgCo fed as-is purple); no B-frames, one ref, keyframes every 42 (original:
    55). mobipeg only does the pictures: the sound is the original's, byte for byte (with_sound)."""
    d, raw, edited, frame = redrawn(name, entry)
    q = W * H // 4
    with open(d / 'new.yuv', 'wb') as f:
        for k in range(len(raw) // FS):
            if k in edited:
                planes = to_ycgco(edited[k])
            else:
                fr = raw[k * FS:(k + 1) * FS].astype(np.float64)
                planes = (fr[:W * H].reshape(H, W), fr[W * H:W * H + q].reshape(H // 2, W // 2),
                          fr[W * H + q:].reshape(H // 2, W // 2))
            f.write(enc_input(*planes))
    ff('-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', 15, '-i', d / 'new.yuv',
       '-c:v', 'mobiclip', '-mobiclip', 2, '-moflex', 0,
       '-bf', 0, '-refs', 1, '-g', 42, '-sc_threshold', 0, '-an', '-mo_audio', 'none', d / 'video.mods')
    old, new = (d / 'orig.mods').read_bytes(), (d / 'video.mods').read_bytes()
    # cut at the picture's end: the encoder pads it with zeros, which the player would take for sound
    video = [b[:e] for (_, b), e in zip(chunks(new), picture_ends(new))]
    (d / 'patched.mods').write_bytes(with_sound(old, picture_ends(old), video))   # romcheck.py checks the sound
    # header u32 at 0x20 = largest packet: the player's buffer seems sized for the originals (Oboro at 0x6CB4 crashed
    # the game as the movie started; scene-cut keyframes made those packets)
    big = [int.from_bytes((d / f).read_bytes()[0x20:0x24], 'little') for f in ('orig.mods', 'patched.mods')]
    assert big[1] <= big[0], f'{name}: largest packet {big[1]:#x} > original {big[0]:#x}'
    (d / 'patched.stamp').write_text(stamp(name, entry))
    print(name, len(edited), 'frames redrawn,', (d / 'patched.mods').stat().st_size, 'bytes')


def sheet(name, entry):
    d, raw, edited, frame = redrawn(name, entry)
    rows = []
    for c in entry['cards']:
        a, b = c['frames']
        for k in (a + (b - a) // 4, (a + b) // 2, b - (b - a) // 4):
            rows.append((k, to_rgb(raw[k * FS:(k + 1) * FS]), edited[k]))
    s = Image.new('RGB', (2 * W + 8, len(rows) * (H + 12)))
    dr = ImageDraw.Draw(s)
    for i, (k, a, b) in enumerate(rows):
        y = i * (H + 12)
        dr.text((2, y), str(k), fill=(255, 255, 0))
        s.paste(Image.fromarray(a.astype(np.uint8)), (0, y + 12))
        s.paste(Image.fromarray(b), (W + 8, y + 12))
    s.save(d / 'sheet.png')
    print(d / 'sheet.png')


def swap(rom):
    """Put every patched movie into the ROM; refuse a missing or stale one."""
    for name, entry in spec().items():
        d = WORK / name
        st = d / 'patched.stamp'
        if not st.exists() or st.read_text() != stamp(name, entry):
            raise SystemExit(f'{name}: patched movie missing or stale: run tools/movies.py make')
        rom.setFileByName(name, (d / 'patched.mods').read_bytes())


if __name__ == '__main__':
    cmd, *names = sys.argv[1:]
    files = spec()
    for n in names or list(files):
        {'make': make, 'sheet': sheet}[cmd](n, files[n])
