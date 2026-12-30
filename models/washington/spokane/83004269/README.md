---
nrhp_ref: '83004269'
nrhp_refs_all:
- '83004269'
name: US Post Office, Courthouse, and Custom House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 904 Riverside Ave.
gers_id: 80434086-9ad8-4309-9f8c-b959abb19104
status: held
publishable: false
held_reason: Footprint 86 m2 far smaller than courthouse/post office mass; footprint
  mismatch flagged; Unseen elevations inferred plain; ornament simplified
lon: -117.4060342
lat: 47.6745762
eave_height_m: 13.6
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004269
quality:
  verdict: held
  score: 3.65
  mean: 3.65
  footprint_fit: 2.4
  scores:
    massing: 4.1
    openings: 4.0
    features: 4.04
    materials: 3.7
    footprint: 2.4
    mean: 3.65
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 83004269 — US Post Office, Courthouse, and Custom House

W. 904 Riverside Ave., Spokane, Spokane County, Washington.

Status **held** — held: Footprint 86 m2 far smaller than courthouse/post office mass; footprint mismatch flagged; Unseen elevations inferred plain; ornament simplified. GERS `80434086-9ad8-4309-9f8c-b959abb19104` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4060342, 47.6745762. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: A central projection of the building's south (front) facade is broken into advancing and receding planes providing visual diversity of light and shadow. Embellished consoles beneath the second story belt course and beneath the lintels of the second story aedicular window enframement, balustrades above the belt course and on the parapet, and the denticulated cornice add delicacy and "human scale" to the otherwise massive building. The building's horizontal divisions are emphasized by the treatment of the stone facing: The raised basement is of smooth grey granite, the ground story is of smooth limestone with banded rustication, and the second and third stories are of smooth Bedford limestone. Arched fenestration in the ground story relieves the otherwise strict rectangularity of the building elevations. Striking interior features include the public and postal lobby on the first floor, wit
- Specified form: 4 stories, flat roof, brick walls, eave 13.6 m, peak 14.1 m, features ['dome', 'arch', 'columns'].
- Footprint local 11.7x7.3 m, area 85 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.46, footprint 2.4.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.58.
6. Secondary elevations + frieze; re-judge mean 3.65, ships held with quality noted.
Verdict: HELD (mean 3.65, footprint fit 2.4); ships with quality noted.

## Gaps
- Footprint 86 m2 far smaller than courthouse/post office mass; footprint mismatch flagged
- Unseen elevations inferred plain; ornament simplified
