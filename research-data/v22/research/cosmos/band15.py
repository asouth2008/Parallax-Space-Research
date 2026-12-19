from ulx15 import *
fetch({'wfi.html':'https://science.nasa.gov/mission/roman-space-telescope/wfi-technical/',**{b+'.xml':'https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID=Roman/WFI.'+b for b in ['F158','F184']}})
fetch({'through.zip':'https://raw.githubusercontent.com/RomanSpaceTelescope/roman-technical-information/main/roman_technical_information/data/WideFieldInstrument/Imaging/EffectiveAreas/Roman_effarea_tables_20240327.zip'})
