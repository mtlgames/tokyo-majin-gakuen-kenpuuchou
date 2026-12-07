"""Drop manifest rows whose sheet file is gone (pages moved out for a re-tour)."""
import os
import sys

m = sys.argv[1]
rows = open(m, encoding='utf-8').read().splitlines()
keep = [r for r in rows if os.path.exists(r.split('\t')[1].replace('\\', '/'))]
open(m, 'w', encoding='utf-8', newline='\n').write(''.join(r + '\n' for r in keep))
print(len(rows) - len(keep), 'dropped,', len(keep), 'kept')
