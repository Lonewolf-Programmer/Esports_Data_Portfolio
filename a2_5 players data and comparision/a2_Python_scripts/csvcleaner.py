# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 16:57:39 2026

@author: wenbi
"""

import pandas as pda

da = pda.read_csv("a2_raw.csv")

print(da.isnull().sum())

da["ADR"] = da.groupby("player")["ADR"].transform(lambda x : x.fillna(x.mean()))
da["ADR"] = da["ADR"].round(2)

da["clutch_wins"] = da.groupby("player")["clutch_wins"].transform(lambda x : x.fillna(x.mean()))
da["clutch_wins"] = da["clutch_wins"].astype(int)

print(da.isnull().sum())

da.to_csv("a2_cleaned.csv", index=False)
