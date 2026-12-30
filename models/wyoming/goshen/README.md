# Goshen County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-goshen-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 4
- Index counts: `{"entries": 6, "finished": 0, "held": 2, "queued": 0, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [74002025](74002025/README.md) | South Torrington Union Pacific Depot | Torrington | `f29ecd03-ab93-4c8d-a39a-0919c99c1757` | held | HELD | 3.0 |
| [87000783](87000783/README.md) | US Post Office--Torrington Main | Torrington | `3dd47ebe-994c-4e88-85c3-0a1c38531636` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 66000755 Fort Laramie National Historic Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 69000190 Cheyenne-Black Hills Stage Route and Rawhide Buttes and Running Water Stage Stations — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75001901 Fort Laramie Three-Mile Hog Ranch — status unmatched, held: held-unmatched: ruin; candidate fragments loosely trace U but contradict collapsed/roofless state, no defensible footprint
- 84003665 Jay Em Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
