from pathlib import Path
src=Path('roots.py').read_text()
src=src.replace("for method in (['all','pair'] if fam==39 else ['all']):","if fam!=39:continue\n  for method in np.arange(0.,1.202,.01):").replace("b=B[:2].mean(0) if method=='pair' else B.mean(0)","b=B.mean(0)+method*(B[:2].mean(0)-B.mean(0))").replace('81);X','161);X').replace('+.025]', '+.0125]').replace('81,81','161,161').replace("put('solutions'","put('fold_scan'").replace("put('roots'","put('fold_points'").replace("put('stationary'","put('fold_images'")
exec(src.split("print(s[s.method")[0])
for team,t in s.groupby('model'):
 print(team,t.groupby('matched').method.agg(['min','max','size']))
 print(t.nsmallest(1,'rms_image_arcsec').to_string(index=False))
