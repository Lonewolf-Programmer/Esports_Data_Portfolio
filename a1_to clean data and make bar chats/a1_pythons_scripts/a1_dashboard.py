# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 19:32:15 2026

@author: wenbi
"""

import pandas as pda, matplotlib.pyplot as plt

df = pda.read_csv("a1_cleaned.csv")

print(df.isnull().sum()) #NA in first_kill is null 

map_winrate = df.groupby("map")["round_win"].mean()
econ_winrate = df[df["economy_tier"] != "Unknown"].groupby("economy_tier")["round_win"].mean()

print(map_winrate, econ_winrate)

#plotting

fig, ax = plt.subplots(1, 2, figsize=(14, 6))

map_colors = []
for r in map_winrate:
    if r >= 0.5:
        map_colors.append("PaleGreen")
    elif r <= 0.35:
        map_colors.append("Red")
    else:
        map_colors.append("LightSalmon")
        
econ_colors = []
for r in econ_winrate:
    if r >= 0.5:
        econ_colors.append("DarkSeaGreen")
    elif r <= 0.35:
        econ_colors.append("LightCoral")
    else:
        econ_colors.append("Coral")


ax[0].bar(map_winrate.index, map_winrate.values, color = map_colors, width=0.5)
ax[0].set_title("Win Rate of Each Map", fontfamily="sans-serif", fontweight="bold", fontsize=14, color="#000000")
ax[0].set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax[0].set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
ax[0].tick_params(axis='x', rotation=45)
ax[0].set_xlabel("Maps", fontfamily="sans-serif", fontsize=11, color="#999999")
ax[0].set_ylabel("Win Rate", fontfamily="sans-serif", fontsize=11, color="#999999")


ax[1].bar(econ_winrate.index, econ_winrate.values, color = econ_colors, width=0.5)
ax[1].bar_label(ax[1].containers[0], fmt="%.2f")
ax[1].set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax[1].set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
ax[1].set_title("Win Rate by Different Economy Buys", fontfamily="sans-serif", fontweight="bold", fontsize=14, color="#000000")
ax[1].set_xlabel("Economy Buys", fontfamily="sans-serif", fontsize=11, color="#999999")
ax[1].set_ylabel("Win Rate", fontfamily="sans-serif", fontsize=11, color="#999999")

plt.tight_layout()
plt.savefig("a1_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()
