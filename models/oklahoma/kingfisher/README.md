# Kingfisher County, Oklahoma — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `oklahoma-kingfisher-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 10, "finished": 2, "held": 1, "queued": 0, "unmatched": 7, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [78002239](78002239/README.md) | Kingfisher Post Office | Kingfisher | `1afd845f-8495-4c04-956d-7aaad1a4a61b` | held | HELD | [{'label': 'Final', 'scores': '3/3/3.5/4/2 = 3.10'}] |
| [84003085](84003085/README.md) | Farmers and Merchants National Bank | Hennessey | `4c56aaac-5969-4e4c-9023-f21ada7c0a83` | finished | PASS | 3.6 |
| [94000279](94000279/README.md) | Kingfisher Armory | Kingfisher | `7fc0c683-3822-40b0-855e-844ba9fbb040` | finished | PASS | [{'label': 'Final', 'scores': '3.5/3/3.5/3/5 = 3.60'}] |

## Census refs without a sculpt script yet

- 00000621 Burrus Mills Elevator C — status unmatched, held: structure: tier S, never forced into a building footprint
- 00001041 Dow Grain Company Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 00001042 Farmers Co-op Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 00001043 Kiel--Dover Farmers Elevator — status unmatched, held: structure: tier S, never forced into a building footprint
- 06000487 Kingfisher Memorial Hall — status unmatched, held: no defensible footprint: nearest candidate 23.7m score 16.3
- 71000664 Seay Mansion — status unmatched, held: no defensible footprint: nearest candidate 8.1m score 31.9
- 76001566 Kingfisher College Site — status unmatched, held: site: tier S, never forced into a building footprint
