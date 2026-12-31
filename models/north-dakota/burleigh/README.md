# Burleigh County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-burleigh-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 27 · sculpt scripts: 21 · packages built: 21 · package failures: 0 · census refs without sculpt: 8
- Index counts: `{"entries": 27, "finished": 1, "held": 18, "queued": 0, "unmatched": 8, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000992](00000992/README.md) | Brandt, Dr. Albert M. and Evelyn M., House | Bismarck | `e29998c2-2104-44e1-bb3d-4aeb4451c52e` | held | HELD | 3.2 |
| [06000636](06000636/README.md) | Grady, Fred and Gladys, House | Bismarck | `25a10c4e-4b92-4076-901f-83784ac92c58` | held | HELD | 2.9 |
| [06000637](06000637/README.md) | Lundquist, Oliver and Gertrude, House | Bismarck | `493565b1-acff-4e3a-8cf3-178a3c389625` | held | HELD | 2.9 |
| [100005177](100005177/README.md) | Our Lady of the Annunciation Chapel at Annunciation Priory | Bismarck | `87692453-6406-4c95-82ca-c0bdf468ef40` | held | HELD | 2.7 |
| [100007065](100007065/README.md) | St. George's Episcopal Memorial Church | Bismarck | `4687fb7b-c5b9-45be-aca2-8a95811d7155` | held | HELD | 3.2 |
| [10000998](10000998/README.md) | Depression Era Work Relief Construction Features at Menoken State Historic Site | Bismarck | `c91ebb69-6329-4c32-988c-0bd143ad1f9e` | held | HELD | 2.9 |
| [100012055](100012055/README.md) | Byrne, Patrick E., House | Bismarck | `90d68458-9917-4f8c-9497-d4c3c3aab324` | held | HELD | 3.4 |
| [11000786](11000786/README.md) | Florence Lake School No. 3 | Wing | `f94fe916-a979-460d-96be-af60b03eb897` | held | HELD | 3.0 |
| [14000896](14000896/README.md) | Depression Era Work Relief Construction Features at Double Ditch Indian Village Site State Historic Site | Bismarck | `317ce6ea-277b-4ff8-8244-a1e37ae0676c` | held | HELD | 3.0 |
| [75001301](75001301/README.md) | Former North Dakota Executive Mansion | Bismarck | `8ff69dc6-c208-4a0b-b26f-0d0577faa91b` | held | HELD | 3.0 |
| [75001302](75001302/README.md) | Towne-Williams House | Bismarck | `6a75f33c-54cb-4404-b983-a3a87ff9d2eb` | held | HELD | 3.3 |
| [76001351](76001351/README.md) | Bismarck Civic Auditorium | Bismarck | `e52c58f7-88db-49b0-80c4-ef22df12cc5b` | held | HELD | 3.4 |
| [76001352](76001352/README.md) | Patterson Hotel | Bismarck | `46cac45a-e736-4cbc-a878-9001ce22527d` | held | HELD | 2.4 |
| [76001353](76001353/README.md) | U.S. Post Office and Courthouse | Bismarck | `3574d085-592c-42c3-bb70-a23e0ab7bf41` | finished | PASS | 3.5 |
| [77001022](77001022/README.md) | Northern Pacific Railway Depot | Bismarck | `02d82595-580d-4991-b367-6ddd4598088b` | held | HELD | 3.1 |
| [82001309](82001309/README.md) | Bismarck Tribune Building | Bismarck | `7e8d7d96-ab9f-4bd6-a6cf-6c162c352a6b` | held | HELD | 2.7 |
| [82001310](82001310/README.md) | Patterson, E. G., Building | Bismarck | `46cac45a-e736-4cbc-a878-9001ce22527d` | held | HELD | 2.6 |
| [83001927](83001927/README.md) | Soo Hotel | Bismarck | `46cac45a-e736-4cbc-a878-9001ce22527d` | held | HELD | 2.7 |
| [83004060](83004060/README.md) | Webb Brothers Block | Bismarck | `433a6b59-5ec3-46a4-aeff-54b7cf28682e` | held | HELD | 2.5 |
| [84002759](84002759/README.md) | Van Horn Hotel | Bismarck | `656156d5-33b6-41ee-89ca-f3d43f07f40f` | held | HELD | 2.8 |
| [85002980](85002980/README.md) | Burleigh County Courthouse | Bismarck | `618888e6-71ca-41ea-964c-d871edb74901` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 01001188 Downtown Bismarck Historic District — status unmatched, held: district tier S: Downtown Bismarck Historic District, census only, never forced into a building footprint
- 10000138 Bismarck Cathedral Area Historic District (Boundary Increase II) — status unmatched, held: district tier S: Bismarck Cathedral Area Historic District (Boundary Increase II), census only, never forced into a building footprint
- 100007875 Highland Acres Historic District — status unmatched, held: district tier S: Highland Acres Historic District, census only, never forced into a building footprint
- 100010467 Highland Acres Historic District (Boundary Increase) — status unmatched, held: district tier S: Highland Acres Historic District (Boundary Increase), census only, never forced into a building footprint
- 72001004 Camp Hancock Site — status unmatched, held: site tier S: Camp Hancock Site, census only, never forced into a building footprint
- 78001990 Chief Looking's Village site (32BL3) — status unmatched, held: site tier S: Chief Looking's Village site (32BL3), census only, never forced into a building footprint
- 80002908 Bismarck Cathedral Area Historic District — status unmatched, held: district tier S: Bismarck Cathedral Area Historic District, census only, never forced into a building footprint
- 97001142 Bismarck Cathedral Area Historic District (Boundary Increase) — status unmatched, held: district tier S: Bismarck Cathedral Area Historic District (Boundary Increase), census only, never forced into a building footprint
