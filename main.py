import glob,re
f,=glob.glob('/in*/*')
open(f.replace('in','out'),'w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))))