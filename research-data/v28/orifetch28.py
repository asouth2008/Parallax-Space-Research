from webb28 import *
def fetch():
 obs=json.load(open('raw/ori-JWST.json'))['data']
 with ThreadPoolExecutor(3) as ex:
  for t in obs:
   if t['dataRights']=='PUBLIC' and t['proposal_id']=='1256' and t['filters'] in ['F150W2;F162M','F182M','F212N','F444W;F470N']:
    ex.submit(cam,t['obs_id'],83.80565,-5.34855,39)
if __name__=='__main__':fetch()
