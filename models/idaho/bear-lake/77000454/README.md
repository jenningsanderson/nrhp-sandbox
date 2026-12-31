---
nrhp_ref: '77000454'
name: Bear Lake County Courthouse
state: idaho
county: bear-lake
city: Paris
address: U.S. 89
gers_id: 1c96c813-9658-48cf-96ea-31951e3383a8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4006305
lat: 42.2272445
eave_height_m: 8.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000454
sculpt: sculpt.py
anchor:
  lon: -111.4006305
  lat: 42.2272445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000884b8e3ba5d95bc01cd13deb1a1d45402843554ca5d95bc0d95c35cf111d45405358a9a0a2d95bc009e1d1c6111d4540b360e28fa2d95bc04c55dae21a1d4540884b8e3ba5d95bc01cd13deb1a1d4540
  bbox:
  - -111.400714
  - 42.227105
  - -111.400547
  - 42.227384
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000454 — Bear Lake County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Modest brick Italian Renaissance Revival courthouse 1884-85, two-story pedimented portico two Doric columns simple pediment, second-story balcony enclosed, round-arched openings fanlights over doors, band molding between stories, brick pilasters simple cornice, cupola round-arched windows bracketed pediments crowning hipped roof. Photo side view from southeast: long brick facade arched windows, portico, cupola.

## Match decision

Chosen 413m2/13.5x30.8m at 7.3m is courthouse-sized and nearest, but outline is unnamed, so unsure-match. Chosen 1c96c813-9658-48cf-96ea-31951e3383a8 v1 score 32.7, dist 7.3 m,
area 412.9 m2. Anchor = footprint ring vertex-mean (-111.4006305, 42.2272445),
never the NRHP point (-111.40046113999995, 42.22716400300004).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.4 m / total 12.6 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.58, 0.36, 0.28, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 77000454

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: The cupola is a low cream box with a shallow hip instead of the pedimented, round-arched cupola crowning the hipped roof.
footprintProblem: unsure-match

Nomination/photo: brick Italian Renaissance courthouse, two-story pedimented portico on two Doric columns, round-arched openings, band molding, pilasters, cupola with bracketed pediments. Model: long brick block, band, portico and cupola present and openings regular, but arches/pilasters lost, portico pediment undersized, end walls blank; unnamed nearest outline leaves the match unsure.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): cupola rebuilt tall with round-arched lights, pediment triangles on four faces, bracketed cornice and steep cap; portico enlarged to documented scale with entablature/balcony; arched openings and pilasters throughout, end walls fenestrated. Identity cap remains identity-based. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/4/4/4/3 = 3.80
Verdict: HELD
Largest discrepancy: Unnamed nearest outline 7.3 m away leaves the courthouse match unproven.
footprintProblem: unsure-match

Re-judge: tall pedimented cupola with arched lights, enlarged portico, arched openings, pilasters and fenestrated ends are visible with no regression; score passes but unsure-match cap holds it.
