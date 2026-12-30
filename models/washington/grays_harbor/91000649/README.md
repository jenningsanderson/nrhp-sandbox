---
nrhp_ref: '91000649'
nrhp_refs_all:
- '91000649'
name: US Post Office--Montesano Main
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Montesano
address: 211 Pioneer Ave. N.
gers_id: 29652374-dcf2-41af-b40b-1aa154e6cf9a
status: finished
publishable: true
held_reason: null
lon: -123.6023884
lat: 46.9793358
eave_height_m: 6.8
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000649.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000649.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000649
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Raised lettering not fabricated; Central salient simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: frieze sign band weak; added band (lettering not fabricated), five-bay rhythm redistributed unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/91000649/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000649 — US Post Office--Montesano Main

211 Pioneer Ave. N., Montesano, Grays Harbor County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `29652374-dcf2-41af-b40b-1aa154e6cf9a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.6023884, 46.9793358); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Moderne Starved Classicism brick post office symmetrical five flat-arch bays projecting central salient wings, concrete basement watertable cast concrete/brick soldier courses, concrete steps buttresses landing, belt course/frieze raised lettering parapet coping, plain brick facade cast sills.

Photo status: Photos p.1 viewed: dark brick block, central entry, flat parapet, chimney.

Footprint: Overture 2026-12-16.0, 20.6 x 16.0 m UV plan, fill 0.97, area 320 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: frieze sign band weak; added band (lettering not fabricated), five-bay rhythm redistributed unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Raised lettering not fabricated
- Central salient simplified
