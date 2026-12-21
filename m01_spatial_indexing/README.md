# Module 1: Spatial indexing

**Status:** ✅ Done, closed on 21 December 2026

How to turn a point into a key that finds its neighbours fast: geohash, H3 and S2 on the same places in Almaty.

## What I built

| What | Where |
|---|---|
| Geohash from scratch: encode, decode and the 8 neighbours, checked on 10,000 random points | [m1_d6](notebooks/m1_d6.ipynb) |
| H3 basics: cell sizes, rings, polygon to cells | [m1_d8](notebooks/m1_d8.ipynb), [map](notebooks/m01/h3_disk.html) |
| H3 and S2 on the Bostandyk district (98.6 km²), with my own S2 coverer | [m1_d9](notebooks/m1_d9.ipynb), [map](notebooks/m01/s2_vs_h3.html) |
| A downloader for New York taxi trips of 2015, hour by hour, and a first look at one day | [download_taxi.py](scripts/download_taxi.py), [m1_d10](notebooks/m1_d10.ipynb) |

## Results

| Question | Answer |
|---|---|
| Does one geohash cell find every place within 100 m? | No, 63% on average. With the 8 neighbours, 100% |
| Are cells with consecutive ids neighbours on the map? | S2: 90% of pairs. H3: 44% |
| Can you roll H3 cells up to their parents? | Only roughly. From resolution 9 to 7, 5.5% of places land in the wrong cell. In S2, none |
| How many cells describe the district with an error under 5%? | S2: 705. H3: 894 after `compact_cells`, 5,472 without it |

## Which one I'd pick

- **Demand map:** H3. The cells are almost the same size, and all six neighbours are equally far.
- **Geofence:** S2. Cells nest exactly, so "is this point inside" is a few range scans.
- **Nearest driver:** H3 rings, then the exact distance. Geohash with 9 cells works when the store only has sorted keys.

## What I left out

A demand map and a nearest-driver benchmark. I dropped both to start on travel time. The 2015 trips were downloaded without drop-off points, so [m02_eta](../m02_eta/) uses another dataset.
