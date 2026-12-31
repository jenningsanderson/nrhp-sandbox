---
nrhp_ref: 89001998
name: US Post Office--Price Main
state: utah
county: carbon
city: Price
address: 95 S. Carbon Ave.
gers_id: 9f21df6f-74e2-4084-a0b1-91fdd688637c
overture_version: 3
status: held
lon: -110.81083761666667
lat: 39.59837423333334
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001998
anchor:
  lon: -110.81083761666667
  lat: 39.59837423333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002621ec6fe4b35bc081994a9a9acc4340c5c48b2ae8b35bc01c5e10919acc4340bfa89322e8b35bc085e574fe92cc434087bfcbb1e1b35bc0911d650e93cc434098fcaab7e1b35bc04de8e4fb98cc4340fca13e6ee4b35bc0a6eb2ef598cc43402621ec6fe4b35bc081994a9a9acc4340
  bbox:
  - -110.8110453
  - 39.5982359
  - -110.8106503
  - 39.5984681
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 89001998 — US Post Office--Price Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story Price Main Post Office on raised basement, brick/steel, flat symmetrical west facade 5 bays: 3 round-arched central bays (entry + Palladian windows), single-bay wings, limestone pilasters/basement/water table/belt/cornice, slate hipped roof over front, flat tar rear. Photos pp.1-4 viewed.

## Match decision

Top candidate point-in score 90, 782.7 m2 33.9x25.7 m. Confident (duplicate claim as Price Tavern 2nd candidate rejected there).
Anchor = footprint ring vertex-mean (-110.81083761666667, 39.59837423333334), never the NRHP
point [-110.81087075099998, 39.59833735300003]. Footprint 782.7 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.0 m. Eave/parapet 6.4, slate hip top 9.0 m from photos; Overture height 4.25 m ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: slate hip confined to front block with flat rear parapet, 3 central round arches enlarged (entry+Palladian), single-bay wings, limestone pilasters/water table/belt/cornice enlarged, brick tone. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 89001998 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Slate hipped front roof reads as a whole-building flat slab and Palladian round-arch bays/limestone trim are token-sized.
footprintProblem: none

Fix instructions: Hip only front block with flat rear, enlarge 3 central round arches (entry+Palladian windows), single-bay wings, limestone pilasters/water table/belt/cornice, brick tone.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 2/2/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: Slate hip still reads as a whole-building flat slab; 3 central round arches/Palladian windows and limestone trim are token-sized, brick beige.
footprintProblem: none
Regression check: Slightly improved vs stage-3 (roof split front/rear, darker glass); no opening regression.
