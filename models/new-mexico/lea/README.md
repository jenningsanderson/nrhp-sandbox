# Lea County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-lea-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 0
- Index counts: `{"entries": 5, "finished": 0, "held": 5, "queued": 0, "unmatched": 0, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06000634](06000634/README.md) | Sewalt, Mathew Elmore, House | Lovington | `2c8c51b5-979e-4ec9-aeb3-8800dca609bd` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/1.5/3.5/2.5 = 2.5'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.5/3.5/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.1'}] |
| [06001251](06001251/README.md) | Lea Theater | Lovington | `4e9b0ade-e581-41fd-a5e9-aabf596fd8c1` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.5/2.0 = 2.6'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/3.5/3.5/2.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2 = 3.0'}] |
| [08000574](08000574/README.md) | Lovington Fire Department Building | Lovington | `404152f9-0c10-4c75-aa4c-f270aa014303` | held | HELD | [{'label': 'Final', 'scores': '3.0/3.0/2.5/3.0/2.0 = 2.7'}, {'label': 'Re-Judge', 'scores': '3.5/3.0/3.5/3.0/2.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3/2 = 3.0'}] |
| [87000880](87000880/README.md) | Lea County Courthouse | Lovington | `2d321740-5f44-470b-b195-6b9fd3786858` | held | HELD | [{'label': 'Final', 'scores': '2.0/2.0/1.5/3.5/3.0 = 2.4'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/2.5/3.5/3.0 = 2.8'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/3/3.5/3 = 2.9'}] |
| [95001429](95001429/README.md) | Pyburn House | Lovington | `27fc1667-fde7-42da-93e1-0617306bde98` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.0/2.5/2.5 = 2.4'}, {'label': 'Re-Judge', 'scores': '3.0/3.0/2.5/2.5/2.5 = 2.7'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2.5 = 2.9'}] |
