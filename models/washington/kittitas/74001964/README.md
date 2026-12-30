---
nrhp_ref: '74001964'
nrhp_refs_all:
- '74001964'
name: Salmon la Sac Guard Station
state: washington
county: Kittitas
county_slug: kittitas
city: Cle Elum
address: N of Cle Elum in Wenatchee National Forest
gers_id: 02c6b1b7-85fd-4b08-96b9-de6b17ef346d
status: finished
publishable: true
held_reason: null
lon: -121.0955371
lat: 47.4019449
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001964
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.98
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 74001964 — Salmon la Sac Guard Station

N of Cle Elum in Wenatchee National Forest, Cle Elum, Kittitas County, Washington.

Status **finished**. GERS `02c6b1b7-85fd-4b08-96b9-de6b17ef346d` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -121.0955371, 47.4019449. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) PHYSICAL APPEARANCE Salmon la Sac Guard Station is a two and one-half story building constructed in the summer of 1912 partly of logs and partly of sawed lumber. It is a rectangular structure 22 feet by 32 feet with a high surrounding porch 80 inches wide all of which is covered by a simple gable roof. The roof is corrugated iron which was a replacement sometime prior to 1932 for the original roof made of cedar shakes and extending almost to the ground at the back of the building. The lower two stories are constructed of horizontal logs with wood and mortar chinking. The gable ends of the upper one-half story are frame construction finished with vertical planking.
- Specified form: 1 stories, gable_x roof, brick walls, eave 3.0 m, peak 7.2 m, features ['porch'].
- Footprint local 14.9x12.7 m, area 188 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.92, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
