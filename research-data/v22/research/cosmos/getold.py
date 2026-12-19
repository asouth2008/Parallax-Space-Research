from newbands import *
t=Table.read(P/'old.ecsv')
run({r['obs_id']+'.fits':mast(r) for r in t if r['obs_id'].endswith(('j8pu47','j8pu3z','jboa26','jboa70','jboa66'))},4)
