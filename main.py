import os,re
g=os.getenv
i,o=[g(f"MAKEFUN_{x}_DIR","/"+x.lower())for x in("INPUT","OUTPUT")]
f,=os.listdir(i)
open(o+"/"+f[:-2]+"out","w").write(str(sum(map(int,re.findall("took=(\d+)ms",open(i+"/"+f).read())))))