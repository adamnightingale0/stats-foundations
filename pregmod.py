
import requests
ur1 = "https://github.com/AllenDowney/ThinkStats/raw/v3/data/2002FemPreg.dct"
downloaded1 = requests.get(ur1)
file_Path1 = "2002FemPreg.dct"
url2 = "https://github.com/AllenDowney/ThinkStats/raw/v3/data/2002FemPreg.dat.gz"
downloaded2 = requests.get(url2)
file_Path2 = "2002FemPreg.dat.gz"

with open(file_Path1, 'wb') as f:
    f.write(downloaded1.content)

with open(file_Path2, 'wb') as f:
    f.write(downloaded2.content)
    
import statadict, pandas as pd, numpy as np
dct_file = file_Path1
dat_file = file_Path2

from statadict import parse_stata_dict


def read_stata(dct_file, dat_file):
    stata_dict = parse_stata_dict(dct_file)
    resp = pd.read_fwf(
        dat_file,
        names=stata_dict.names,
        colspecs=stata_dict.colspecs,
        compression="gzip",
    )
    return resp

preg = read_stata(dct_file, dat_file)


