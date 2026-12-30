---
nrhp_ref: '14001109'
nrhp_refs_all:
- '14001109'
name: Canfield, George and Nellie. House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1301 N. Sherwood St.
gers_id: d6bbead7-7189-4149-8a84-94d91f52f4c1
status: finished
publishable: true
held_reason: null
lon: -117.4568491
lat: 47.669184
eave_height_m: 5.1
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001109
quality:
  verdict: finished
  score: 3.69
  mean: 3.69
  footprint_fit: 4.79
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 4.79
    mean: 3.69
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 14001109 — Canfield, George and Nellie. House

1301 N. Sherwood St., Spokane, Spokane County, Washington.

Status **finished**. GERS `d6bbead7-7189-4149-8a84-94d91f52f4c1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4568491, 47.6691840. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) NARRATIVE DESCRIPTION Summary Statement Built in 1908, the George & Nellie Canfield House is a fine example of the Craftsman style. Built in the center of two and one-half oversized city lots, the Canfield House is sited on the broad curve formed by Webb Place and Sherwood Street, one of the neighborhood’s widest and most visible intersections. Stylistic features of the house include a horizontal emphasis with a low-pitched side gable roof, a full-width covered front porch, thick square porch piers and posts, enclosed porch wall, narrow-width horizontal clapboard siding, six-inch-wide tapered door and window surrounds, a wide horizontal stringcourse, and a 
- Specified form: 1.5 stories, gable_x roof, stucco walls, eave 5.1 m, peak 8.5 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 20.5x11.8 m, area 229 m2, bbox fill 0.95.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.57, footprint 4.79.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.69.

Verdict: PASS (mean 3.69, footprint fit 4.79); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
