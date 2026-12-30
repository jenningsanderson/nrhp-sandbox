---
nrhp_ref: '100002409'
nrhp_refs_all:
- '100002409'
name: Shogren Cottage
state: washington
county: Pacific
county_slug: pacific
city: Ocean Park
address: 22107 Pacific Way
gers_id: f54a417a-3a93-4270-bfc2-e297bf414660
status: finished
publishable: true
held_reason: null
lon: -124.0532982
lat: 46.4624743
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002409
quality:
  verdict: finished
  score: 3.56
  mean: 3.56
  footprint_fit: 4.3
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.41
    materials: 3.2
    footprint: 4.3
    mean: 3.56
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 100002409 — Shogren Cottage

22107 Pacific Way, Ocean Park, Pacific County, Washington.

Status **finished**. GERS `f54a417a-3a93-4270-bfc2-e297bf414660` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -124.0532982, 46.4624743. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) The Shogren Cottage is located at 22107 Pacific Way, Klipsan Beach, just north of Ocean Park, Washington. Completion of the north jetty at the mouth of the Columbia River in 1916 caused sand to build up on the peninsula's beaches, and the cottage now sits further away from the ocean waters than it did when it was built in 1909. Large foundation plantings obscure portions of the east façade. The Craftsman style home has a cross gable roof clad in 3-tab asphalt shingles (in a variegated green color palette, installed in 2016).
- Specified form: 2 stories, gable_x roof, shingle walls, eave 6.0 m, peak 9.4 m, features ['porch', 'dormers'].
- Footprint local 17.7x16.5 m, area 243 m2, bbox fill 0.83.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: shingle texture, foundation, dormers. Judge (same-agent) scores mean 3.44, footprint 4.3.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.56.

Verdict: PASS (mean 3.56, footprint fit 4.3); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
