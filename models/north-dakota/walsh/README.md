# Walsh County, North-Dakota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-dakota-walsh-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 15 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 15, "finished": 3, "held": 9, "queued": 0, "unmatched": 3, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000588](01000588/README.md) | State Bank of Edinburg | Edinburg | `25829689-a474-49ad-9b06-009b97e981fd` | held | HELD | 3.4 |
| [04000058](04000058/README.md) | Nordre Trefoldegheds Menigheds | Nash | `4ae9d944-fbb9-424b-8f3f-d3fb2e628405` | held | HELD | 3.4 |
| [04000299](04000299/README.md) | Strand Theatre | Grafton | `2f08fc41-50a8-4cd5-b7df-66130452cfbb` | held | HELD | 2.9 |
| [06000249](06000249/README.md) | St. Catherine's Church of Lomice, North Dakota | Whitman | `e3de0a03-5a1b-4761-9cb4-b13f3d89f07b` | held | HELD | 3.0 |
| [08000233](08000233/README.md) | District No. 70--Hoff Rural School | Adams | `e8c4426c-0d20-4704-b29d-ca1d98cc7b51` | held | HELD | 3.2 |
| [100004715](100004715/README.md) | Forest River State Bank | Forest River | `b50823c4-3922-4c77-8a1f-41398d22b484` | held | HELD | 2.8 |
| [13000863](13000863/README.md) | Edinburg WPA Auditorium | Edinburg | `63f05c42-bbab-4ad5-a9d5-8506a2bc7065` | held | HELD | 3.0 |
| [85000339](85000339/README.md) | Elmwood | Grafton | `08399caf-cc48-4c1a-b95b-b9a647cbdd11` | finished | PASS | 3.5 |
| [85002992](85002992/README.md) | Walsh County Courthouse | Grafton | `45190c2c-27cb-4f98-b80a-cf72a236b1c3` | finished | PASS | 3.6 |
| [89001756](89001756/README.md) | US Post Office--Grafton | Grafton | `4ee21633-6450-47d5-ba8f-df2787ac2216` | held | HELD | 3.0 |
| [91002002](91002002/README.md) | Minto School | Minto | `661b74a3-fdaa-4de1-ba9f-3d40f40ab4fb` | held | HELD | 3.3 |
| [94000220](94000220/README.md) | Pisek School | Pisek | `68cb23bb-52b9-43be-b6bf-5cf61cced660` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 79001776 St. Stanislaus Church Historic District — status unmatched, held: district: St Stanislaus Church Historic District census only, never forced into a building footprint
- 94000556 St. Joseph's Chapel — status unmatched, held: unmatched: St Josephs Chapel is 8ft square; no defensible Overture footprint (nearest 248m2 farm building 55m away); no model
- 96001191 Grafton State School — status unmatched, held: district: Grafton State School district census only, never forced into a building footprint
