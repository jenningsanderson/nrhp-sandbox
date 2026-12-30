---
nrhp_ref: '92001585'
nrhp_refs_all:
- '92001585'
name: Shoudy House
state: washington
county: Kittitas
county_slug: kittitas
city: Ellensburg
address: 309 W. Fifth Ave.
gers_id: 44b430d7-bb40-413d-8ddc-bfe26caa4781
status: finished
publishable: true
held_reason: null
lon: -120.551075
lat: 46.996757
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001585
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.77
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.77
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 92001585 — Shoudy House

309 W. Fifth Ave., Ellensburg, Kittitas County, Washington.

Status **finished**. GERS `44b430d7-bb40-413d-8ddc-bfe26caa4781` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.5510750, 46.9967570. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Located in downtown Ellensburg, the Shoudy House is a picturesque Victorian cottage built in 1889 and characterized by an irregular plan and profile; a variety of projecting bays and an engaged tower; and decorative millwork trim. The house rests on a lot measuring 120 feet by 130 feet in a modest residential neighborhood just west of Ellensburg's historic commercial district. The property features a flat lawn set several feet above street level and surrounded by a stone retaining wall, with spruce, pine, and larch trees. The Shoudy House is a one-and-one-half story building reflecting a vernacular Queen Anne design. The house is composed of a central hip roof cube from which project a variety of bays with cross gable roofs.
- Specified form: 2 stories, hip roof, stucco walls, eave 6.0 m, peak 10.2 m, features ['porch', 'dormers', 'bay_window'].
- Footprint local 17.6x12.4 m, area 206 m2, bbox fill 0.94.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.93, footprint 4.77.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.77); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
