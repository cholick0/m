import glob,re
p,=glob.glob('/input/*')
open(f'/output/{p[7:-2]}out','w').write(f'{sum(map(int,re.findall("took=(\d+)ms",open(p).read())))}')