---
nrhp_ref: '82000342'
name: O'Neill Brothers Building
state: idaho
county: elmore
city: Glenns Ferry
address: Idaho St.
gers_id: 0013aa0a-5ca7-46d8-91ff-d57e7bf522fb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.2994401
lat: 42.9538979
eave_height_m: 4.6
total_height_m: 5.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000342
sculpt: sculpt.py
anchor:
  lon: -115.2994401
  lat: 42.9538979
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000076f7a52325d35cc01e256541177a4540a547f88326d35cc0dfac1cb51d7a45402c4a09c12ad35cc0456458c51b7a4540c653eaed2ad35cc0333be6971c7a45402fdbf3a130d35cc0ff4701fd197a45406581c0142fd35cc0bb29e5b5127a454076f7a52325d35cc01e256541177a4540
  bbox:
  - -115.2998433
  - 42.953696
  - -115.2991418
  - 42.9540316
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000342 — O'Neill Brothers Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
footprint_problem: merged — historic portion modelled at documented scale inset, additions demoted.

## Evidence (Section 7 read; nomination photos viewed)

1914 O'Neill Brothers Building: modest one-story brick block 19 ft 10 in by 80 ft, facade largely filled by storefront with coffered window bases, plate glass and mezzanine lights, outset stretcher-brick string course a few feet above mezzanine with centered double-cross vent, door replaced, display windows half-boarded in 1980 photo. Photo viewed from south-southeast: narrow brick front, parapet, vertical sign.

## Match decision

Top candidate point-in-footprint score 90 but 1267 m2/51.9x25.7 m is a merged block; historic 6.05x24.4 m store modelled at documented scale inset within it (footprint_problem: merged), offset toward NRHP point side, additions demoted. Rejected 91.9 m2 fragment north (wrong plan proportions).
Anchor = footprint ring vertex-mean (-115.2994401, 42.9538979), never the NRHP point
(-115.29946738899997, 42.953934084000025). Chosen candidate score 90.0, dist 0.0 m,
area 1267.5 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.05x24.4 m block on footprint axes (u at 17°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 5.05 m from nomination form, documented dimensions
and photo proportion. Wall [0.54, 0.33, 0.25, 1], roof [0.38, 0.35, 0.32, 1], accent [0.8, 0.74, 0.64, 1], texture brick.
Gaps: Lateral inset position within merged block approximate; vertical sign lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-5 fix (2026-12-30): narrow front = -v face (photo from south-southeast), beveled entry at right; storefront recomposed without overlap — plate glass with coffered bases, four mezzanine lights, string course with double-cross vent, dropped ornaments, stepped corbel table, low parapet peak with coping; roof recessed behind parapet; vertical sign seated on facade brackets; plain dark sash; historic 19 ft 10 in x 80 ft store inset in merged block with low demoted fabric behind/left.
Rounds now include `rounds/stage-5.gltf` (= candidate).

## Judge reviews

# Independent judge — 82000342

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Narrow historic store is inset at an approximate lateral offset inside a 1267 m2 merged block, and the storefront/mezzanine composition is garbled at the front face in render.
footprintProblem: merged

19 ft 10 in x 80 ft brick massing, plate-glass storefront, mezzanine band, string course with double-cross vent, vertical sign and chimney are documented features present in the model.
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Demoted merged-block fabric still dominates the narrow historic store in render and the storefront/mezzanine front remains garbled/illegible, with lateral offset inside the 1267 m2 envelope approximate.
footprintProblem: merged
