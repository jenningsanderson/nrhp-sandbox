---
nrhp_ref: '14001163'
nrhp_refs_all:
- '14001163'
name: Palmer, Eben and Cynthia, Farmstead
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 6616 E. Orchard Rd.
gers_id: 41a60bf4-89a4-4f13-ab69-386dfd5a542b
status: finished
publishable: true
held_reason: null
lon: -117.3158406
lat: 47.7379247
eave_height_m: 6.0
total_height_m: 9.33
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001163
quality:
  verdict: finished
  score: 3.75
  mean: 3.75
  footprint_fit: 5.0
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 5.0
    mean: 3.75
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 14001163 — Palmer, Eben and Cynthia, Farmstead

6616 E. Orchard Rd., Spokane, Spokane County, Washington.

Status **finished**. GERS `41a60bf4-89a4-4f13-ab69-386dfd5a542b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3158406, 47.7379247. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. Built in 1891 and expanded in 1895, the Palmer farmhouse is a 1.5-story Upright-and-Wing type home embellished in a vernacular expression of the Greek Revival and Folk Victorian styles. The home is distinguished by a large covered front porch which warps around the main façade of the home, horizontal wood drop siding, tall narrow 2/2 double-hung windows, deep cornice returns, and inset wall dormers. Also on site is a hand-dug fieldstone root cellar, a wood frame barn, and a historic fruit orchard (located northeast of the farmhouse).
- Specified form: 2 stories, gable_x roof, clapboard walls, eave 6.0 m, peak 9.33 m, features ['porch', 'dormers', 'chimney', 'bay_window'].
- Footprint local 11.4x7.9 m, area 90 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.63, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.75.

Verdict: PASS (mean 3.75, footprint fit 5.0); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
