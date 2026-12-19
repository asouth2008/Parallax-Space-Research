from find14 import *
import requests,concurrent.futures as cf
import sources13 as src
src.V=P
def tap(q):
 return requests.Request('GET','https://archive.eso.org/tap_cat/sync',params={'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':q}).prepare().url
def site(name,lon,lat,z):
 params=dict(format='text',COMMAND="'599'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'coord@399'",COORD_TYPE="'GEODETIC'",SITE_COORD=f"'{lon},{lat},{z}'",START_TIME="'2027-12-07 04:00'",STOP_TIME="'2027-12-07 07:00'",STEP_SIZE="'1 m'",QUANTITIES="'1,4,13,17,20,23'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'",CSV_FORMAT="'YES'")
 u=requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=params).prepare().url
 return (name+'.txt',u)
sites=[('Denver',-104.9903,39.7392,1.61),('Greenwich',0,51.48,.05),('Tokyo',139.69,35.68,.04),('Honolulu',-157.86,21.31,.01),('Santiago',-70.67,-33.45,.55),('CapeTown',18.42,-33.92,.03),('Sydney',151.21,-33.87,.03),('Nairobi',36.82,-1.29,1.8),('Delhi',77.21,28.61,.22),('LaPalma',-17.89,28.76,2.4)]
if __name__=='__main__':
 src.fetch(dict([('eso.csv',tap("SELECT * FROM TAP_SCHEMA.tables WHERE table_name LIKE '%phang%'")),('eso2.csv',tap("SELECT * FROM TAP_SCHEMA.tables WHERE description LIKE '%PHANGS%'")),('eso.html','https://www.eso.org/qi/catalog/show/436'),('phangs.html','https://www.phangs.org/data')]+[site(*p) for p in sites]))
