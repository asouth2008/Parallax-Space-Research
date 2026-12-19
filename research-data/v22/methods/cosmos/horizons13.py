from sources13 import *
def jupiter():
 params=dict(format='text',COMMAND="'599'",OBJ_DATA="'YES'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'OBSERVER'",CENTER="'500@399'",START_TIME="'2027-12-07 04:00'",STOP_TIME="'2027-12-07 07:00'",STEP_SIZE="'1 m'",QUANTITIES="'1,13,14,20,21,23'",ANG_FORMAT="'DEG'",EXTRA_PREC="'YES'",CSV_FORMAT="'YES'")
 u=requests.Request('GET','https://ssd.jpl.nasa.gov/api/horizons.api',params=params).prepare().url
 get(('jupiter.txt',u))
if __name__=='__main__':jupiter()
