# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 19:58:00 2026

@author: wenbi
"""

import csv as csv, random as rnd

rnd.seed(3020)


maps = ["Ascent", "Bind", "Haven", "Split", "Lotus"]
team = "Nova Campus"
rows = []
match_id = 1

win_prob = {"Ascent":0.6, "Bind":0.4, "Haven":0.57, "Split":0.49, "Lotus":0.521}
econ_win = {"eco":0.25, "force":0.4, "full":0.58}

for m in maps:
    rounds = rnd.randint(20, 28)
    
    starting_side = rnd.choice(["Attacker", "Defender"])
    for r in range(1, rounds+1):
        if r <= 12:
            side = starting_side
        else:
            swaps = (r-1)//12
            if swaps % 2 == 1:
                side = "Defender" if starting_side == "Attacker" else "Attacker"
            else:
                side = starting_side
                
        econ = rnd.choice(["eco", "force", "full"])
        
        current_win_prob = win_prob.get(m)*0.5+econ_win.get(econ)*0.5
        round_win = 1 if rnd.random() < current_win_prob else 0
        first_kill = 1 if rnd.random() < 0.45 else 0
        
        rows.append([f"M{match_id:02d}", m, team, r, side, round_win, econ, first_kill])
        
    match_id += 1
    
#errors
total_rows = len(rows)

for i in rnd.sample(range(total_rows), 4):
    rows[i][6] = ""
    
for i in rnd.sample(range(total_rows), 4):
    rows[i][7] = "" 
    
teamformats = ["nova campus", "NOVA CAMPUS", "Nova campus", "nova Campus"]
for i in rnd.sample(range(total_rows), 4):
    rows[i][2] = rnd.choice(teamformats)
    
mapformats = {"Ascent": ["ascent", "ASCENT", " Ascent"], 
              "Bind": ["bind", "BIND", " Bind"], 
              "Haven": ["haven", "HAVEN", " Haven"],
              "Split": ["split", "SPLIT", " Split"],
              "Lotus": ["lotus", "LOTUS", " Lotus"]}

for i in rnd.sample(range(total_rows), 3):
    original_map = rows[i][1]
    rows[i][1] = rnd.choice(mapformats[original_map])
    
duplicate_i = rnd.sample(range(total_rows), 2)
for i in duplicate_i:
    rows.append(rows[i].copy())
    
rnd.shuffle(rows)

with open("a1_raw.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["match_id", "map", "team", "round", "side", "round_win", "economy_tier", "first_kill"])
    writer.writerows(rows)
