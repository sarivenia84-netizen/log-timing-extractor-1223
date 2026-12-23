import os,re
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(o,exist_ok=True)
rx=re.compile(b'took=([0-9]{1,30})ms')
for f in os.listdir(d):
 if os.path.isfile(os.path.join(d,f)):
  s=0
  for m in rx.finditer(open(os.path.join(d,f),'rb').read()):s+=int(m.group(1))
  open(os.path.join(o,f.replace('.in','')+'.out'),'w').write(str(s))