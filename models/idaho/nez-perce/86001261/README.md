---
nrhp_ref: '86001261'
name: Breier Building
state: idaho
county: nez-perce
city: Lewiston
address: 631--633 Main St.
gers_id: 58bcf038-b035-43a6-8be1-1b8892e6a169
overture_version: 2
status: finished
held_reason: null
lon: -117.018380333
lat: 46.416878533
eave_height_m: 17.2
total_height_m: 18.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001261
sculpt: sculpt.py
anchor:
  lon: -117.018380333
  lat: 46.416878533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007f8d7ffa2a415dc0839e72f15c3547408b3b399e2a415dc08e7406465e35474040eac08330415dc0aaaf5351613547401c0b0a8332415dc0739b15f6593547400d73ddef2b415dc0214d06915635474026a4da4c2a415dc04e8bb0975c3547407f8d7ffa2a415dc0839e72f15c354740
  bbox:
  - -117.018708
  - 46.4167043
  - -117.0182068
  - 46.4170324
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

# 86001261 — Breier Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1923 five-story (plus mezzanine) red brick-veneered commercial block, steel/concrete/brick, flat roof low parapet with concrete cap, nine-bay Main St facade, four rows of nine 1/1 sash, concrete belt course each floor, entablature with concrete cornice, frieze of three dropped band courses forming shallow arches with brackets and small vent window centered below each arch. Photo: corner view, storefront ground floor, belt courses, parapet.

## Match decision

Chosen 58bcf038 v2 score37.0 dist3.0m area855m2, margin over next (13.3, named Lewiston State Office Building 96m away, rejected as different building). Footprint rect 33.0x26.5m nearly fills outline; Overture height 4.6m contradicts documented five stories, ignored for height.
Anchor = footprint ring vertex-mean (-117.018380333, 46.416878533), never the NRHP point
(-117.01868691799996, 46.416922904000046). Overture 2026-12-16.0, GERS 58bcf038-b035-43a6-8be1-1b8892e6a169 v2,
score 37.0, dist 3.0m, area 855.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 33.0x26.5 m frame u at 159.6° (see sculpt.py), roof/tower massing per nomination. Full footprint block (not overscaled: outline is the building). Front = -v long face (Main St).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 17.2 m / total 18.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.35, 0.3, 0.28, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 86001261

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Frieze shallow arches/brackets/vent windows and storefront read weakly; nine-bay rhythm is clearer on side than Main St front in renders.
footprintProblem: none — 33.0x26.5m outline, dist 3.0m, area 855m2 fits five-story block

Flat parapet block, four window rows over ground floor, belt courses and red brick match photo; height 18.4m.
