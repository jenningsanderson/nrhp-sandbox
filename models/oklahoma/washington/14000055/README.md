---
nrhp_ref: '14000055'
name: Washington County Memorial Hospital
state: oklahoma
county: washington
city: Bartlesville
address: 412 SE. Frank Phillips Blvd.
gers_id: 62571a01-c2dc-49f9-adcb-60f5c19dee32
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97239857
lat: 36.75103263
eave_height_m: 14.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000055
sculpt: sculpt.py
anchor:
  lon: -95.97239857
  lat: 36.75103263
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000001e7fb3de39fe57c027d824e428604240fe59982a3dfe57c07aeaecbf29604240e6fd24e33dfe57c0067646a522604240f7e978cc40fe57c0e814e467236042402cb81ff040fe57c04e8468082260424091aba28941fe57c03670ac302260424026b094c041fe57c0e4bf40102060424045d5af743efe57c0fceda1331f6042405d5c99a63efe57c04a630f481d604240e87cc2233bfe57c01598045e1c604240c4d4f1f33afe57c0916bf9371e6042403007e68d38fe57c01b3b97981d604240d1d09a7a38fe57c0d35a87591e60424043d4337337fe57c026fdbd141e60424049ab104537fe57c002d9ebdd1f6042400d480c4c38fe57c01977de21206042403d878d0d38fe57c04204c1882260424035481c0d3bfe57c035e03d51236042408f1d54e23afe57c0118e59f6246042402a2ad1483afe57c029a215ce246042401e7fb3de39fe57c027d824e428604240
  bbox:
  - -95.9727632
  - 36.7508657
  - -95.9721234
  - 36.7512741
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000055 — Washington County Memorial Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

Classical Revival hospital: flat-roofed four-story T-shaped 1922 portion (five in 1948), Bedford limestone ground floor, three brick floors above, stone foundation, engaged stone pilasters, one-story ground entry, large brick elevator/mechanical penthouse. Section 7 read; Photos PDF 1-page placeholder - text-only.

## Match decision

Chosen GERS `62571a01-c2dc-49f9-adcb-60f5c19dee32` v4, score 90.0, dist 0.0 m,
area 1241.3 m², Overture height 6.7525787353515625, sources ['Microsoft ML Buildings'].
score 90 point-in area 1241.3 margin 87.9; 57.1x45.1m T-plan bbox, model main block+rear wing within footprint, complex. Anchor = footprint ring vertex-mean (-95.97239857, 36.75103263), never the NRHP point [-95.97239599999995, 36.75103000000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 57.1×45.1 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): belt course at limestone/brick junction, prouder engaged pilasters with capitals, floor bands, stepped penthouse with windows, entry pediment. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 14.5 m / total 17.0 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 14000055 Washington County Memorial Hospital
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3.5/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: text-only, T-plan simplified; limestone ground floor vs brick upper floors and engaged pilasters weakly differentiated, penthouse boxy.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Four/five-story flat-roof main block + rear wing, regular window ranks and entry present within footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: penthouse present; windows regular, no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: text-only T-plan simplification unchanged; limestone/brick junction/pilasters/penthouse now differentiated.
footprintProblem: complex
