---
nrhp_ref: 85002780
name: Brick Store
state: new-hampshire
county: grafton
city: Bath
address: Main St.
gers_id: b7b8c09f-0a8b-4e4b-82a1-c2cf532f09b6
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-3): assumptive nearest 9.3m score 30.7
  Brick Store match, adjacent similar Main St traces 13.1m north / 22.0m south not
  eliminated, identity/portico placement unverified, footprint fit 2 (JUDGE stage-6
  re-judge)'
lon: -71.966038225
lat: 44.166807875
eave_height_m: 7.2
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002780
sculpt: sculpt.py
anchor:
  lon: -71.966038225
  lat: 44.166807875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ecc616ddd5fd51c05af7ea3e5b154640abc31be3d4fd51c0ced8e1f956154640c5701a47d1fd51c08b3f40ad581546403b14aa40d2fd51c0839e72f15c154640ecc616ddd5fd51c05af7ea3e5b154640
  bbox:
  - -71.9661782
  - 44.1667168
  - -71.9658983
  - 44.1668989
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-3): assumptive nearest 9.3m
    score 30.7 Brick Store match, adjacent similar Main St traces 13.1m north / 22.0m
    south not eliminated, identity/portico placement unverified, footprint fit 2 (JUDGE
    stage-6 re-judge)'
  sculptor_agent: f02b1aae-c546-4ccd-aca2-5963ea2f68d9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002780 — Brick Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: identity_held assumptive nearest <=25m; adjacent similar footprints not eliminated; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Two-story rectangular Federal brick store, Greek Revival detail; granite foundation, parapet end gables with single crowning chimneys 2ft above tarred metal roof, six-bay east road front: two double doors with elliptical fanlights each flanked by 2/2 sash, four 21/21 second-level windows, granite lintels/sills, brick chimney flush front between bays 3-4, Greek Revival portico four 22ft white 12-sided Doric columns + second-level porch, granite steps; north gable centered 2nd-level door + covered stair, south gable solid, rear 6-bay irregular. Photo 1 front (east) viewed: GENERAL STORE/BRICK STORE signs (lettering not modelled).

## Match decision

Chosen GERS `b7b8c09f-0a8b-4e4b-82a1-c2cf532f09b6` v4, score 30.7, dist 9.3 m,
area 282.8 m², sources Microsoft ML Buildings. Assumptive identity_held: nearest candidate b7b8c09f 9.3m score30.7, 282.8m2, 15.2m front x 18.7m deep fits 6-bay front/portico; adjacent similar traces 084c21a9 13.1m north and b4efb1a5 22.0m south not eliminated by name/address (Main St only), so identity held.
Anchor = footprint ring vertex-mean (-71.966038225, 44.166807875), never the NRHP point
(-71.96629181199995, 44.16683125000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -71.6°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): identity/footprint held (adjacent traces not eliminated -- not fixable in geometry; model stays at 15.2m-front nomination size on the chosen footprint, portico on road front as documented). Honest geometry improvement: Doric column bases/capitals, portico entablature/sign band (lettering not modelled), granite lintels at every front bay, fanlight discs over both doors, north-gable covered stair with posts/shed roof/treads to the 2nd-level door, and parapet coping. Six-bay rhythm unchanged.

6. Stage-6 fix (re-judge after stage 5): identity/portico placement remains assumptive/held (adjacent Main St traces not eliminated, not fixable in geometry; model stays at 15.2 m-front nomination size on the chosen footprint); honest geometry improvement -- documented GENERAL STORE lettering modelled as raised block letters on the portico entablature and BRICK STORE on the second-level fascia. Six-bay rhythm unchanged.

Heights eave 7.2 m / total 9.7 m. Eave 7.2m (22ft portico columns) / ridge 9.7m, parapets+chimneys above; photo proportion.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 85002780 Brick Store
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Assumptive nearest match with similar adjacent traces not eliminated; verify identity before trusting portico placement.
footprintProblem: unsure-match
Two-story Federal brick store, parapet end gables, crowning chimneys and two-level portico are recognisable.
Six-bay front with two fanlight doors, four upper windows and front chimney between bays 3-4 are correct.
Four tall Doric columns and second-level rail are present; GENERAL STORE signage is unmodelled lettering.
15.2m front fits, but Main-St-only evidence does not eliminate neighbours; identity held.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Assumptive nearest match; adjacent similar Main St traces still not eliminated, so identity/portico placement unverified.
footprintProblem: unsure-match
Stage-5 adds Doric bases/capitals, entablature/sign band, regular granite lintels, fanlights, north covered stair, and parapet coping without disturbing the six-bay rhythm.
Geometry improves over stage 3 with no regression, but mean stays 3.4 and identity-held footprint fit still fails.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Assumptive nearest match; adjacent similar Main St traces still not eliminated, so identity/portico placement unverified.
footprintProblem: unsure-match
Stage-6 raised GENERAL STORE / BRICK STORE block lettering is documented and six-bay rhythm is undisturbed, but letters are crude and barely legible at model scale, adding little beyond the sign band.
No regression; mean unchanged from prior 3.4 and identity-held footprint fit still fails.
