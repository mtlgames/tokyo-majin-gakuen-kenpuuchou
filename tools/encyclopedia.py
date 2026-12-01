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
import sys

import glyphs
import lz11
import pak

PATH = (1, 7)
ROW, LIST_ROW = 18, 10          # cells
# 80 rows scroll and draw fine (tested; Japanese max is 35).
MAX_ROWS = 80
# Max scroll (rows - 7) per article is hard-coded in arm9: a table init (0x020F6C78) memsets obj+0x34 (1500 bytes,
# [tab*150 + kana*30 + item]) and stores immediates up to its pop at 0x020F7244. patch_arm9 swaps the stores for a
# copy loop and a table from the English rows. Groups sit in (1,7) in romaji order; '-' = an empty group.
GROUP_KANA = 'a e ha he hi ho hu i ka ke ki ko ku ma me mi mo mu na - ni - no nu o ra re ri ro ru ' \
             'sa se si so su ta te ti to tu u wa - ya yu -'.split()
TABS = ['', 'k', 's', 't', 'n', 'h', 'm', 'y', 'r', 'w']
FILL, FILL_END, VIEW_ROWS = 0x020F6C90, 0x020F7244, 7
SCROLL = bytearray(1500)               # set by patch(), written by patch_arm9()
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


def patch(p):
    en = json.loads(EN.read_text('utf-8')) if EN.exists() else {}
    texts = leaves(p)
    entries = pak.entry(p, PATH).data.entries
    for (lists, arts), kana in zip(groups(texts), GROUP_KANA, strict=True):
        assert kana != '-' or not arts, kana
        for j, a in enumerate(arts):
            text = encode_article(en[f'{a:03d}']) if f'{a:03d}' in en else texts[a].encode('cp932')
            if f'{a:03d}' in en:
                entries[a].data = lz11.compress(text + b'\0')
                pak.WRITES.add((*PATH, a))
            rows = text.rstrip(b'\n').count(b'\n') + 1
            assert j < 30, kana
            SCROLL[TABS.index(kana[:-1]) * 150 + 'aiueo'.index(kana[-1]) * 30 + j] = max(rows - VIEW_ROWS, 0)
        for li in lists:
            n = len(list_titles(texts[li]))
            if not n or not all(f'{a:03d}' in en for a in arts[:n] if a is not None):
                continue
            body = b''.join(row(list_name(en[f'{a:03d}']) if k < len(arts) else '', LIST_ROW) + b'\n'
                            for k, a in enumerate((arts + [None] * n)[:n]))
            entries[li].data = lz11.compress(body + b'\0')
            pak.WRITES.add((*PATH, li))


def patch_arm9(data: bytearray):
    from namehack import _code, asm
    n = 1392                                                # fits a mov immediate; the table's tail stays zero
    code = asm(f'add r0, r4, #0x34\nadd r1, pc, #0x14\nmov r2, #{n}\nldrb r3, [r1], #1\nstrb r3, [r0], #1\n'
               f'subs r2, r2, #1\nbne {FILL + 12:#x}\nb {FILL_END:#x}', FILL)
    assert any(SCROLL) and not any(SCROLL[n:]) and FILL + len(code) + n <= FILL_END
    _code(data, FILL, code + SCROLL[:n], asm('mov sl, #9\nstrb sl, [r4, #0x34]', FILL))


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
