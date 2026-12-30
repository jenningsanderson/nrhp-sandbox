---
nrhp_ref: '15000881'
nrhp_refs_all:
- '15000881'
name: Christiansen, George and Blanche, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1329 E. Overbluff Rd.
gers_id: 7b94738d-f714-4b2b-8555-28e75744a703
status: held
publishable: false
held_reason: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.58
  in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred
  plain; ornament simplified
lon: -117.390349
lat: 47.6358011
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000881
quality:
  verdict: held
  score: 3.46
  mean: 3.46
  footprint_fit: 3.32
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.69
    materials: 3.2
    footprint: 3.32
    mean: 3.46
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 15000881 — Christiansen, George and Blanche, House

1329 E. Overbluff Rd., Spokane, Spokane County, Washington.

Status **held** — held: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.58 in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred plain; ornament simplified. GERS `7b94738d-f714-4b2b-8555-28e75744a703` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3903490, 47.6358011. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. SUMMARY PARAGRAPH Built in 1926, the George & Blanche Christensen House is a fine example of the Tudor Revival tradition with Storybook- style influence. It is located on the South Hill in Spokane, Washington in an architecturally prominent historic residential neighborhood called the Rockwood Terrace Addition. Stylistic Tudor Revival and Storybook features represented by the home’s design include multiple steeply pitched gables, a massive front-facing brick chimney, smooth stucco wall cladding, an arched recessed front entrance, a wrought iron balconette, and tall multi-paned casement windows.
- Specified form: 2.5 stories, hip roof, stucco walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 20.5x12.9 m, area 153 m2, bbox fill 0.58.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.27, footprint 3.32.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.39.
6. Secondary elevations + frieze; re-judge mean 3.46, ships held with quality noted.
Verdict: HELD (mean 3.46, footprint fit 3.32); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.58 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
