# Carroll County, Mississippi — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `mississippi-carroll-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 6 · census refs without sculpt: 3
- Index counts: `{"entries": 9, "finished": 2, "held": 4, "queued": 0, "unmatched": 3, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000883](09000883/README.md) | Vaiden High School | Vaiden | `a63fdc38-8e5d-4238-b0b9-93c9b94e978c` | held | HELD | 3.1 |
| [100003951](100003951/README.md) | Carrollton Community House | Carrollton | `212dc0f6-117d-46aa-afc8-42a952fd79fe` | held | HELD | 3.4 |
| [11000868](11000868/README.md) | Midway Methodist Church and Cemetery | Vaiden | `81711bba-2efa-4919-a960-8a0c6c1dcde8` | finished | PASS | 3.6 |
| [72000687](72000687/README.md) | George, James Z., Law Office | Carrollton | `9784c695-ca27-4203-bed9-1043bf643d56` | held | HELD | 3.4 |
| [72000688](72000688/README.md) | Merrill's Store | Carrollton | `35d230dd-b135-48f1-9202-c7bcd2deb562` | finished | PASS | 3.6 |
| [78001592](78001592/README.md) | Cotesworth | North Carrollton | `984f6b78-ce54-40cf-b080-baaefb102aa2` | held | HELD | 3.4 |

## Census refs without a sculpt script yet

- 04000218 Abiaca Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 100007424 Carrollton Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 78001590 Carrollton Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
