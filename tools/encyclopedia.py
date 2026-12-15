r"""Encyclopedia (bottom screen during dialogue): PAK (1,7), 368 LZ11 leaves of plain Shift-JIS, NUL-terminated.

Per kana row (あ行, い行, ...): two index lists, then that row's articles. A list is one 10-cell title per line
(U+3000 padded); list line k opens the k-th article after the lists. The two lists differ only in length
(the shorter is a prefix of the longer). An empty list is a lone U+3000.
Article: '【title】　reading' row, then body rows of 18 cells, U+3000 padded, '\n' between rows.
Extract joins wrapped rows into paragraphs (a padded row ends a paragraph).

English: script/en/encyclopedia.json {"NNN": {"title", "reading", "body", "list"?}}, NNN = leaf index.
`list` is the index-list name when the title is wider than 10 cells; paragraphs in body are split by '\n'.
"""
import json
import struct
import sys

import glyphs
import lz11
import pak

PATH = (1, 7)
ROW, LIST_ROW = 18, 10          # cells
# 80 rows scroll and draw fine (tested; Japanese max is 35).
MAX_ROWS = 80
# Max scroll (rows - 7) per article is hard-coded in arm9: a table init (0x020F6C78) memsets obj+0x34 (1500 bytes,
# [tab*150 + row*30 + item]) and stores immediates up to its pop at 0x020F7244. patch_arm9 skips the stores and puts
# there a lookup the two list builders call (0x020F92D4 short, 0x020F9C98 _ex), with one table per list.
FILL, FILL_END, VIEW_ROWS = 0x020F6C90, 0x020F7244, 7
# Leaves are found by name, hash = Java String.hashCode of the upper-cased name (pak.Pak.hash is entry 0's hash, entry
# i's hash field is entry i+1's, the last is 0). Button (tab, row) reads dictionary_<stem>.txt (short list),
# dictionary_<stem>_ex.txt (full list, adds 68 people), dictionary_<stem><k>.txt (k-th article, from 1); stems as the
# arm9 "%sa".."%snn" format strings. The _ex builder skipped "_ex" for articles (b at EX_ARTICLE); patch_arm9 drops
# that branch so full-list articles are <stem><k>_ex and both lists can be A-Z.
EX_ARTICLE = 0x020F9CC8
STEMS = [t.split() for t in 'a ii u e oo|ka ki ku ke ko|sa si su se so|ta ti tu te to|na ni nu ne no|ha hi hu he ho|'
         'ma mi mu me mo|ya yu yo|ra ri ru re ro|wa wo nn'.split('|')]
# English index (D45): buttons by first letter of the list name, Si = Si..Sz (S has 38, a list holds 30). Every tab
# but the last has entries: with tabs 6-9 empty the game ignored tab taps (tested). The scroll table ends inside
# tab 9 (1392 bytes), so tab 9 stays empty.
LETTERS = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I'], ['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R'],
           ['S', 'Si', 'T'], ['U', 'V', 'W'], ['X', 'Y', 'Z']]
# Row/tab clamp (cursor keys and taps): 3 rows on every tab, tabs 0-8. A blank row or tab 10 opened a missing article.
CLAMP = 0x020F5D84, 'mov r2, #2\nnop\nnop\nnop', 'cmp r1, #7\ncmpne r1, #9\nmoveq r2, #2\nmovne r2, #4'
TAB_WRAP = (0x020F5D98, 'movlt r1, #8', 'movlt r1, #9'), (0x020F5DA4, 'cmp r1, #8', 'cmp r1, #9')
# Row taps: rows 3-4 never open; rows 1-2 are list-less only on tab 9 (the kana layout had empty ya/wa rows).
ROW_TAPS = ((0x020F5370, 'cmp r0, #9', 'cmp r0, #7'), (0x020F53EC, 'cmp r0, #9', 'cmp r0, #8'),
            (0x020F5458, 'b #0x20f5900', 'beq #0x20f5900'), (0x020F54DC, 'b #0x20f5900', 'beq #0x20f5900'))
# Empty-button checks before a list opens (list tap, A key): `cmp r1,#tab; ldrsheq; cmpeq r0,#row; b..` slots.
EMPTY_CHECKS = {1: ((0x020F554C, 5), (0x020F6810, 5)), 0: ((0x020F55C8, 6), (0x020F68AC, 6))}   # 1 = _ex list
MAX_LIST = 30
# Per stem, two list-name builders (short list, _ex list) store the list's last visible cursor row (obj+0x2a,
# min(n,7)-1) and max list scroll (obj+0x2e, n-7) as immediates after each sprintf.
LIST_FNS = (0x020F8A30, 0x020F92A4), (0x020F9450, 0x020F9C68)
COUNTS = {}                            # stem -> (short n, full n), set by patch(), written by patch_arm9()
SCROLLS = {False: {}, True: {}}         # set by patch(): {_ex?: {tab*5 + row: [max scroll per article]}}
FW = '　'
ROOT = glyphs.LATIN_TXT.parent.parent
JA, EN = ROOT / 'script' / 'ja' / 'encyclopedia.json', ROOT / 'script' / 'en' / 'encyclopedia.json'


def leaves(p) -> list:
    return [lz11.decompress(e.data).rstrip(b'\0').decode('cp932') for e in pak.entry(p, PATH).data.entries]


def is_article(t: str) -> bool:
    return t.startswith('【')


def groups(texts: list) -> list:
    """-> [(list leaf indexes, article leaf indexes)] in file order."""
    out = []
    for i, t in enumerate(texts):
        if is_article(t):
            out[-1][1].append(i)
        elif not out or out[-1][1] or len(out[-1][0]) == 2:
            out.append(([i], []))
        else:
            out[-1][0].append(i)
    return out


def list_titles(t: str) -> list:
    """Lines of a list; one list (leaf 102) ends in a blank ' ' line, kept blank."""
    return [r.rstrip(FW) for r in t.split('\n') if r.strip(FW + ' ') or r == ' ']


def parse_article(t: str) -> dict:
    rows = t.split('\n')
    title = reading = ''
    while True:                         # long titles take two rows: 【マリア・　まりあ / 　アルカード】　あるかーど
        r = rows.pop(0).lstrip(FW)
        done = '】' in r
        part, _, rest = r.partition('】') if done else r.partition(FW)   # 【弘法大師　空海】: a space inside
        title, reading = title + part.replace(FW, ' '), reading + rest.strip(FW + ' ')
        if done:
            break
    paras, cur = [], ''
    for r in rows:
        cur += r.rstrip(FW)
        if len(r) < ROW or r.endswith(FW):
            paras.append(cur)
            cur = ''
    if cur:
        paras.append(cur)
    while paras and not paras[-1].strip():
        paras.pop()
    return {'title': title.strip('【】'), 'reading': reading, 'body': '\n'.join(paras)}


def extract(p) -> dict:
    texts = leaves(p)
    out = {}
    for lists, arts in groups(texts):
        names = [parse_article(texts[a])['title'] for a in arts]
        for li in lists:
            got = list_titles(texts[li])
            assert len([g for g in got if g.strip()]) <= len(names), (li, got, names)   # spellings vary (安倍 / 安部)
        for a in arts:
            out[f'{a:03d}'] = parse_article(texts[a])
    return out


def cells(text: str) -> int:
    return glyphs.width(text) // glyphs.FW_PX


def row(text: str, n: int) -> bytes:
    """English text -> n cells of pair codes, U+3000 padded."""
    c = cells(text)
    assert c <= n, f'{text!r}: {c} cells > {n}'
    return glyphs.encode(text) + (FW * (n - c)).encode('cp932')


def encode_article(en: dict) -> bytes:
    title = en['title']
    head = '【'.encode('cp932') + glyphs.encode(title) + '】'.encode('cp932')
    used = cells(title) + 2
    rows = []
    if en.get('reading') and used + 1 + cells(en['reading']) <= ROW:
        rows.append(head + row(' ' + en['reading'], ROW - used))
    else:
        assert used <= ROW, f'title {title!r} is {used} cells > {ROW}'
        rows.append(head + (FW * (ROW - used)).encode('cp932'))
        if en.get('reading'):
            rows.append(row(en['reading'], ROW))
    for r in glyphs.wrap(en.get('body', ''), ROW * glyphs.FW_PX):
        rows.append(row(r, ROW))
    assert len(rows) <= MAX_ROWS, f'{title!r}: {len(rows)} rows > {MAX_ROWS}'
    return b'\n'.join(rows) + b'\n'


def list_name(en: dict) -> str:
    return en.get('list') or en['title']


def name_hash(name: str) -> int:
    h = 0
    for c in name.upper().encode():
        h = (h * 31 + c) & 0xFFFFFFFF
    return h


def leaf_names(d) -> list:
    """(1,7) Pak -> 'a', 'a_ex', 'a1', ... per leaf."""
    known = {name_hash(f'dictionary_{s}{x}.txt'): f'{s}{x}' for t in STEMS for s in t
             for x in ['', '_ex', *map(str, range(1, MAX_LIST + 1))]}
    return [known[h] for h in [d.hash] + [e.hash for e in d.entries[:-1]]]


def letter(name: str) -> str:
    k = name.casefold()
    if not k[0].isalpha():
        return 'A'                     # '3 Sacred Treasures': numbers first
    return 'Si' if k[0] == 's' and k >= 'si' else k[0].upper()


def layout(arts: dict) -> dict:
    """{key: (list name, in short list)} -> {(tab, row): [keys]}, A-Z."""
    out = {}
    for k in sorted(arts, key=lambda k: arts[k][0].casefold()):
        out.setdefault(next((t, r) for t, ls in enumerate(LETTERS) for r, x in enumerate(ls)
                            if x == letter(arts[k][0])), []).append(k)
    assert all(len(v) <= MAX_LIST for v in out.values()), {k: len(v) for k, v in out.items()}
    return out


def list_body(names: list) -> bytes:
    return b''.join(row(n, LIST_ROW) + b'\n' for n in names) or FW.encode('cp932')


def patch(p):
    """Rebuild (1,7): every button's lists and articles in English A-Z order (D45)."""
    en = json.loads(EN.read_text('utf-8'))
    d = pak.entry(p, PATH).data
    texts, names = leaves(p), leaf_names(d)
    short = {n: len([x for x in list_titles(t) if x.strip()]) for n, t in zip(names, texts) if not is_article(t)}
    arts = {}
    for i, (n, t) in enumerate(zip(names, texts)):
        if is_article(t):
            stem, k = n.rstrip('0123456789'), int(n[len(n.rstrip('0123456789')):])
            arts[f'{i:03d}'] = (list_name(en[f'{i:03d}']), k <= short[stem])
    assert len(arts) == len(en), 'every article needs English'
    lay = layout(arts)
    by_stem = {}
    for t, stems in enumerate(STEMS):
        for r, stem in enumerate(stems):
            keys = lay.get((t, r), [])
            base = [k for k in keys if arts[k][1]]
            COUNTS[stem] = len(base), len(keys)
            files = by_stem[stem] = [(stem, list_body([arts[k][0] for k in base])),
                                     (stem + '_ex', list_body([arts[k][0] for k in keys]))]
            for suffix, ks in (('', base), ('_ex', keys)):
                if not ks and r < len((LETTERS + [[]])[t]):          # a real button with an empty list (short U): no missing file
                    files.append((f'{stem}1{suffix}', list_body([])))
                for j, k in enumerate(ks):
                    text = encode_article(en[k])
                    files.append((f'{stem}{j + 1}{suffix}', text))
                    SCROLLS[bool(suffix)].setdefault(t * 5 + r, []).append(
                        max(0, text.rstrip(b'\n').count(b'\n') + 1 - VIEW_ROWS))
    files = [f for n in names if n in by_stem for f in by_stem[n]]          # the Japanese order of stems
    hashes = [name_hash(f'dictionary_{n}.txt') for n, _ in files]
    d.hash = hashes[0]
    d.entries = [pak.Entry(1, h, lz11.compress(b + b'\0')) for h, (_, b) in zip(hashes[1:] + [0], files)]
    pak.WRITES.update((*PATH, i) for i in range(len(files)))


def patch_arm9(data: bytearray):
    from namehack import _code, asm
    # The init's stores are skipped; both list builders call a lookup in their place, one table per list
    # (a shared table had the longer article's scroll: Chimera scrolled past its end). In: r1 = item + scroll,
    # r2 = obj + tab*150 + row*30, r5 = obj. Out: r2 = max scroll. k = (r2 - r5) / 30 via * 2185 >> 16.
    code = asm(f'b {FILL_END:#x}\nldr ip, [pc, #48]\nb {FILL + 16:#x}\nldr ip, [pc, #44]\n'
               'sub r2, r2, r5\nmov r0, #0x800\norr r0, r0, #0x89\nmul r2, r0, r2\nlsr r2, r2, #16\n'
               'add r0, ip, r2, lsl #1\nldrh r0, [r0]\nand r1, r1, #0xff\nadd r0, r0, r1\nldrb r2, [ip, r0]\nbx lr', FILL)
    assert len(code) == 60

    def table(lists: dict) -> bytes:
        body, offs = bytearray(30), []                          # offset 100: 30 zeros for empty buttons
        for k in range(50):
            offs.append(100 + (len(body) if k in lists else 0))
            body += bytes(lists.get(k, []))
        assert max(max(v) for v in lists.values()) < 256
        return struct.pack('<50H', *offs) + body + bytes(len(body) % 2)

    ts = table(SCROLLS[False])
    te = table(SCROLLS[True])
    a_ts = FILL + 68
    blob = code + struct.pack('<2I', a_ts, a_ts + len(ts)) + ts + te
    assert FILL + len(blob) <= FILL_END, len(blob)
    _code(data, FILL, blob, asm('mov sl, #9\nstrb sl, [r4, #0x34]', FILL))
    for a, entry in ((0x020F92D4, FILL + 4), (0x020F9C98, FILL + 12)):
        _code(data, a, asm(f'bl {entry:#x}\nnop\nnop', a),
              asm('and r0, r1, #0xff\nadd r0, r2, r0\nldrb r2, [r0, #0x34]', a))
    _code(data, EX_ARTICLE, asm('nop', EX_ARTICLE), asm('b #0x20f9cdc', EX_ARTICLE))
    for a, new, old in (CLAMP, *TAB_WRAP, *ROW_TAPS):
        _code(data, a, asm(new, a), asm(old, a))
    for ex, blocks in EMPTY_CHECKS.items():
        empty = [(t, r) for t, stems in enumerate(STEMS) for r, s in enumerate(stems[:3]) if not COUNTS[s][ex]]
        for a, n in blocks:
            assert 0 < len(empty) <= n, empty
            for i, (t, r) in enumerate(empty + empty[-1:] * (n - len(empty))):
                s = a + i * 16
                for at, op in ((s, 'cmp r1, #'), (s + 8, 'cmpeq r0, #')):
                    old = bytes(data[at - 0x02000000:at - 0x02000000 + 4])
                    assert old[3] in (0xE3, 0x03) and old[2] in (0x51, 0x50), hex(at)
                    _code(data, at, asm(op + str((t, r)[at != s]), at), old)
    for fn, n in zip(LIST_FNS, (0, 1)):
        list_counts(data, *fn, {s: c[n] for s, c in COUNTS.items()})


def list_counts(data: bytearray, lo: int, hi: int, counts: dict):
    """Set each stem's `mov r0,#X; strh r0,[r5,#0x2a]` (and its #0x2e store) in one list-name builder.
    A site storing 0 to both has no room for a second mov: it jumps to another site's `strh 0x2e; b`."""
    from namehack import _code, asm
    word = lambda a: struct.unpack_from('<I', data, a - 0x02000000)[0]
    s2a, s2e = (asm(f'strh r0, [r5, #{x:#x}]', 0) for x in (0x2a, 0x2e))
    mov = lambda x: asm(f'mov r0, #{x}', 0)
    sites, stem, tail = {}, None, None
    for a in range(lo, hi, 4):
        w = word(a)
        if w & 0xFFFFF000 == 0xE59F1000:                    # ldr r1, [pc, #n]: the "%s<stem>" format string
            s = bytes(data[word(a + 8 + (w & 0xFFF)) - 0x02000000:][:8]).split(b'\0')[0].decode('latin-1')
            stem = s[2:] if s.startswith('%s') and s[2:] in sum(STEMS, []) else stem
        elif data[a - 0x02000000:a - 0x02000000 + 4] == s2a:
            assert word(a - 4) & 0xFFFFFF00 == 0xE3A00000 and stem not in sites, (hex(a), stem)
            sites[stem] = a
            if data[a + 4 - 0x02000000:a + 8 - 0x02000000] != s2e and word(a + 12) >> 24 == 0xEA:
                tail = a + 8                                    # strh r0,[r5,#0x2e]; b common
    assert sorted(sites) == sorted(sum(STEMS, [])) and tail, sorted(sites)
    for stem, a in sites.items():
        n = counts.get(stem, 0)
        x, y = max(min(n, VIEW_ROWS) - 1, 0), max(n - VIEW_ROWS, 0)
        if data[a + 4 - 0x02000000:a + 8 - 0x02000000] != s2e:        # mov X; strh 2a; mov Y; strh 2e
            _code(data, a - 4, mov(x) + s2a + mov(y), bytes(data[a - 4 - 0x02000000:a + 8 - 0x02000000]))
        elif x or y:                                                    # mov 0; strh 2a; strh 2e; b common
            assert word(a + 8) >> 24 == 0xEA, hex(a)
            _code(data, a - 4, mov(x) + s2a + mov(y) + asm(f'b {tail:#x}', a + 8),
                  bytes(data[a - 4 - 0x02000000:a + 12 - 0x02000000]))


def _cli():
    if sys.argv[1] == 'extract':
        import build
        _, p = build.load()
        JA.write_text(json.dumps(extract(p), ensure_ascii=False, indent=1), 'utf-8')
        print('wrote', JA)
    elif sys.argv[1] == 'check':        # check FILE: every entry encodes (letters, widths, rows, list names)
        errs = 0
        for k, v in json.loads(open(sys.argv[2], encoding='utf-8').read()).items():
            try:
                encode_article(v)
                row(list_name(v), LIST_ROW)
            except (AssertionError, ValueError) as e:
                errs += 1
                print(k, e)
        print('ok' if not errs else f'{errs} errors')


if __name__ == '__main__':
    _cli()
