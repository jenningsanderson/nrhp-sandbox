---
nrhp_ref: 82004994
name: Eastern Slope Inn
state: new-hampshire
county: carroll
city: North Conway
address: Main St.
gers_id: 36aa830c-d481-4cc9-a6c5-aaffd8a934e1
overture_version: 2
status: finished
held_reason: null
lon: -71.12973126428571
lat: 44.054385857142854
eave_height_m: 10.2
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004994
sculpt: sculpt.py
anchor:
  lon: -71.12973126428571
  lat: 44.054385857142854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e17d552e54c851c03e271829ef0646401872118450c851c0e9c028f7f1064640c1351c3b4dc851c0e8fc6f80f4064640aacb738e4bc851c09139e004f0064640b63412fc4ac851c0bcbec579ee06464040df71e547c851c07f106ed7f00646401c45d61a4ac851c00b5751cdf6064640cf4e064749c851c0d5850e70f70646401b2b31cf4ac851c0f635dc91fb064640f1a8e7934bc851c05081ddfafa064640f05af8b04dc851c0eea87bae000746406cb587bd50c851c0fbd23659fe064640d26cc3cd4ec851c0aa2e3b1ff90646404be658de55c851c060611cb7f3064640e17d552e54c851c03e271829ef064640
  bbox:
  - -71.130241
  - 44.0541527
  - -71.1293882
  - 44.0547083
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ae25bf2c-0de0-415d-93f9-b3c1233f7b59
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004994 — Eastern Slope Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF page 1 viewed)

1926 three-story hip-roofed wood-frame T-plan inn, main elevation 190 ft, rear wing 125 ft, Southern Colonial/Mount Vernon inspired; 13 pairs of windows across facade, mostly 8/1 sash, three-story pilasters at end bays, tall central portico on four Corinthian columns over three central bays, modillioned cornice, stucco tympanum with elliptical window, Venetian central window, semi-elliptical fan over door, pale red asphalt shingle roof, eight gable dormers with 6/6 sash on front slope, square balustraded observation platform at roof intersection, first-floor piazza (eastern half enclosed). Photo 1 viewed: white clapboard, dark roof in photo, portico, dormers, pergola piazza.

## Match decision

confident: exact Overture name Eastern Slope Inn, point-in-footprint, score 115. Chosen GERS `36aa830c-d481-4cc9-a6c5-aaffd8a934e1` v2, score 115.0,
dist 0.0 m, area 1782 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.12973126428571, 44.054385857142854), never the NRHP point [-71.12975035299996, 44.05442478600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 27.9°),
   roof/tower massing per nomination (see sculpt.py comments for dimensions).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 10.2 m / total 13.8 m from nomination form,
stated dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 82004994 Eastern Slope Inn
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Verify/reduce plain south block and correct roof to pale-red/dark shingle tone
footprintProblem: none
190ft 3-story facade, 13 window pairs, 8 dormers, central Corinthian portico, piazza and observation platform match nomination/photo.
Foreground south block reads as an unrelated plain hip block against the T-plan inn.
Exact-name point-in-footprint identity confident; pilasters/Venetian window present.
