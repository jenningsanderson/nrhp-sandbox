---
nrhp_ref: '90000674'
nrhp_refs_all:
- '90000674'
name: Everett City Hall
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 3002 Wetmore Ave.
gers_id: 6c175251-19c5-4470-9d0f-846461b2b814
status: finished
publishable: true
held_reason: null
lon: -122.2076591
lat: 47.9775703
eave_height_m: 14.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000674
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Setback/wings massing simplified to rectangular footprint + parapet; Terra-cotta ornament
    as bands/pilasters only; Signage lettering not fabricated
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: central pavilion pilaster rhythm was missing; added bay pilasters across front, window grid unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/90000674/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90000674 — Everett City Hall

3002 Wetmore Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `6c175251-19c5-4470-9d0f-846461b2b814`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2076591, 47.9775703); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Four-story Art Deco city hall, full basement, flat roof, 115 ft Wetmore east facade x 100 ft Wall north, buff brick/terra cotta, two-story six-bay central pavilion with seven massive pilasters, recessed casements/spandrels, bronze entry/signage, setbacks and two-story wings.

Photo status: Photos p.1 viewed: stepped buff block, central pavilion/pilasters, flat roof, regular casements.

Footprint: Overture 2026-12-16.0, 35.3 x 30.2 m UV plan, fill 1.00, area 1064 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central pavilion pilaster rhythm was missing; added bay pilasters across front, window grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Setback/wings massing simplified to rectangular footprint + parapet
- Terra-cotta ornament as bands/pilasters only
- Signage lettering not fabricated
