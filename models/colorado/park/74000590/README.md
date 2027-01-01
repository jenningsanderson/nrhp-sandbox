---
nrhp_ref: 74000590
name: South Park Lager Beer Brewery
state: colorado
county: park
city: Fairplay
address: 3rd and Front Sts.
gers_id: 197d9bcd-e1d0-4846-bf30-870e2b42da76
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.0038203
lat: 39.2253665375
eave_height_m: 6.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000590
sculpt: sculpt.py
anchor:
  lon: -106.0038203
  lat: 39.2253665375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000B62E35423F805AC00F27309DD69C4340A40BFB873E805AC0510251E6D59C4340DB83B5D63C805AC0DEF24707DA9C4340F3695F8A3C805AC0EF1582C1DA9C434039E2DA9A3E805AC065129AC9DC9C43402183CB1940805AC0BB641C23D99C43408C987E2E3F805AC0D9976C3CD89C434021F994AD3F805AC05072E206D79C4340B62E35423F805AC00F27309DD69C4340
  bbox:
  - -106.0039124
  - 39.2252777
  - -106.0036951
  - 39.2254879
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000590 — South Park Lager Beer Brewery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: mid-1870s stone/brick brewery mixed cut/rubble stone facade, medium gable roof extension, plain false front flat stone cap, seven facade windows, chimney, flagpole; now visitor center.

## Match decision

assumptive nearest score27 dist13m named Visitor Center 223m2; flagged.
Chosen GERS `197d9bcd-e1d0-4846-bf30-870e2b42da76` v2, score 26.9, dist 13.1 m,
area 223 m², margin 7.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.980277061462402, name 'Visitor Center', evidence ['dist 13.1m'].
Anchor = footprint ring vertex-mean (-106.0038203, 39.2253665375), never the NRHP point [-106.00394113299996, 39.225560709000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.5×12.8 m block (u at 57.4°, front +v), falsefront roof, 2 stories.
2. Openings/features: 4 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 8.6 m — Overture 4.98m mid; two-story false-front form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 74000590 South Park Lager Beer Brewery (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/3.5 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: plain false front reads at rear and seven facade windows sparse/regular; flagpole present but stone facade/extension hierarchy weak
footprintProblem: none — assumptive name match
