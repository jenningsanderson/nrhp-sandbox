---
nrhp_ref: '13001030'
nrhp_refs_all:
- '13001030'
name: Anderson, Louise Chandler, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 3003 S. Manito Blvd.
gers_id: fc883cd5-f512-42a5-819f-f764086e5262
status: finished
publishable: true
held_reason: null
lon: -117.4070392
lat: 47.6270604
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001030
quality:
  verdict: finished
  score: 3.7
  mean: 3.7
  footprint_fit: 4.88
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 4.88
    mean: 3.7
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13001030 — Anderson, Louise Chandler, House

3003 S. Manito Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `fc883cd5-f512-42a5-819f-f764086e5262` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4070392, 47.6270604. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) NARRATIVE DESCRIPTION Summary Paragraph Built in 1922, the Louise Chandler Anderson House is located on Manito Boulevard, a well-preserved, divided, tree-lined street with a center landscaped parkway in Spokane, Washington . The single-family Anderson House is a fine example of the American Foursquare form , and is distinguished with a box-like rectangular footprint, two full stories, a low-pitched hip roof, symmetrical fenestration patterns, a full-width covered front porch, and a prominent Prairie-style front entrance door. Horizontal emphasis is achieved by the home's low- pitched hip roof and hip roof dormers, widely overhanging boxed eaves, wide cornic
- Specified form: 2 stories, hip roof, clapboard walls, eave 6.6 m, peak 9.8 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 17.1x10.5 m, area 174 m2, bbox fill 0.97.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.58, footprint 4.88.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.7.

Verdict: PASS (mean 3.7, footprint fit 4.88); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
