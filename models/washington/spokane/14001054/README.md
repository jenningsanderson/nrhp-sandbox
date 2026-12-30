---
nrhp_ref: '14001054'
nrhp_refs_all:
- '14001054'
name: Seligman, William O. and Stella M., House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 2203 S. Manito Blvd.
gers_id: 4e8de6cf-2eab-40ed-9fec-e1d9b9fa3e98
status: finished
publishable: true
held_reason: null
lon: -117.4071951
lat: 47.6343536
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001054
quality:
  verdict: finished
  score: 3.73
  mean: 3.73
  footprint_fit: 4.9
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 4.9
    mean: 3.73
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 14001054 — Seligman, William O. and Stella M., House

2203 S. Manito Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `4e8de6cf-2eab-40ed-9fec-e1d9b9fa3e98` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4071951, 47.6343536. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) NARRATIVE DESCRIPTION Summary Paragraph Built in 1907, the William Otto & Stella May Seligman House is a unique, custom-designed interpretation of the bungalow house type with Craftsman-style embellishment. Defining stylistic features of the Seligman House include a low-slung bungalow house form, low-pitched hip roof, widely overhanging eaves, exposed eave rafters, full-width covered front porch, massive curved porch brackets, and a combination of wood shingle siding, horizontal wood clapboard siding, and false half-timbering with stucco infill. With little modification, the home retains a high degree of integrity in original location, setting, design, mate
- Specified form: 2.5 stories, hip roof, stucco walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'balcony'].
- Footprint local 20.4x11.8 m, area 234 m2, bbox fill 0.98.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.61, footprint 4.9.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.73.

Verdict: PASS (mean 3.73, footprint fit 4.9); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
