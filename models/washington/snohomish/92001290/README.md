---
nrhp_ref: '92001290'
nrhp_refs_all:
- '92001290'
name: Commerce Building
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 1801 Hewitt Ave.
gers_id: 8c5313d5-3f6e-4526-a239-779181018108
status: finished
publishable: true
held_reason: null
lon: -122.2055564
lat: 47.9795587
eave_height_m: 17.5
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001290
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Shallow U/light well not in rectangular footprint; Banking hall interior not modelled; Front
    taken as long Rockefeller side; Hewitt short front simplified
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: upper facade rhythm read flat; added bay-division pilasters within documented three-part composition.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/92001290/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 92001290 — Commerce Building

1801 Hewitt Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `8c5313d5-3f6e-4526-a239-779181018108`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2055564, 47.9795587); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Five-story pressed-brick Commercial Vernacular block, 48 ft Hewitt front x 120 ft Rockefeller side, shallow U/light well, three-part facade, dominant 1/1 pivot windows, scored pilasters, bracketed cornice with parapet, storefronts with recessed entries/transoms.

Photo status: Photos pp.1-2 viewed: tall narrow corner block, regular large windows, cornice/parapet, storefront base.

Footprint: Overture 2026-12-16.0, 35.9 x 14.9 m UV plan, fill 1.00, area 536 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: upper facade rhythm read flat; added bay-division pilasters within documented three-part composition.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Shallow U/light well not in rectangular footprint
- Banking hall interior not modelled
- Front taken as long Rockefeller side; Hewitt short front simplified
