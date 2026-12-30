---
nrhp_ref: '83004264'
nrhp_refs_all:
- '83004264'
name: Lowe, David, House
state: washington
county: Spokane
county_slug: spokane
city: Cheney
address: 306 F St.
gers_id: 696e7ab8-b1b6-433a-95b2-35e3bab291ea
status: finished
publishable: true
held_reason: null
lon: -117.5780872
lat: 47.4878024
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004264
quality:
  verdict: finished
  score: 3.96
  mean: 3.96
  footprint_fit: 4.22
  scores:
    massing: 3.8
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 4.22
    mean: 3.96
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 83004264 — Lowe, David, House

306 F St., Cheney, Spokane County, Washington.

Status **finished**. GERS `696e7ab8-b1b6-433a-95b2-35e3bab291ea` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.5780872, 47.4878024. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) physical appearance The David Lowe House is a large wood-frame Queen Anne Style dwelling located on the corner of Third and "F" Streets in the original Cheney township. The Lowe House is in a good state of repair and most of the structure's fanciful decorative features are intact. The two story Lowe House has a balloon frame, clapboard siding, and a stone foundation. The central hipped roof is interrupted in typical Queen Anne mode by cross gable pavilions projecting on both axes and a one and one-half story early addition at the rear of the house. The importance of porches in the design of the house is another signature element of the Queen Anne Style; however, the prominent spindle-work on these porches is derived from the earlier Eastlake Style.
- Specified form: 2 stories, gambrel roof, clapboard walls, eave 6.0 m, peak 9.6 m, features ['porch', 'tower', 'chimney', 'balcony', 'arch', 'columns'].
- Footprint local 20.6x12.9 m, area 214 m2, bbox fill 0.81.

## Stages / judge summary
1. Footprint lock + massing (gambrel roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: clapboard texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.84, footprint 4.22.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.96.

Verdict: PASS (mean 3.96, footprint fit 4.22); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
