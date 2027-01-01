# Montrose County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-montrose-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 13 · census refs without sculpt: 15
- Index counts: `{"entries": 28, "finished": 1, "held": 12, "queued": 0, "unmatched": 15, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000196](03000196/README.md) | Sherman and Ross Block Building | Montrose | `784184c1-7577-4689-81ed-36490ca43cfd` | held | HELD | 2.9 |
| [04000259](04000259/README.md) | Montrose Masonic Temple, Lodge No. 63 | Montrose | `e5d042db-13d4-4b4a-92a5-a55c506f5c0b` | held | HELD | 2.4 |
| [04000260](04000260/README.md) | Benevolent and Protective Order of Elks Lodge | Montrose | `6f068eaf-fcf1-42c5-8391-fc50c7ebeb96` | held | HELD | 3.2 |
| [04001464](04001464/README.md) | Silesca Ranger Station | Grand Mesa | `e032c885-5347-435f-a75b-02e6884e9ec7` | held | HELD | 3.3 |
| [100005380](100005380/README.md) | Montrose Fruit & Produce Association Building | Montrose | `d12627aa-16bc-43ea-95d3-3dd9fa344050` | held | HELD | 1.8 |
| [100010081](100010081/README.md) | Knights of Pythias (KP) Building | Montrose | `3632c35e-e7d0-41b0-87a3-42e773d3e4e2` | held | HELD | 1.5 |
| [80000916](80000916/README.md) | Townsend, Thomas B., House | Montrose | `8583a91a-43f2-40b7-8a13-87ac0dd7ea5a` | held | HELD | 3.2 |
| [82002308](82002308/README.md) | Denver and Rio Grande Depot | Montrose | `30141ce7-3cde-47fa-8279-be8ea730c93c` | finished | PASS | 3.6 |
| [82002309](82002309/README.md) | Montrose City Hall | Montrose | `30884973-6bd4-478e-80bf-5a67c68bd786` | held | HELD | 2.9 |
| [86000183](86000183/README.md) | US Post Office--Montrose Main | Montrose | `649bf7ac-de27-48b8-8517-c1a648b517d7` | held | HELD | 2.8 |
| [88001016](88001016/README.md) | Lathrop, J. V., House | Montrose | `abd7df51-96b3-482f-a313-bef950ed6260` | held | HELD | 3.2 |
| [94000040](94000040/README.md) | Montrose County Courthouse | Montrose | `87365843-2ebe-4f49-94f9-c4c9e91635bc` | held | HELD | 3.4 |
| [99001407](99001407/README.md) | Methodist Episcopal Church of Montrose | Montrose | `67e30feb-2f86-4adf-b29a-57378fc5a9ca` | held | HELD | 2.3 |

## Census refs without a sculpt script yet

- 02001150 Dolores River Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 05001181 North Rim Road, Black Canyon of the Gunnison National Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000222 Denver & Rio Grande Western Railroad Caboose No. 0577 — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000223 Denver & Rio Grande Western Railroad Locomotive No. 278 and Tender — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000568 Denver & Rio Grande Railroad Box Outfit Car No. 04414 — status unmatched, held: structure: tier S, never forced into a building footprint
- 09000669 Denver & Rio Grande Western Railroad Boxcar No. 3132 — status unmatched, held: structure: tier S, never forced into a building footprint
- 09001276 Denver & Rio Grande Western Railroad Stock Car No. 5620 — status unmatched, held: structure: tier S, never forced into a building footprint
- 09001277 Denver & Rio Grande Western Railroad Stock Car No. 5679D — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000237 Rio Grande Southern Railroad Derrick Car — status unmatched, held: structure: tier S, never forced into a building footprint
- 100004211 Fetz-Keller Ranch Headquarters — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000167 Ute Memorial Site — status unmatched, held: site: tier S, never forced into a building footprint
- 76000172 D & RG Narrow Gauge Trestle — status unmatched, held: structure: tier S, never forced into a building footprint
- 79000616 Gunnison Tunnel — status unmatched, held: structure: tier S, never forced into a building footprint
- 80000917 Hanging Flume — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001685 US Bureau of Reclamation Project Office Building — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
