---
nrhp_ref: 1311360
name: Huerfano County High School
state: colorado
county: huerfano
city: Walsenburg
address: 415 Walsen Ave.
gers_id: b86169e8-1502-431e-8f1d-8d562c785fbe
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.78657705
lat: 37.6309208
eave_height_m: 10.5
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001200
sculpt: sculpt.py
anchor:
  lon: -104.78657705
  lat: 37.6309208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000326da41158325ac0696ff085c9d042406cefae0e5b325ac0bed5dfb7c6d042402d57e47c56325ac053ee9980bad04240f3d4d97f53325ac0fe87aa4ebdd04240326da41158325ac0696ff085c9d04240
  bbox:
  - -104.7868077
  - 37.6306916
  - -104.7863464
  - 37.63115
publishable: false
footprint_problem: main-block
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001200 — Huerfano County High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; additions excluded, main block only. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1920 three-story school facing Walsen Ave, rectangular parcel NW-SE, 1976 gym + locker additions NW/rear non-compatible, Tioga School SW not modelled. Photo 1 viewed: dark brick 3-story block, regular sash bays, flat roof/parapet, central entry.

## Match decision

Chosen GERS `b86169e8-1502-431e-8f1d-8d562c785fbe` v1, score 90.0, dist 0.0 m,
area 899.4 m², name None, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-104.78657705, 37.6309208), never the NRHP point [-104.78660928499994, 37.63087971900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.1×18.7 m block on footprint axes (u at 120.8°,
   front at +v), flat roof, eave 10.5 m / total 11.3 m.
2. Openings/features: 9 front bays, 3 floor(s), features: parapet steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 05001200 Huerfano County High School

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed; brick texture in glTF, renderer shows default wall tone.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/2.5/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Central entry projection/parapet emphasis of the dark-brick 3-story front is missing; render is a regular sash-bay block with heavy flat roof slab and no legible main entrance hierarchy.
footprintProblem: main-block footprint 48.1x18.7m; 1976 gym/locker additions and Tioga School excluded
