from pairget import *
from gaiaquery import tap
run({'columns.csv':tap("SELECT table_name,column_name,unit,description FROM TAP_SCHEMA.columns WHERE table_name IN ('gaiadr4.nss_acceleration_astro','gaiadr4.nss_two_body_orbit','gaiadr4.nss_resolved_pair')")})
