# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 22:10:45 2026

@author: wenbi
"""

import pandas as pda, matplotlib.pyplot as plt, numpy as np

da = pda.read_csv("a2_cleaned.csv")

player_stats = da.groupby("player")[["KDA", "KAST_pct", "ADR", "first_blood", "clutch_wins"]].mean()

print(player_stats)

normalize_pstats = (player_stats - player_stats.min())/(player_stats.max() - player_stats.min())

print(normalize_pstats)


#polar drawing

labels = normalize_pstats.columns

num = len(labels)

angles = np.linspace(0, 2*np.pi, num, endpoint=False).tolist()

angles += angles[:1]

kira_v = normalize_pstats.loc["Kira"].tolist()
kira_v += kira_v[:1]
mobo_v = normalize_pstats.loc["Mobo"].tolist()
mobo_v += mobo_v[:1]
ren_v = normalize_pstats.loc["Ren"].tolist()
ren_v += ren_v[:1]
sora_v = normalize_pstats.loc["Sora"].tolist()
sora_v += sora_v[:1]
vex_v = normalize_pstats.loc["Vex"].tolist()
vex_v += vex_v[:1]

players_data = {
    "Kira": {"data": kira_v, "color":"Crimson"},
    "Mobo": {"data": mobo_v, "color":"LightGreen"},
    "Ren": {"data": ren_v, "color":"ForestGreen"},
    "Sora": {"data": sora_v, "color":"MediumSlateBlue"},
    "Vex": {"data": vex_v, "color":"BlueViolet"}
    }

def draw_radar(players, file, title):
    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={"projection":"polar"})
    
    for name, info in players_data.items():
        data = info["data"]
        color = info["color"]
        
        if name in players:
            alpha_val = 0.4
            lw = 2
            label_text = name
            
        else:
            alpha_val = 0.05
            lw = 1
            label_text = None

        ax.plot(angles, data, color=color, linewidth=lw, linestyle="--", label=label_text)
        ax.fill(angles, data, color=color, alpha=alpha_val)
    
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(labels, fontsize=12, fontweight="bold")
    
        ax.set_title(title, fontsize=20, fontweight="bold", pad=20)

        ax.legend(loc="upper right", bbox_to_anchor=(1.2, 1.1))
    
    plt.savefig(file, dpi=300, bbox_inches="tight")
    plt.close(fig)

draw_radar(["Kira","Sora"], "a2_radar_1.png", "Kira vs Sora")
draw_radar(["Mobo","Ren","Vex"], "a2_radar_2.png", "Supports")
draw_radar(["Kira","Sora","Mobo","Ren","Vex"], "a2_radar_3.png", "Overall")
draw_radar(["Kira"], "Kira_MVP.png", "Kira MVP")
