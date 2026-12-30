# Kitsap County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-kitsap-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 22 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 22, "finished": 6, "held": 0, "queued": 0, "unmatched": 16, "publishableRefs": 6}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [04000160](04000160/README.md) | Shelbanks | Bremerton | `e4a3bac7-d9ef-4d3e-a57b-b226779ac0fd` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.98 / 3.7 / 5.0 / 4.06 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.28 / 3.7 / 5.0 / 4.18 (footprint/massing/roof/facade/identity/mean)'}] |
| [09000367](09000367/README.md) | Coder-Coleman House | Bremerton | `e7c68393-0c80-493b-a392-a580537533b4` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 5.0 / 4.0 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 5.0 / 4.12 (footprint/massing/roof/facade/identity/mean)'}] |
| [10000254](10000254/README.md) | Masonic Hall- Port Orchard | Port Orchard | `e6c9c3d6-b9bc-4ec2-9a9b-1dc651cebcfc` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 5.0 / 3.95 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 5.0 / 4.07 (footprint/massing/roof/facade/identity/mean)'}] |
| [73001879](73001879/README.md) | Nelson, Charles F., House | Olalla | `8fb5040e-91ba-41c1-818f-61bbce0ff22b` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 3.1 / 3.65 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 3.1 / 3.77 (footprint/massing/roof/facade/identity/mean)'}] |
| [78002758](78002758/README.md) | Point No Point Light Station | Hansville | `c3886462-21be-4d9d-8e64-764863ae37a9` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.33 / 3.7 / 4.6 / 3.85 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.63 / 3.7 / 4.6 / 3.97 (footprint/massing/roof/facade/identity/mean)'}] |
| [91000638](91000638/README.md) | US Post Office--Bremerton Main | Bremerton | `f0f82958-789c-42c2-99c0-c3df10d039fd` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 5.0 / 3.98 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 5.0 / 4.1 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 05001351  — status unmatched, held: —
- 100004076  — status unmatched, held: —
- 66000746  — status unmatched, held: —
- 71000877  — status unmatched, held: —
- 78002759  — status unmatched, held: —
- 88003051  — status unmatched, held: —
- 88003052  — status unmatched, held: —
- 88003053  — status unmatched, held: —
- 88003054  — status unmatched, held: —
- 91002065  — status unmatched, held: —
- 92001883  — status unmatched, held: —
- 95000192  — status unmatched, held: —
- 95000193  — status unmatched, held: —
- 95000625  — status unmatched, held: —
- 95001036  — status unmatched, held: —
- 96000415  — status unmatched, held: —
