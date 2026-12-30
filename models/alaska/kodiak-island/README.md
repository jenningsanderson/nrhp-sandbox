# Kodiak Island County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-kodiak-island-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 11, "finished": 1, "held": 3, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [66000954](66000954/README.md) | Russian-American Company Magazin | Kodiak | `29eedc2b-0519-47a9-b8bb-3086d4ff4c05` | finished | PASS | 3.6 |
| [77001574](77001574/README.md) | Holy Resurrection Church | Kodiak | `ee58f1fb-a73f-4820-9e00-70a9f5eccde0` | held | HELD | 3.4 |
| [80004582](80004582/README.md) | Nativity of Our Lord Chapel | Ouzinkie | `c80356fa-27a6-4f1e-aa1a-9b97433dac8c` | held | HELD | 3.3 |
| [80004590](80004590/README.md) | Protection of the Theotokos Chapel | Akhiok | `4d5310ac-60e3-4f74-82f5-4b97fd618544` | held | HELD | 3.6 |

## Census refs without a sculpt script yet

- 04000716 Agricultural Experiment Station Barn — status unmatched, held: no defensible footprint: nearest candidate 21.5m is the 1932m2 Kodiak Island Borough building (wrong building, rejected); documented 32x40 ft barn has no candidate near the point
- 70000917 Fort Abercrombie State Historic Site — status unmatched, held: site: tier S, never forced into a building footprint
- 80004570 American Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 80004577 Nativity of Holy Theolokos Church — status unmatched, held: no candidate footprint within 300m of NRHP point (Afognak village church not in Overture)
- 80004580 Ascension of Our Lord Chapel — status unmatched, held: no defensible footprint: nearest candidate 140.7m away, unnamed; Karluk chapel not identifiable in Overture
- 80004581 Sts. Sergius and Herman of Valaam Chapel — status unmatched, held: no candidate footprint within 300m of NRHP point (Spruce Island chapel not in Overture)
- 85002731 Kodiak Naval Operating Base and Forts Greely and Abercrombie — status unmatched, held: site: tier S, never forced into a building footprint
