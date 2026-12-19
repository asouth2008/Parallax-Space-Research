set -e
cd ../photometry
sed -e 's|hold/data/r01018|../cosmos/data/r01018|' -e 's|record/holdout|../cosmos/records/extra|' validate.py > fresh.py
sed -e 's|record/holdout|../cosmos/records/extra|' -e 's|record/predictions|../cosmos/records/predict|' predictions.py > freshp.py
python fresh.py
python freshp.py
sed -e 's|color/data/|../cosmos/data/r01008|' -e 's|record/colors|../cosmos/records/early|' -e 's|record/color_products|../cosmos/records/early_products|' multiband.py > freshe.py
python freshe.py
