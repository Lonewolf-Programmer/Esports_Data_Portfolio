# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 17:28:30 2026

@author: wenbi
"""

import pandas as pda

df = pda.read_csv("a1_raw.csv")

print(df.isnull().sum())

#filling all blank with Unknown
df["economy_tier"] = df["economy_tier"].fillna("Unknown")
df["first_kill"] = df["first_kill"].fillna("NA")


#formatting both teams and maps text format
df["team"] = df["team"].str.strip().str.title()
df["map"] = df["map"].str.strip().str.title()


#deleting duplicates
print(df.duplicated())
df.drop_duplicates()


#rearranging dataset
df = df.sort_values(["match_id", "round"])


#output as new csv
df = df.reset_index(drop=True)
df.to_csv("a1_cleaned.csv", index=False)
