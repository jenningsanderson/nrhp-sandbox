# Dodge County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-dodge-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 11 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 11, "finished": 2, "held": 4, "queued": 0, "unmatched": 5, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100006007](100006007/README.md) | West Concord High School | West Concord | `cefa9ce6-c0bf-4238-9c22-f7654a7b5bde` | held | HELD | 2.8 |
| [82002939](82002939/README.md) | Nelson, Perry, House | West Concord | `6d02ba47-5cf3-4fba-88cb-02b64d4414b3` | held | HELD | 2.8 |
| [82002941](82002941/README.md) | Eureka Hotel | Kasson | `eb299fec-2b7a-468a-b300-0b24e7250bd9` | finished | PASS | 3.6 |
| [82002942](82002942/README.md) | Kasson Municipal Building | Kasson | `f4a0b1d6-ec4d-4ea5-a8d6-92abfb2d54b1` | held | HELD | 3.4 |
| [82002943](82002943/README.md) | Leuthold, Jacob, Jr., House | Kasson | `aa819f40-c281-4b32-9150-1e997b8746ee` | held | HELD | 3.4 |
| [82002944](82002944/README.md) | Carlson, Ole, House | Kasson | `8bd21f7d-b7fe-4f1a-87e5-ea08b303bef5` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 07001242 Kasson Public School — status unmatched, held: fragmented footprint: point-in fragment 112.8m2 vs documented ~1550m2 three blocks; needs fragment-merge decision
- 74001017 Mantorville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000977 Wasioja Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76001051 Kasson Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001062 Mantorville and Red Wing Stage Road--Mantorville Section — status unmatched, held: structure: tier S, never forced into a building footprint
