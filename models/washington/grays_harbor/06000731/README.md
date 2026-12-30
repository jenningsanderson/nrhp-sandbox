---
nrhp_ref: '06000731'
nrhp_refs_all:
- '06000731'
name: Hoquiam Olympic Stadium
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 2811 Cherry St.
gers_id: 099d8cef-0da9-49bf-819f-1e67cd1207dc
status: held
publishable: false
held_reason: 'Footprint fit 2.0: stadium complex footprint fill 0.24; ships held, quality noted.'
lon: -123.8591467
lat: 46.9776905
eave_height_m: 9.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000731
quality:
  verdict: HELD
  score: 2.9
  mean: 2.9
  held_reason: 'Footprint fit 2.0: stadium complex footprint fill 0.24; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint fill 0.24 U-shaped stadium/field; Bleachers/trusses simplified shed mass; Concessions/restrooms
    separate
  gaps_count: 3
  judge_scores:
    massing: 2.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 2.9
  initial_scores:
    massing: 2.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint_fit: 2.0
    mean: 2.8
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.0, features 3.5, materials 3.5, footprint fit 2.0, mean 2.90;
    largest fix: stadium sign band missing; added band (lettering not fabricated), grandstand rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/06000731/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 06000731 — Hoquiam Olympic Stadium

2811 Cherry St., Hoquiam, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.90. GERS `099d8cef-0da9-49bf-819f-1e67cd1207dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8591467, 46.9776905); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Olympic Stadium old-growth fir heavy-timber frame cedar shingle siding asphalt roof, wings south 390 ft north 75 ft west 380 ft each 40 ft wide ~30 ft high, grandstand structure; footprint huge U/complex fill 0.24.

Photo status: Photos pp.1-2 viewed: stadium grandstand/field, timber roof structure.

Footprint: Overture 2026-12-16.0, 132.0 x 138.0 m UV plan, fill 0.24, area 4396 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: stadium sign band missing; added band (lettering not fabricated), grandstand rhythm unchanged.

Initial scores (stage 3): massing 2.5, openings 3.0, features 3.0, materials 3.5, footprint fit 2.0, mean 2.80.

Final scores (stage 5): massing 2.5, openings 3.0, features 3.5, materials 3.5, footprint fit 2.0, mean 2.90.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: stadium complex footprint fill 0.24; ships held, quality noted.

## Gaps / inferred / unseen

- Footprint fill 0.24 U-shaped stadium/field
- Bleachers/trusses simplified shed mass
- Concessions/restrooms separate
