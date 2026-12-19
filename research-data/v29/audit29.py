"""Numerical replay using only the v29 archive and database."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv,json,os,shutil,sqlite3,subprocess,sys
import numpy as np
from scipy.stats import spearmanr
here=Path(__file__).resolve().parent
db=Path(sys.argv[1]).resolve()
os.environ.update(OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
with TemporaryDirectory() as t:
 t=Path(t);o=t/'out';o.mkdir()
 for name in ('train.json','control29.json','train.npz','control29.npz','hi.csv','tracers.csv','estimates.csv'):
  shutil.copyfile(here/name,o/name)
 def run(name,*args):
  subprocess.run([sys.executable,str(here/(name+'29.py')),*args],cwd=t,check=True)
 for name in ['disk','mass']:run(name,db)
 run('revisit','--first');run('revisit')
 run('clock',db);run('alias',db)
 def read(name):return list(csv.DictReader(name.open()))
 for f in ['perspective','forces','curves','mass','rotation29','poles','pole_draws','pairs','phase']:
  orig=read(here/(f+'.csv'));calc=read(o/(f+'.csv'))
  assert len(orig)==len(calc)
  for a,b in zip(orig,calc):
   for k,v in a.items():
    if v!=b[k]:assert np.isclose(float(v),float(b[k]),rtol=1e-6,atol=1e-7),(f,k,v,b[k])
 pairs=np.array([float(r['dv']) for r in read(here/'pairs.csv') if float(r['sep'])>.03])
 print('Beyond 30 pc',len(pairs),np.median(pairs),np.percentile(np.median(np.random.default_rng(2026).choice(pairs,(3000,len(pairs))),1),[16,84]))
 assert len(pairs)==77 and 28<np.median(pairs)<29
 arr=read(here/'lanes.csv')
 rho=spearmanr([float(v['lnColor']) for v in arr],[float(v['lnIR']) for v in arr]).statistic
 assert abs(rho-.426206334)<1e-7
 clock=json.loads((o/'clock.json').read_text());alias=json.loads((o/'alias.json').read_text())
 assert abs(clock['r']-.87937624)<1e-5 and abs(alias['period']-102.683816)<.0001
 con=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
 assert con.execute('pragma integrity_check').fetchall()==[('ok',)]
 assert con.execute("select count(distinct id),count(earlier) from modulation29").fetchone()==(190,41)
 assert con.execute("select count(distinct key) from neighbors29").fetchone()==(32,)
 assert con.execute("select count(*) from fields29").fetchone()==(19,)
 assert con.execute("select count(*) from spin_orbit29").fetchone()==(48,)
 for flag in [4096,4100]:
  for day in [18,19]:
   rows=con.execute("SELECT p.flux,p.fit FROM phase29 p JOIN estimates29 e USING(id) WHERE e.image_flags=? and day=?",(flag,day)).fetchall()
   if rows:print('flags',day,flag,len(rows),np.corrcoef(np.array(rows).T)[0,1])
 print('verified clocks, pairs, poles, held-out fields, forces, rank',rho)
