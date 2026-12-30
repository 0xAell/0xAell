# What counts as a drop?

[Ael](https://github.com/0xAell) · [Aeternum](https://github.com/0xAell/Aeternum) · [Source records](https://github.com/0xAell/Aeternum/blob/8b659c9cea57a59f0782b6d26e37e0574c10abd6/docs/boss-audit/drops.tsv)

Suppose you’re looking for **Rockslicer** in *World of Warcraft: Forever*. Can you get it from Rhahk’Zor in the Deadmines? Yes. How often does it drop?

The [seven source tags on that item](https://github.com/0xAell/Aeternum/tree/8b659c9cea57a59f0782b6d26e37e0574c10abd6/docs/boss-audit#the-deadmines) can’t tell you the odds. Some point to guides. Two come from the same recorder, which logs both looting an enemy and rolling for an item. The table doesn’t say how many times the group left empty-handed.

## What the player sees

For Aeternum, my dungeon map add-on, I group reports by dungeon, boss and item. Here’s how the evidence changes what players see for one boss.

| Item | Evidence | Where it goes |
| --- | --- | --- |
| Rockslicer (`872`) | Players looted it directly and guides list it. | First group in the loot menu |
| Guard’s Chain Shirt plans (`251341`) | A player recorded the drop. The guides in this audit don’t list it. | Other recorded drops |
| Filigreed Pristine Gown pattern (`253902`) | The party rolled for it during the encounter. The record doesn’t identify which enemy dropped it. | Encounter rolls |
| Buccaneer’s Bracers (`14166`) | Only the old catalogue links them to this boss. | Left out of the menu |

The [Python audit](https://github.com/0xAell/Aeternum/blob/8b659c9cea57a59f0782b6d26e37e0574c10abd6/tools/audit_bosses.py#L314-L341) assigns each row a category. The [Lua importer](https://github.com/0xAell/Aeternum/blob/8b659c9cea57a59f0782b6d26e37e0574c10abd6/tools/import_norgannon.lua#L362-L393) packs the groups into a list for each boss. When a player opens the map, the [menu](https://github.com/0xAell/Aeternum/blob/8b659c9cea57a59f0782b6d26e37e0574c10abd6/UI.lua#L52-L72) uses the group boundaries to keep the labels intact as it filters out gear the character can’t use.

The [menu test](https://github.com/0xAell/Aeternum/blob/8b659c9cea57a59f0782b6d26e37e0574c10abd6/tests/run.lua#L1735-L1747) checks all four item IDs, including the one that should never appear.

## Check the counts

The [0.8.2 release](https://github.com/0xAell/Aeternum/releases/tag/v0.8.2) includes **1,690** of the **2,384** combinations in the audit. Of those, 594 had direct evidence, 29 had an encounter roll as their strongest evidence and 1,067 relied on guides. The other 694 remain in the audit so anyone can review what was left out.

To reproduce the breakdown, run this with Python 3.9 or later from the root of the [Aeternum 0.8.2 checkout](https://github.com/0xAell/Aeternum/tree/8b659c9cea57a59f0782b6d26e37e0574c10abd6). It reads the committed table offline.

```python
import csv
from collections import Counter

seen = set()
groups = Counter()
with open("docs/boss-audit/drops.tsv", encoding="utf-8", newline="") as source:
    for row in csv.DictReader(source, delimiter="\t"):
        key = row["dungeon"], row["npc"], row["item"]
        if key in seen:
            raise ValueError(f"Duplicate record {key}")
        seen.add(key)
        groups[row["display"]] += 1

print("Reviewed", len(seen))
print("Included", len(seen) - groups["withheld"])
print("Direct evidence", groups["featured"] + groups["other"])
print("Encounter rolls", groups["encounter"])
print("Guide entries", groups["guide"])
print("Withheld", groups["withheld"])
```

To estimate a drop rate, I’d collect fights under the same loot rules, count each fight once and include the misses. Until then, the map can show where someone found Rockslicer and leave the odds open.

[Read the full audit](https://github.com/0xAell/Aeternum/tree/8b659c9cea57a59f0782b6d26e37e0574c10abd6/docs/boss-audit#reading-the-evidence) · [More projects](PROJECTS.md)
