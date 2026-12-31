# Clearwater County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-clearwater-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 2, "held": 1, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [72000100](72000100/README.md) | Pierce Courthouse | Pierce | `78166f51-9fa6-486a-b5d2-151e7fabbc4a` | finished | PASS | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Final', 'scores': '4/4/4/3/3 = 3.60'}] |
| [84001114](84001114/README.md) | Brown's Creek CCC Camp Barracks | Weippe | `8d17090f-1644-4d27-846c-f0ab189269db` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}] |
| [89000133](89000133/README.md) | US Post Office--Orofino Main | Orofino | `b7f716ac-ee29-4057-83f7-6bb692c15dcf` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 100012272 Weippe Community Hall — status unmatched, held: no candidate footprint within 300m of NRHP point
- 66000309 Lolo Trail — status unmatched, held: site: tier S, never forced into a building footprint
- 66000310 Nez Perce National Historical Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000311 Weippe Prairie — status unmatched, held: site: tier S, never forced into a building footprint
- 82000384 Orofino Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
