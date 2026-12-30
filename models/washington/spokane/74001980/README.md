---
nrhp_ref: '74001980'
nrhp_refs_all:
- '74001980'
name: Spokane County Courthouse
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 1116 Broadway
gers_id: 19287e59-cfb3-4b11-91ae-08a7e3d9aa5b
status: finished
publishable: true
held_reason: null
lon: -117.4289193
lat: 47.6648224
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001980
quality:
  verdict: finished
  score: 3.99
  mean: 3.99
  footprint_fit: 4.46
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.46
    mean: 3.99
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 74001980 — Spokane County Courthouse

W. 1116 Broadway, Spokane, Spokane County, Washington.

Status **finished**. GERS `19287e59-cfb3-4b11-91ae-08a7e3d9aa5b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4289193, 47.6648224. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) PHYSICAL APPEARANCE Designed in the French Renaissance style, the Spokane County Courthouse is a symmetrical "H" shaped building with a central square tower. The "H" portion of the courthouse, exclusive of the tower, stands three stories high and has attics and high Mansard style roofs. The central tower, which rises above a semi-circular arched entryway, has arcading continuing up from the third-story windows. This arcading terminates in ogee decoration above which sit balustrades covering bal- conies and recessed windows. Located above each cornice are dormer windows framed on either side by spires that cap the turreted corners of the tower.
- Specified form: 3 stories, hip roof, brick walls, eave 10.2 m, peak 14.4 m, features ['tower', 'steeple', 'dormers', 'special'].
- Footprint local 62.8x45.5 m, area 2467 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.87, footprint 4.46.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.99.

Verdict: PASS (mean 3.99, footprint fit 4.46); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
