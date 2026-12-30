---
nrhp_ref: '73001889'
nrhp_refs_all:
- '73001889'
name: Red Men Hall
state: washington
county: Snohomish
county_slug: snohomish
city: Index
address: Index Ave. at 6th St.
gers_id: f8053292-4b03-4679-a206-b96c9b71d2f7
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match with close runner-up; ships held, quality noted.'
lon: -121.5528718
lat: 47.8204082
eave_height_m: 6.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001889.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001889.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001889
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence match with close runner-up; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence close-runner-up match; Curved parapet simplified to straight false front; Diagonal
    awning supports simplified to porch columns
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: false-front sign band missing; added band below curved parapet (lettering not fabricated).'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/73001889/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 73001889 — Red Men Hall

Index Ave. at 6th St., Index, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `f8053292-4b03-4679-a206-b96c9b71d2f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.5528718, 47.8204082); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Wood frame hall, block-and-post foundation, shingled gabled roof, high ~12 ft ceilings, main room 2/3 floor area; photo shows two-story false-front with curved parapet, paired upper windows, ground porch/awning on diagonal supports.

Photo status: Photos p.1 viewed: dark wood false-front hall facing south on Index Ave, curved parapet, porch.

Footprint: Overture 2026-12-16.0, 16.0 x 6.8 m UV plan, fill 1.00, area 109 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: false-front sign band missing; added band below curved parapet (lettering not fabricated).

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match with close runner-up; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence close-runner-up match
- Curved parapet simplified to straight false front
- Diagonal awning supports simplified to porch columns
