from pathlib import Path
import os,sys
base=Path(os.getcwd());os.chdir('../photometry');sys.path.insert(0,os.getcwd())
exec(open('validate.py').read().replace("hold/data/r01018*parquet","../cosmos/data/r01008*f146*parquet").replace("record/holdout.csv","../cosmos/records/october.csv"))
exec(open('predictions.py').read().replace("record/holdout.csv","../cosmos/records/october.csv").replace("record/predictions.csv","../cosmos/records/oct_predict.csv"))
