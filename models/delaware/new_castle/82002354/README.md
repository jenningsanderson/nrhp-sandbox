---
nrhp_ref: '82002354'
name: Bloomfield
state: delaware
county: new_castle
city: St. Georges
address: US 13
gers_id: 6c1a6827-46be-43f3-8ae1-2802866772b7
overture_version: 2
status: finished
lon: -75.6562316
lat: 39.55569962
eave_height_m: 6.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002354
anchor:
  lon: -75.6562316
  lat: 39.55569962
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b4efc6200ea52c095449b8823c74340d0752b9501ea52c08427994121c74340606a95aafee952c003f9c89c1dc743402b436678fde952c01316cbe31fc743409b4efc6200ea52c095449b8823c74340
  bbox:
  - -75.6563466
  - 39.5555912
  - -75.6560956
  - 39.5557719
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 82002354 — Bloomfield

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

two-and-a-half story, five-bay, cross-gable frame house with asymmetrical floor plan and porch on three sides; off-center facade entrance, inside end brick chimney west, interior brick chimney east, irregular second-story fenestration, steeply pitched cross gable, bracketed; rear addition two-bay section extends beyond main block east; steep central gable, deep one-story veranda, bracketed overhanging cornice (Text pp.26,28). Photos p.1 facade facing southwest: white clapboard, paired round-arch attic windows in central cross gable, dark shutters, wraparound porch; p.3 rear cross gable + lower service wing. Tenant house candidate rejected (named tenant house, 73.7m2).

Identity confidence: confident — top candidate chosen (score 59.0, dist 6.0 m, area 196.1 m2, Overture name 'Bloomfield', evidence ['dist 6.0m', "name-sim 1.00 'Bloomfield'"], Overture height 3.554961681365967). NRHP point [-75.65630278599997, 39.55560570800003] (never the anchor). Anchor = footprint ring vertex-mean (-75.6562316, 39.55569962), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim, chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 6.2 m, total 10.4 m. Eave 6.2/ridge 9.8, cross-gable ridge 10.4 from Photos pp.1,3 proportions (2.5 story); Overture height 3.55 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 82002354 Bloomfield (NJ18, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Brick chimneys are modelled in near-black accent and the Gothic bargeboard trim is absent, flattening the picturesque silhouette.
footprintProblem: merged

Separate critical judge NJ18, did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ18/ and compared with nomination text/photos in cache-NC20 and README/sculpt.py. Renderer ignores wall baseColorTexture (wall material has texture, no baseColorFactor, so it paints walls default tan); materials scored from sculpt.py WALL/ROOF/ACCENT palette + TEXTURE and glTF roof/trim/accent baseColorFactors. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Identity confidence: confident — Overture name 'Bloomfield', score 59.0, 6.0 m, tenant house explicitly rejected; form matches photos. Massing 4.0: 2.5-story main block, steep central cross-gable (ridge 10.4 m over 9.8 m main ridge), lower east service wing and porch on three sides all present; cross-gable bay is a full-depth block, slightly heavy. Openings 4.0: off-centre door, irregular six-window upper facade, paired round-arch attic windows front and rear, dark upper shutters; ground-floor shutters missing. Features 3.5: porch columns on three sides, bracketed cornice and steps present; bargeboards absent. Materials 3.5: WALL [0.92,0.90,0.84] clapboard texture and grey-brown roof [0.45,0.42,0.40] match white frame house, but chimneys use accent [0.15,0.16,0.18] instead of brick. Footprint 3.5: plain 196.1 m2 rectangle merging main block, wing and porch, internal splits inferred; model extent fills it without overshoot. No regularity regression: irregular fenestration preserved.
