---
nrhp_ref: '82000322'
name: Caldwell Odd Fellow Home for the Aged
state: idaho
county: canyon
city: Caldwell
address: N. 14th Ave.
gers_id: 446cacbe-1b1c-49c9-9c05-1c14b58704fe
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.673442833
lat: 43.66641425
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000322
sculpt: sculpt.py
anchor:
  lon: -116.673442833
  lat: 43.66641425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d82b2cb81f2b5dc00c93a98251d54540ec32fca71b2b5dc013b875374fd54540b83f170d192b5dc05c001aa54bd545406aa2cf47192b5dc063f19bc24ad54540537aa697182b5dc0c8ea56cf49d5454018963fdf162b5dc05e68aed348d5454013f3aca4152b5dc0dcbddc2747d545401fa16648152b5dc0f9d687f546d54540f06ab933132b5dc0bc3c9d2b4ad5454082e49d43192b5dc0a699ee7552d54540e4d9e55b1f2b5dc01b62bce655d54540679e5c53202b5dc065aa605452d54540d82b2cb81f2b5dc00c93a98251d54540
  bbox:
  - -116.673848
  - 43.666228
  - -116.673047
  - 43.666684
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000322 — Caldwell Odd Fellow Home for the Aged

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

two-story stucco Second Renaissance Revival, minimally U-shaped, 139ft6in hip-and-ridge lateral block, 45ft deep at short forward end wings with lower hipped roofs, two-story outset end sections flat roofs lower than main eaves, west outset absorbed into long one-story addition, central entry porch, metal-tile roofs, modillion eaves, seven bays coffered Ionic pilasters, central five bays one 3-over-1 sash each, outer bays two windows wide, end wings three windows, first-story extra tall trisected transoms. Photo from south-southwest (gate).

## Match decision

point-in merged outline score90 area1097m2 70.7m long vs documented 42.5m historic block + west addition; historic inset at documented scale u-16..26, west addition demoted low.
Anchor = footprint ring vertex-mean (-116.673442833, 43.666414250), never the NRHP point
(-116.67327636799996, 43.66648053800003). Overture 2026-12-16.0, GERS 446cacbe-1b1c-49c9-9c05-1c14b58704fe v2,
score 90.0, dist 0.0m, area 1097.0m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -43deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.6 m / total 10.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.80, 0.68, 0.50, 1], roof [0.42, 0.3, 0.24, 1], accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: addition extent demoted, not surveyed; porch enclosure simplified. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Demoted west-addition slab shrunk from 24x12 m/3.2 m high to 12x6 m/1.45 m and entry porch opened on columns with door on the facade, so the documented 42.5 m historic block dominates. footprintProblem: too-big (merged outline; slab is a demoted marker only). Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.5/4.0/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Demoted west-addition slab from the merged outline still extends the model far beyond the documented 42.5 m historic block
footprintProblem: too-big

Final scores: 3.5/3.5/3.5/3.0/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Rear elevation is near-blank with four small upper windows and walls read dark brown rather than light stucco
footprintProblem: too-big
