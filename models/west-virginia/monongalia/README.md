# Monongalia County, West Virginia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `west-virginia-monongalia-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 50 · sculpt scripts: 0 · census refs without sculpt: 50
- Index counts: `{"entries": 50, "finished": 0, "held": 0, "queued": 26, "unmatched": 24, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|

## Census refs without a sculpt script yet

- 01001405 Chancery Hill Historic District (Boundary Increase) — status unmatched, held: no defensible footprint: nearest candidate 18.6m score 21.4
- 04000914 Fourth Ward School — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 04001597 Greenmont Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001046 Lynch Chapel United Methodist Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 100007608 Richwood Avenue Wall — status unmatched, held: structure: tier S, never forced into a building footprint
- 100007609 Deckers Creek Wall — status unmatched, held: structure: tier S, never forced into a building footprint
- 100007610 Eighth Street Stone Retaining Walls — status unmatched, held: structure: tier S, never forced into a building footprint
- 100011009 Morgantown Green Book Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000752 Wade, Alexander, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 70000658 Henry Clay Furnace — status unmatched, held: structure: tier S, never forced into a building footprint
- 72001290 Old Stone House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 73001922 Mason and Dixon Survey Terminal Point — status unmatched, held: site: tier S, never forced into a building footprint
- 74002014 Woodburn Circle — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74002015 Hamilton Farm Petroglyphs — status unmatched, held: site: tier S, never forced into a building footprint
- 78002806 Easton Roller Mill — status unmatched, held: no defensible footprint: nearest candidate 16.5m score 23.5
- 79002593 Old Morgantown Post Office — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 80004034 Stewart Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 81000604 Dents Run Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 82004327 Willey, Waitman T., House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 83003245 Harmony Grove Meeting House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 83003246 Walters House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84000683 Rogers House — status unmatched, held: no defensible footprint: nearest candidate 16.9m score 23.1
- 84003626 Cox, Judge Frank, House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003629 Harner Homestead — status unmatched, held: no defensible footprint: nearest candidate 244.2m score 0.0
- 84003631 Metropolitan Theatre — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 84003871 Old Watson Homestead House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85001514 Brown Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85001525 Monongalia County Courthouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003205 Stalnaker Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003206 Purinton House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003207 Oglebay Hall — status unmatched, held: no defensible footprint: nearest candidate 124.8m score 21.4
- 85003208 Moore, Elizabeth, Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003214 Seneca Glass Company Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 85003406 Women's Christian Temperance Union Community Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 87002525 St. Mary's Orthodox Church — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 89002309 Men's Hall — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 90001054 South Park Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000545 Camp Rhododendron — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91000546 Coopers Rock State Forest Superintendent's House and Garage — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 91001731 Vance Farmhouse — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 92000896 Second Ward Negro Elementary School — status unmatched, held: no defensible footprint: nearest candidate 22.1m score 17.9
- 93000225 Kern's Fort — status unmatched, held: no defensible footprint: nearest candidate 11.8m score 28.2
- 93001227 Ford House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 94000213 Anderson, D. I. B., Farm — status unmatched, held: no defensible footprint: nearest candidate 11.0m score 29.0
- 94001288 Dering Building — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 95000873 Kincaid and Arnett Feed and Flour Building — status unmatched, held: no defensible footprint: nearest candidate 28.5m score 11.5
- 96000441 Downtown Morgantown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 98001466 Morgantown Wharf and Warehouse Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000789 Hackney House — status queued, held: matched score>=34 in wave1 Overture part51; sculpt queued
- 99001401 Chancery Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
