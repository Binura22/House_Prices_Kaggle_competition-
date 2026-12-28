import zipfile

with zipfile.ZipFile(
    "house-prices-advanced-regression-techniques.zip"
) as zip_file:
    zip_file.extractall("data/01_raw")