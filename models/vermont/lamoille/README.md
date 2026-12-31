# Lamoille County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-lamoille-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 33 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 28
- Index counts: `{"entries": 33, "finished": 1, "held": 4, "queued": 0, "unmatched": 28, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100007829](100007829/README.md) | Valley Hall | Hyde Park | `c5610587-9f72-4fab-9648-aebf42268efa` | held | HELD | 3.2 |
| [77000144](77000144/README.md) | Nye Block | Johnson | `0dcc9429-93f6-4b85-8d31-213ae5a1bcb2` | held | HELD | 3.1 |
| [81000077](81000077/README.md) | Cambridge Meetinghouse | Jeffersonville | `6f10d52d-87af-4d64-a131-1b36a842c8a4` | finished | PASS | 3.5 |
| [95001497](95001497/README.md) | Lamoille County Courthouse | Hyde Park | `56823779-bf9f-4b58-bcd8-f32ca32d38c1` | held | HELD | 3.4 |
| [96000255](96000255/README.md) | Peoples Academy--Copley Building, Grout Observatory and Community Bandshell | Morristown | `c79d2b6d-3068-4066-97d0-093d3da68be0` | held | HELD | 3.5 |

## Census refs without a sculpt script yet

- 02000027 Stowe CCC Side Camp — status unmatched, held: building below match threshold: nearest candidate 843b004d score29.4 dist10.6m (government, 192m2) is plausibly the 70x20.5ft CCC dormitory but score<34 and no road/name evidence in match data; not forced, rematch candidate for judge/next pass
- 02000279 Elmore State Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07000196 Morrisville Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001026 Waterville Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001300 Bridge 6 — status unmatched, held: structure: tier S, never forced into a building footprint
- 08000744 Moscow Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100009447 Lake Elmore Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100012484 Cambridge Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000222 Fisher Covered Railroad Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000223 Gates Farm Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000224 Gold Brook Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000225 Grist Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000226 Jaynes Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000227 Mill Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000228 Montgomery Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000229 Morgan Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000230 Poland Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000231 Power House Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000232 Red Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000233 Scribner Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000234 Village Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000235 Waterman Covered Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 78000236 Stowe Village Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80000336 Johnson Railroad Depot — status unmatched, held: building with no defensible footprint: nearest candidate 89.8m away, all scores 0; depot footprint absent from Overture 2026-12-16.0 at NRHP point (demolished/moved/unmapped unverified), not forced
- 83003210 Morrisville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 86002929 Jeffersonville Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 91001606 Jeffersonville Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 91001607 Lamoille River Route 15-A Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
