---
nrhp_ref: '86001173'
name: US Post Office
state: arizona
county: mohave
city: Kingman
address: 310 N. Fourth St.
gers_id: 7d3e1c94-c343-489b-a7c3-652b5e2227f0
overture_version: 1
status: finished
held_reason: null
lon: -114.05253582
lat: 35.19040392
eave_height_m: 4.8
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001173
sculpt: sculpt.py
anchor:
  lon: -114.05253582
  lat: 35.19040392
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004e1b1f775b835cc09fa5756561984140761b2f385e835cc08c20dfef619841401da21bab5e835cc072f101cb5b984140bf0177ea5b835cc019366f415b9841404e1b1f775b835cc09fa5756561984140
  bbox:
  - -114.0526531
  - 35.1902849
  - -114.0524576
  - 35.1904888
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001173 — US Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1935 US Post Office, Period Revival/Italian influence, 1 story 50x70ft, stucco over concrete block, flat built-up roof flat parapet, original 6/6 windows with arched recessed openings, recessed entry with original wood framing, concrete steps, canales of metal, modest Italian Revival influence (inventory pp.1-2, photo SW). Text not digitized.

## Match decision

Chosen GERS `7d3e1c94-c343-489b-a7c3-652b5e2227f0` v1, score 39.2, dist 0.8 m,
area 321.3 m², sources ['OpenStreetMap']. score39.2 d0.8m area321.3; Masonic Lodge footprint 2.5m away rejected (separate ref 86001164).
Anchor = footprint ring vertex-mean (-114.05253582, 35.19040392), never the NRHP point
(-114.05247648699998, 35.190285577000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×20.9 m block on footprint axes (u at -6.9°,
   front at +v), flat roof, 1 floor(s), eave 4.8 m / total 5.6 m.
2. Openings/features: front bays [0.16, 0.32, 0.68, 0.84], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (none), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

## Judge reviews

# Judge — 86001173 US Post Office

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001173-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Canales, recessed-entry wood framing and arched recess depth simplified; lettering not modelled
footprintProblem: none

## Critique
1935 Period Revival post office, 1-story 50x70ft, stucco, flat parapet, 6/6 windows in arched recessed openings, recessed entry, concrete steps. Render massing, flat parapet, arched front/side bays and stucco palette match photo/form; footprint 321.3m2 vs 325m2 plan. Openings regular, no silhouette errors.

## Regression / detail check
Regression/detail: arches regular, parapet clean, no invented ornament; signage absence noted, not a defect at this scale.
