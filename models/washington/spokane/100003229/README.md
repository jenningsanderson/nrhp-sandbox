---
nrhp_ref: '100003229'
nrhp_refs_all:
- '100003229'
name: Mount Spokane Vista House
state: washington
county: Spokane
county_slug: spokane
city: Mead
address: N 26107 Mt. Spokane Park Dr.
gers_id: 63d3c6c1-1eed-4338-a283-bf0d11fc8aff
status: finished
publishable: true
held_reason: null
lon: -117.1122206
lat: 47.9237136
eave_height_m: 6.0
total_height_m: 9.21
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003229
quality:
  verdict: finished
  score: 3.7
  mean: 3.7
  footprint_fit: 5.0
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.41
    materials: 3.2
    footprint: 5.0
    mean: 3.7
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100003229 — Mount Spokane Vista House

N 26107 Mt. Spokane Park Dr., Mead, Spokane County, Washington.

Status **finished**. GERS `63d3c6c1-1eed-4338-a283-bf0d11fc8aff` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.1122206, 47.9237136. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) Summary Paragraph The Vista House is a stone building located at the summit of Mount Spokane. Sitting under a front gable roof, the building features a large public gathering room and smaller specialized spaces on the ground floor. It features a covered entry on the south façade and steel casement windows at the first floor level. The building is surrounded by a concrete terrace and sidewalk, framed on the east side by a low stone wall.
- Specified form: 2 stories, hip roof, stone walls, eave 6.0 m, peak 9.21 m, features ['dormers', 'chimney', 'special'].
- Footprint local 15.6x7.5 m, area 117 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: stone texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.58, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.7.

Verdict: PASS (mean 3.7, footprint fit 5.0); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
