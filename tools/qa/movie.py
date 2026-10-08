"""Write a DeSmuME .dsm movie. Usage: movie.py out.dsm "idle:1300,A:2,idle:60,..." 
Segments: <keys>:<frames>; keys from R L D U T(start) S(elect) B A Y X W E, '+'-joined; 'idle' = none;
'touch@x,y' = stylus. Movie ends with a long idle tail."""
import sys
ORDER = 'RLDUTSBAYXWEG'
def frame(keys=(), touch=None):
    pad = ''.join(c if c in keys else '.' for c in ORDER)
    x, y, t = (touch[0], touch[1], 1) if touch else (0, 0, 0)
    return f'|0|{pad}{x:03d} {y:03d} {t} 000|'
lines = ['version 1', 'emuVersion 0', 'rerecordCount 0', 'romFilename tmgk', 'romChecksum 0',
         'romSerial NTR-YYMJ-JPN', 'guid 00000000-0000-0000-0000-000000000000', 'useExtBios 0',
         'advancedTiming 1']
for seg in sys.argv[2].split(','):
    k, n = seg.rsplit(':', 1)
    touch = tuple(map(int, k[6:].split('-'))) if k.startswith('touch@') else None
    keys = () if k == 'idle' or touch else tuple(k.split('+'))
    lines += [frame(keys, touch)] * int(n)
lines += [frame()] * 60000
open(sys.argv[1], 'w', newline='\n').write('\n'.join(lines) + '\n')
print('frames', len(lines) - 9)
