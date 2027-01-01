---
nrhp_ref: '76001942'
name: Elmwood
state: west-virginia
county: monroe
city: Union
address: N of Union off U.S. 219
gers_id: 794d9137-6c7c-4222-b75c-4a4f06cf3d8e
overture_version: 4
status: finished
held_reason: null
lon: -80.53959261818181
lat: 37.595721700000006
eave_height_m: 9.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001942
anchor:
  lon: -80.53959261818181
  lat: 37.595721700000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003c3bcf8e8a2254c04503c2983ecc42407e479e35892254c0b029464c3fcc424049c1ae81882254c05edb36e73bcc424026361fd7862254c0db6cacc43ccc424044a852b3872254c07a9a82eb40cc4240fd9f68c3862254c0855ca96741cc42400e959059872254c0d7f26f3c44cc42409142fe3e882254c0b4ee7ac443cc4240d2318c60882254c0549e8a6544cc4240adab5d6e8b2254c05ba9b1ce42cc42403c3bcf8e8a2254c04503c2983ecc4240
  bbox:
  - -80.5397602
  - 37.5955781
  - -80.5394753
  - 37.5958373
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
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

# 76001942 — Elmwood

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7+photo: c.1835 brick Flemish bond, almost square, 3 floors (12ft ceilings), low inconspicuous roof with captain's walk, 6/6 windows, formal entrance sidelights/fanlight, wide veranda 2-story balcony Chinese Chippendale railings, 4 huge plastered brick columns, pediment/fanlight over veranda, wide eaves carved cornice, chimneys in thick walls, 1910 2-story porch east/north. Footprint 423m2 complex incl porches - flag merged porch trace; model square main + veranda.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/76001942-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 423.0m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: merged porch/complex footprint.
Anchor = footprint ring vertex-mean (-80.53959261818181, 37.595721700000006), never the NRHP point [-80.53949327999999, 37.595746192000036].
Footprint 423.0 m2, dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 9.6 m, total 11.4 m. 3 floors x ~3.6m ceilings (Section7 12ft) + low roof/captain walk.
No Mapillary used. No self-judge; held pending independent judge.

## Judge reviews

# Independent Judge — 76001942 Elmwood

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Three-story square brick mass, 6/6 rhythm, chimneys and low hip/captain's walk read; footprint trace merges porches.

Final scores: 4/3.5/3/4/3 = 3.50
Verdict: PASS
Largest discrepancy: two-story veranda/balcony with four huge plastered columns and Chinese Chippendale railings reduced to thin-post flat canopy; captain's walk minimal
footprintProblem: merged
