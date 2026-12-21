# Geospatial data science projects

I'm learning to build the models behind a ride app: how long a trip takes, how drivers and passengers find each other, and how to search for a place in Almaty. Each folder is one project with its own README.

| Folder | What's inside | Status |
|---|---|---|
| [m00_environment](m00_environment/) | PostGIS and OpenSearch in Docker, and a check that both find the same places within 2 km | ✅ Done |
| [m01_spatial_indexing](m01_spatial_indexing/) | Geohash from scratch, then H3 and S2 compared on one Almaty district | ✅ Done |
| [m02_eta](m02_eta/) | How long a New York taxi trip takes: simple baselines, LightGBM, then a road router with a model on top | 🟡 Dec 2026 – Mar 2027 |
| m03_marketplace | A simulated ride market with bids: SQL metrics, a dashboard, an A/B test | ⬜ Apr – May 2027 |
| m04_place_search | Place and address search for Almaty | ⬜ Jun – Aug 2027 |
| m05_service | Search and travel time in one service | ⬜ Sep – Nov 2027 |

## Results so far

- **Two databases, two Earths.** For "restaurants within 2 km", PostGIS and OpenSearch disagreed on 17 of 10,533 pairs. All 17 were within 5 m of the edge, because one measures on an ellipsoid and the other on a sphere. [Details](m00_environment/README.md)
- **Web Mercator stretches distance.** In Almaty it gives 37% too much. [Notebook](m00_environment/notebooks/day2.ipynb)
- **One geohash cell is not enough.** It finds 63% of the places within 100 m on average, and all of them once you add the 8 neighbours. [Notebook](m01_spatial_indexing/notebooks/m1_d6.ipynb)
- **H3 parents are approximate.** Rolling cells up from resolution 9 to 7 puts 5.5% of Almaty places in the wrong cell. S2 has no such error. [Notebook](m01_spatial_indexing/notebooks/m1_d9.ipynb)

## Run it

```bash
make setup   # create .venv and install everything
make lab     # open Jupyter
make up      # PostGIS, OpenSearch, Redis, MinIO in Docker (copy .env.example to .env first)
make data    # download Overture places for Almaty into data/
```

On Windows, use Git Bash with `make` installed (for example `winget install GnuWin32.Make`), or run the commands from the [Makefile](Makefile) directly.

## Other files

- [numbers.md](numbers.md): measurements with the date and the commit
- [stories.md](stories.md): decisions and the reasons for them
- `src/geosearch/`: code shared between projects
- `data/`: not in the repo
