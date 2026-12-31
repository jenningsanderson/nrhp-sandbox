# Nowata County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-nowata-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 6 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 6, "finished": 1, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [09000217](09000217/README.md) | United States Post Office Nowata | Nowata | `6f9023be-4c5e-4f5d-a040-5b7fb8e2d829` | finished | PASS | 3.8 |
| [84003375](84003375/README.md) | Nowata County Courthouse | Nowata | `57f0c8d5-2918-4046-9a33-fe12e8ced652` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}] |
| [96000977](96000977/README.md) | Diamond Point Dependent District No. 44 School | Nowata | `24b94084-dc68-4641-bbe6-00023c2eadd5` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/3/4 = 3.00'}] |

## Census refs without a sculpt script yet

- 01000951 Cemetery Patent 110 — status unmatched, held: site: tier S, never forced into a building footprint
- 09000077 Opossum Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 10000617 Moore Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
