---
nrhp_ref: '99000419'
name: St. Andrew's Episcopal Church
state: idaho
county: shoshone
city: Mullan
address: 104 Hunter Ave.
gers_id: 484ce39f-f414-4f5c-aecf-f089dbb3700e
overture_version: 2
status: finished
held_reason: null
lon: -115.80127865
lat: 47.4696799
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000419
sculpt: sculpt.py
anchor:
  lon: -115.80127865
  lat: 47.4696799
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000faf02c4146f35cc0c1ef952f1ebc4740e8267b9546f35cc0610f37f11fbc4740da6c510b4af35cc0ea268cc11ebc4740ec3603b749f35cc04a07ebff1cbc4740faf02c4146f35cc0c1ef952f1ebc4740
  bbox:
  - -115.8013943
  - 47.469635
  - -115.801163
  - 47.4697248
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000419 — St. Andrew's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium (top score, no margin over segmented neighbor).

## Evidence (Section 7 read; Photos PDF viewed)

One-story gable-front Gothic church, wood drop siding, steep metal roof, front (north to Hunter Ave) central projecting gable vestibule with round-arched entry, paneled Gothic door, open steps, flanked by single Gothic-arched windows with decorative muntins; east/west sides identical three Gothic windows each; rear unadorned; cross at front gable. Photos from N/NW/W.

## Match decision

Chosen 484ce39f v2 (score 37.7, 2.3 m, clean 16.4x6.2 m nave rectangle axis 14deg) over 356949ae (37.4, segmented L strip immediately north) and 2c5169fb/5544cf24 parallel strips — segmented footprint grouping noted, margin is thin so confidence medium. Front taken at west gable end toward Hunter Ave diagonal.
Anchor = footprint ring vertex-mean (-115.80127865, 47.4696799), never the NRHP point
(-115.80139298899996, 47.46971073900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4x6.2 m model on footprint axes (u at 14°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.8 m / total 6.8 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.9, 0.87, 0.8, 1], roof [0.45, 0.42, 0.4, 1], accent [0.95, 0.93, 0.88, 1], texture wood.
Gaps: Front-end orientation vs caption 'faces north' resolved to avenue diagonal; cross is finial, not statue. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 99000419

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Match margin over the segmented neighbouring footprint is thin and the modelled front is the west gable end rather than the documented north front to Hunter Ave.
footprintProblem: none

Steep gable-front nave, projecting vestibule with Gothic entry, flanking Gothic windows, three Gothic windows per side, cross and steps match text/photos; drop siding/metal roof palette is plain.
