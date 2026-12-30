---
nrhp_ref: 00000969
nrhp_refs_all:
- 00000969
name: Roosevelt Apartments
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 524 W. Seventh Ave.
gers_id: 978f686d-203b-4b6f-bea7-817c67b2314e
status: finished
publishable: true
held_reason: null
lon: -117.4204758
lat: 47.6496141
eave_height_m: 13.6
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000969.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000969.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000969
quality:
  verdict: finished
  score: 3.94
  mean: 3.94
  footprint_fit: 4.46
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.46
    mean: 3.94
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 00000969 — Roosevelt Apartments

524 W. Seventh Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `978f686d-203b-4b6f-bea7-817c67b2314e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4204758, 47.6496141. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Summary Statement Built in 1929, the Roosevelt Apartments is located on West Seventh Avenue at the base of a steep bluff in the immediate vicinity in what was once called "The Hill", one of early Spokane's most socially prominent neighborhoods. The six- story apartment block is clad in multi-colored pressed brick and is distinguished by a center parapet embellished with sculpted glazed terra cotta featuring a massive cartouche with initials indicating the building's original and present name, "R/A" for Roosevelt Apartments. Along with the building's decorative central parapet, the front entrance of the apartment block is also a facade focal point distinguished with an elaborate, glazed terra cotta front entry surround and balconette. Platted less than one mile from the city's central business district, the neighborhood is distinguished by tree-lined streets and a mix of residential archi
- Specified form: 4 stories, flat roof, clapboard walls, eave 13.6 m, peak 14.1 m, features ['columns'].
- Footprint local 44.4x42.5 m, area 1636 m2, bbox fill 0.87.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation, cornice. Judge (same-agent) scores mean 3.82, footprint 4.46.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.94.

Verdict: PASS (mean 3.94, footprint fit 4.46); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
