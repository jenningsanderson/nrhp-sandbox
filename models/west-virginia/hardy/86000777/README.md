---
nrhp_ref: '86000777'
name: Meadows, The
state: west-virginia
county: hardy
city: Moorefield
address: US 220
gers_id: e31fce56-779e-4e82-a788-bb22c82535c9
overture_version: 4
status: finished
held_reason: null
lon: -78.95531302857144
lat: 39.08581194285715
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000777.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000777.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000777
anchor:
  lon: -78.95531302857144
  lat: 39.08581194285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ee16372424bd53c0563e1581fb8a434095eeaeb321bd53c0b0bd6081f98a4340cc4cc4b620bd53c0ccca9b68fc8a43406ad6be2525bd53c08fbae70a008b434016a4198b26bd53c07f47f9eefb8a43409aa2128d24bd53c0f797384dfa8a4340ee16372424bd53c0563e1581fb8a4340
  bbox:
  - -78.9554775
  - 39.0857393
  - -78.9551217
  - 39.0859388
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000777 — Meadows, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Inventory: mid-19th c. brick Greek Revival, stone foundation, standing-seam, attenuated frieze decorated vent windows, low-pitch hipped roof with captain's walk, entrance, front porch possibly c.1900. Plan 90x40ft sketch. Footprint 347m2; model 2-story hip block + captain walk + front porch, bays inferred 5.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/86000777-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 34.5, dist 5.5m, area 347.4m2, name None, evidence ['dist 5.5m']; flag: bays inferred.
Anchor = footprint ring vertex-mean (-78.95531302857144, 39.08581194285715), never the NRHP point [-78.95519311699996, 39.08591099300003].
Footprint 347.4 m2, dist 5.5 m, score 34.5, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.4 m, total 10.0 m. 2 stories + low hip + captain walk.
No Mapillary used. No self-judge; held pending independent judge.

## Judge reviews

# Independent Judge — 86000777 Meadows, The

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Two-story brick block, low-pitch hip, frieze band, chimneys and front porch read; 347m2 footprint close to 90x40ft plan.

Final scores: 4/3.5/3/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: captain's walk reduced to flat roof patch and attenuated frieze vent windows not readable; porch is generic shed
footprintProblem: none
