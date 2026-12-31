# Grant County, New Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-grant-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 42 · sculpt scripts: 19 · census refs without sculpt: 23
- Index counts: `{"entries": 42, "finished": 7, "held": 12, "queued": 0, "unmatched": 23, "publishableRefs": 7}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [03000886](03000886/README.md) | Silver City Woman's Club | Silver City | `5f0912a7-2bc1-4278-9a97-7c2b85b589ac` | finished | PASS | 3.5 |
| [75001163](75001163/README.md) | Ailman, H. B., House | Silver City | `4a67c7ff-ed80-45f6-bb9c-983c0ee0540e` | held | HELD | 3.3 |
| [78001816](78001816/README.md) | L. C. Ranch Headquarters | Gila | `428d5312-aafb-4528-9023-7ba4ea4e71d5` | held | HELD | 3.1 |
| [84002950](84002950/README.md) | Silver City Water Works Building | Silver City | `60122cb4-c716-4fb0-9dc5-90c550120a28` | finished | PASS | 3.5 |
| [88000435](88000435/README.md) | Bullard Hotel | Silver City | `8d74ce41-169d-48ec-85de-cc1cdab23f59` | held | HELD | 3.4 |
| [88000483](88000483/README.md) | Redding, William, House | Mimbres | `bcfe41c1-d655-4683-929a-e32e1c679d65` | held | HELD | 3.4 |
| [88000491](88000491/README.md) | Mimbres School | Mimbres | `eefe63a6-1897-47c0-87c4-4ac7ba672964` | held | HELD | 3.3 |
| [88000496](88000496/README.md) | Huechling, Otto, House | Mimbres | `d738b6ba-8ac6-4e49-8302-2d0451daa185` | finished | PASS | 3.5 |
| [88000500](88000500/README.md) | Andazola, Trinidad, House | Dwyer | `124a0ee9-7778-4dba-8013-d4072df8ac19` | held | HELD | 3.4 |
| [88000507](88000507/README.md) | Perrault, George O., House | Sherman | `e408019b-2ad4-41e4-a66a-82122a87df98` | held | HELD | 3.3 |
| [88000514](88000514/README.md) | Eby, Tom, Storage Building | Dwyer | `315c1bee-2ee6-460f-94ed-f19af5adb5ec` | held | HELD | 3.4 |
| [88000516](88000516/README.md) | Trujillo, Maria J. and Juan, House | Dwyer | `4a76d95f-9e1c-4e74-a7d3-8092ed6f2f54` | held | HELD | 3.4 |
| [88000518](88000518/README.md) | Soliz--Baca House | Dwyer | `8a5966b8-283d-4f6d-af7c-ea5a0d6eef68` | finished | PASS | 3.5 |
| [88001552](88001552/README.md) | Bowden Hall | Silver City | `13e2c6eb-62bb-484f-9dff-082f4283b25b` | finished | PASS | 3.5 |
| [88001553](88001553/README.md) | Fleming Hall | Silver City | `eecaa2e2-1257-47cb-950e-1de70a572497` | finished | PASS | 3.6 |
| [88001554](88001554/README.md) | Graham Gymnasium | Silver City | `19d42c5c-9b77-4914-b659-63353a82b70c` | held | HELD | 3.4 |
| [88001555](88001555/README.md) | Heating Plant | Silver City | `2b66fde7-94a5-4e7a-a327-36b5b722344a` | held | HELD | 3.2 |
| [88001556](88001556/README.md) | Light Hall | Silver City | `caa8c2a1-dd22-4a1b-8dee-02c023bc447c` | held | HELD | 3.4 |
| [88001557](88001557/README.md) | Ritch Hall | Silver City | `987e0ca5-b34c-4294-a1bc-0f0a792fd2e4` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 02000726 Fort Bayard Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000767 Silver City Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001817 Silver City Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001620 Silver City Historic District North Addition — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 83001621 St. Mary's Academy Historic District — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 84002943 Chihuahua Hill Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84002945 Pinos Altos Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87002472 Reeds Peak Lookout Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 88000480 San Lorenzo Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000481 San Juan Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000482 Sibole, George, Store — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000490 Hooks--Moore Store — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000493 Valencia, Ysabel, House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000498 Wood, Dr. Granville, House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000499 Grijalva, Luciana B., House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000501 Baca, Ramon, House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000502 Acklin Store — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000503 Menard--Galaz House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000504 Portillo, Mauricio, House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000505 Torres, Antonio, House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000506 Valencia, Jesus, House — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000508 San Juan Teacherage — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
- 88000509 NAN Ranch — status unmatched, held: queued rematch: no defensible footprint (see sculptor report; candidates absent/>54m score0 or district complex)
