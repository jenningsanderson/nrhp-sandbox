# Grand Isle County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-grand_isle-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 11, "finished": 4, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 4}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [01000223](01000223/README.md) | Methodist Episcopal Church of Isle La Motte | Isle La Motte | `76f24323-6424-4534-900e-a33285a144cf` | finished | PASS | 3.7 |
| [01000224](01000224/README.md) | Congregational Church--Grand Isle | Grand Isle | `f06c3331-5083-47e3-853a-0c5246e313af` | finished | PASS | 3.5 |
| [03001164](03001164/README.md) | Hill, Ira, House | Isle La Motte | `b81071a5-b921-42eb-8891-4e1b8407cf47` | held | HELD | 3.2 |
| [14000607](14000607/README.md) | U.S. Inspection Station--Alburg Springs, Vermont | Alburg | `88c7da7b-4bcf-4a58-8e3e-c32f1abc05f2` | finished | PASS | 3.5 |
| [75000141](75000141/README.md) | South Hero Inn | South Hero | `ee9b3ece-4338-416b-a47e-1ac14219bd93` | held | HELD | 3.4 |
| [95001523](95001523/README.md) | Grand Isle County Courthouse | North Hero | `5b4d0b10-7c45-4dad-9186-77b64ff7ffd2` | held | HELD | 3.3 |
| [97000025](97000025/README.md) | South Stone School House | Isle LaMotte | `0644bcb4-7374-4b38-981f-4b464affbd85` | finished | PASS | 4.1 |
| [99001630](99001630/README.md) | Rutland Railroad Pumping Station | Alburg | `32075db0-bc37-4940-81e3-2c4e3a6802f1` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 100010055 South Hero Village Historic District — status unmatched, held: Historic district (2024): candidates are individual contributing buildings inside the district polygon (polygon-overlap 1.00), never forced into a single footprint. District-contributing buildings are later work. Note South Hero Inn (75000141) separately listed inside/near district and sculpted under its own ref.
- 71000057 Hyde Log Cabin — status unmatched, held: No defensible footprint in supplied candidates: all score 0, nearest 113m. NPS point (-73.280376,44.725063) sits ~950m east of the cabin's documented U.S. 2 site (44.726167,-73.292219; east side of US 2 north of Hyde Rd, sharing lot with 1814 schoolhouse), so candidates around the NPS point are the wrong buildings. 20x25ft 1.5-story cedar-log cabin (1783, moved ~2mi, restored) needs rematch at corrected coordinates in latest Overture; not forced.
- 86000808 Gordon--Center House — status unmatched, held: No defensible footprint in supplied candidates: top score 8.8 at 31.2m is an east-west 22.8x10.4m rectangle, contradicting the eaves-front-west stone house + north clapboard wing (long north-south west facade on West Shore Rd/Route 314). NPS point (-73.337008,44.687642) sits ~800m east of documented 54 West Shore Rd location (44.688734,-73.347257), so candidates are the wrong buildings (barns/neighbours near wrong point). Needs rematch at corrected coordinates; not forced.
