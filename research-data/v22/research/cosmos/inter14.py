from fetch14 import *
def url(u,**kw):return requests.Request('GET',u,params=kw).prepare().url
d={}
for i,k in enumerate(['2021-07-16T10:20:56.399','2019-12-22T01:22:27.741','2021-07-16T10:20:56.393']):
 d['lines%d.fits'%i]=url('https://dataportal.eso.org/dataPortal/soda/sync',ID='ivo://eso.org/ID?ADP.'+k,CIRCLE='55.531962 -47.207581 0.00065',BAND='6.48e-7 6.66e-7')
for gal,ra,de in [('NGC1433',55.50649,-47.22145),('NGC0628',24.173958,15.783667)]:
 d[gal+'.csv']=url('https://gea.esac.esa.int/tap-server/tap/sync',REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT TOP 10000 source_id,ra,dec,phot_g_mean_mag,pmra,pmdec,pmra_error,pmdec_error,parallax,parallax_error,ruwe FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.065))")
if __name__=='__main__':src.fetch(d)
