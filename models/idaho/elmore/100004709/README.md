---
nrhp_ref: '100004709'
name: Featherville School
state: idaho
county: elmore
city: Featherville
address: 4348 N. Pine-Featherville Rd.
gers_id: 893cbcd9-394b-43a5-8825-f89aece2f45e
overture_version: 3
status: finished
held_reason: null
lon: -115.2595114
lat: 43.609025
eave_height_m: 3.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004709
sculpt: sculpt.py
anchor:
  lon: -115.2595114
  lat: 43.609025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b64ab0389cd05cc04206f2ecf2cd45407b6649809ad05cc06b990cc7f3cd4540348639419bd05cc05e83bef4f6cd45406e6aa0f99cd05cc064744012f6cd4540b64ab0389cd05cc04206f2ecf2cd4540
  bbox:
  - -115.259581
  - 43.608976
  - -115.25943
  - 43.609099
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 100004709 — Featherville School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

Ca.1912 one-room school, 26x32 ft, white clapboard, steep corrugated-metal front gable (peak 26 ft 4 in), bell cupola at front peak (31 ft), central north porch 12x8 ft with open-timbered gable on two posts, double entry doors, six banked 3x6 ft 1/1 sash on west, small square entry-hall window west, symmetrical fixed window east, rear door no windows, inset brick chimney at rear. Photos 1-3 viewed: exterior SE, primary north elevation, west elevation with banked windows.

## Match decision

Top candidate score 90 point-in-footprint, 101 m2, 11.3x9.0 m vs documented 9.8x7.9 m plus porch; margin decisive. Rejected Featherville Saloon/cafe name-similar blocks 360 m away.
Anchor = footprint ring vertex-mean (-115.2595114, 43.6090250), never the NRHP point
(-115.25950320699997, 43.60901930000006). Chosen candidate score 90.0, dist 0.0 m,
area 101.1 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.9x11.3 m block on footprint axes (u at -161°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 9.5 m from nomination form, documented dimensions
and photo proportion. Wall [0.92, 0.9, 0.84, 1], roof [0.62, 0.66, 0.68, 1], accent [0.35, 0.33, 0.3, 1], texture wood.
Gaps: East side kept near-blank per text (one fixed window); rear privy non-contributing, not modelled. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 100004709

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Plan overscaled vs documented 26x32 ft (model 8.9x11.3 m rooted in footprint), so steep roof dominates more than in photos; cupola simplified, no open bell stage.
footprintProblem: none

Steep front gable, north porch on two posts, six banked west sash plus small entry window, near-blank east, rear chimney/door, white clapboard and metal roof all match Section 7 and exterior photos 1-3.
