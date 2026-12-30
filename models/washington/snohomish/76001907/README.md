---
nrhp_ref: '76001907'
nrhp_refs_all:
- '76001907'
name: Monte Cristo Hotel
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 1507 Wall St.
gers_id: 0b24e83b-454b-47fd-9003-9dcc029fcd02
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.2096164
lat: 47.9780889
eave_height_m: 19.5
total_height_m: 20.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001907.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001907.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001907
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: H-plan courtyards in footprint polygon, roofed flat at one eave (6th story centre not raised);
    Cast-stone scroll ornament simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30;
    largest fix: mezzanine/entablature band under-read; added belt course, window grid unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/76001907/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 76001907 — Monte Cristo Hotel

1507 Wall St., Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `0b24e83b-454b-47fd-9003-9dcc029fcd02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2096164, 47.9780889); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: H-plan hotel: two five-story wings joined by six-story transverse block, 120 ft Wall facade x 100 ft Hoyt, concrete construction, red brick with concrete plaster/cast stone trim, elaborate mezzanine windows, ground entablature, flat concrete slab roof.

Photo status: Photos p.1 viewed: 5-6 story red-brick H hotel, regular windows, stone trim bands, flat roof.

Footprint: Overture 2026-12-16.0, 29.9 x 35.6 m UV plan, fill 0.79, area 837 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: mezzanine/entablature band under-read; added belt course, window grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- H-plan courtyards in footprint polygon, roofed flat at one eave (6th story centre not raised)
- Cast-stone scroll ornament simplified
