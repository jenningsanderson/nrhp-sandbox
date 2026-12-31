# Kenai Peninsula County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-kenai-peninsula-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 29 · sculpt scripts: 9 · packages built: 9 · package failures: 0 · census refs without sculpt: 20
- Index counts: `{"entries": 29, "finished": 3, "held": 6, "queued": 0, "unmatched": 20, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000023](01000023/README.md) | Thorn--Stingley House | Homer | `ca8f1412-00b7-4570-86ff-30dfe843a05b` | held | HELD | 3.4 |
| [78003425](78003425/README.md) | Cooper Landing Post Office | Cooper Landing | `8eea588b-59fe-4e68-ae1e-8c232bce1a1b` | held | HELD | 3.2 |
| [78003426](78003426/README.md) | Holy Transfiguration of Our Lord Chapel | Ninilchik | `26ce3a9e-8fea-476f-b092-a254127f6496` | finished | PASS | 4.0 |
| [79003762](79003762/README.md) | St. Peter's Episcopal Church | Seward | `acbbedd6-dd33-422b-a618-59f9ecba41e9` | finished | PASS | 3.6 |
| [80004575](80004575/README.md) | Van Gilder Hotel | Seward | `2c4eab4f-925c-4da1-a327-4c21ad9d4421` | finished | PASS | 3.9 |
| [80004587](80004587/README.md) | Sts. Sergius and Herman of Valaam Church | English Bay | `909afbca-bddb-4aa8-9c23-bf5f115bff54` | held | HELD | 2.4 |
| [80004588](80004588/README.md) | St. Nicholas Chapel | Seldovia | `22d507e9-f3a1-4b86-b13b-40d0258e7f02` | held | HELD | 3.6 |
| [87000652](87000652/README.md) | Seward Depot | Seward | `bab17ccb-79db-4c47-a5bc-7b56312fff9e` | held | HELD | 3.4 |
| [88000710](88000710/README.md) | Brown & Hawkins Store | Seward | `fe5ada85-398f-42e0-a6e4-07652ada37f0` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 00000385 Berg, Andrew, Cabin — status unmatched, held: remote Berg Cabin; Text PDF HTTP 500, nearest pool footprint 954m away, no defensible footprint, tier C
- 00000424 Johnson, Harry A., Trapline Cabin — status unmatched, held: remote Johnson Trapline Cabin; Text+Photos HTTP 500 (not digitized), no Overture candidates, tier C
- 06000515 Hoben Park — status unmatched, held: site: tier S, never forced into a building footprint
- 08000904 Soldotna Post Office — status unmatched, held: documented 16x18ft log Soldotna Post Office; nearest pool footprint 120m is large commercial building, no defensible footprint, tier C
- 100007802 Fort McGilvray Historic Archaeological District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009319 Snug Harbor Packing Company — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000898 Church of the Assumption of the Virgin Mary — status unmatched, held: Church of the Assumption complex of church/rectory/chapel (NHL); no footprint in supplied matches/pool data within 2.5km (data limitation), tier C
- 72001583 Hope Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75002159 Alaska Nellie's Homestead — status unmatched, held: Alaska Nellie homestead, three buildings remain; nearest named footprint is Moose Pass Mercantile 220m away (wrong building), tier C
- 77001573 Holm, Victor, Cabin — status unmatched, held: documented 13x15ft Holm log cabin; nearest pool footprint 2108m away, tier C
- 77001576 Alaska Central Railroad: Tunnel No. 1 — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 77001577 Diversion Tunnel — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 78003419 Hirshey Mine — status unmatched, held: site: tier S, never forced into a building footprint
- 78003424 Coal Village Site — status unmatched, held: site: tier S, never forced into a building footprint
- 78003429 Ballaine House — status unmatched, held: documented 22x45ft Ballaine House; nearest named footprints are churches/AVTEC, no defensible footprint, tier C
- 78003430 Swetman House — status unmatched, held: nearest footprint is Seward City Hall 46m away; documented 17.5x25ft Swetman stucco cottage footprint absent, tier C
- 79003761 Lauritsen Cabin — status unmatched, held: documented 27x13ft Lauritsen log cabin; no Overture candidates, tier C
- 80004574 Government Cable Office — status unmatched, held: nearest candidate 540m2 block at 39m vs documented 25x30ft Government Cable Office; identity as merged block not defensible from supplied data, tier C
- 86001475 Cooper Landing Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 95001146 Lee, Jesse, Home for Children — status unmatched, held: Jesse Lee Home complex (Jewel Guard/Balto/Goode remains); nearest footprint 235m unrelated, tier C
