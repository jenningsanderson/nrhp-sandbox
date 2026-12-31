---
nrhp_ref: '93001324'
name: Black, Arthur F., House
state: arizona
county: mohave
city: Kingman
address: 707 Cerbat Ave.
gers_id: 101cea92-ae00-4013-a081-f500dcadc594
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05898912
lat: 35.19483698
eave_height_m: 6.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001324
sculpt: sculpt.py
anchor:
  lon: -114.05898912
  lat: 35.19483698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000012c0cde2c5835cc0d3421372ef9841409559ceefc5835cc02b82a4f4f198414011a38c5dc7835cc0378c82e0f19841408e098c50c7835cc0df4cf15def98414012c0cde2c5835cc0d3421372ef984140
  bbox:
  - -114.0590433
  - 35.1948049
  - -114.058953
  - 35.1948839
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001324 — Black, Arthur F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

Arthur F. Black House, Spanish Colonial Revival vernacular, 2-story wood frame stuccoed, stone foundation c.20in, plan c.34x51ft facing east, flat metal roof, 6/1 double-hung front windows, smaller 1/1 elsewhere, north side room projecting c.7ft with 3 windows, attached 2-story flat-roofed front porch with pseudo-arches on three open sides and wood balustrades, attached 1-car garage south c.11ft with roof sundeck, 3 steps (Text PDF Section 7 read; Photos PDF viewed).

## Match decision

Chosen GERS `101cea92-ae00-4013-a081-f500dcadc594` v4, score 90.0, dist 0.0 m,
area 67.2 m², sources ['Microsoft ML Buildings']. score90 point-in-footprint area67.2 rect8.5x7.9 far smaller than 34x51ft plan - footprint is split part of building, model uses nomination dims, identity_held too-small/split.
Anchor = footprint ring vertex-mean (-114.05898912, 35.19483698), never the NRHP point
(-114.05900878399996, 35.194860962000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.4×15.5 m block on footprint axes (u at 91.9°,
   front at +v), flat roof, 2 floor(s), eave 6.4 m / total 7.0 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (arcade2), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): 2-story pseudo-arch porch on three sides both levels with balustrades, north projecting room (3 windows), south garage with sundeck rail, enlarged 6/1 windows; split footprint remains. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 93001324 Black, Arthur F., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/93001324-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 2-story front porch with pseudo-arches on three sides and wood balustrades, north projecting room and south garage/sundeck absent; footprint split part only (67.2m2 vs 34x51ft plan)
footprintProblem: too-small

## Critique
Spanish Colonial Revival vernacular, 2-story stucco, flat metal roof, 6/1 front windows, arched 2-story porch. Render plain flat-roof box with small regular windows; defining arcade/balcony not readable, model uses nomination dims over split footprint.

## Regression / detail check
Windows regular but wrong size/rhythm; silhouette loses arches/balustrade entirely.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/93001324-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Split footprint 67.2m2 vs 34x51ft plan; pseudo-arch porch reads as black cluster at far edge
footprintProblem: too-small

### Critique
2-story pseudo-arch porch on three sides both levels with balustrades, north projecting room, south garage/sundeck rail and enlarged windows added; flat-roof stucco massing improved. Arches/balustrades not legible, windows arched not 6/1.

### Regression / detail check
Porch complexity evidence-based but render legibility regressed; sundeck rail correct detail, openings regular.
