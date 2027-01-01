---
nrhp_ref: '84000314'
name: Bank of Burbank
state: oklahoma
county: osage
city: Burbank
address: McCorkle and 1st Sts.
gers_id: 1d778822-47ed-445b-a71c-0e65c1b2fbd3
overture_version: 1
status: finished
held_reason: null
lon: -96.72671576
lat: 36.69808103
eave_height_m: 4.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000314
sculpt: sculpt.py
anchor:
  lon: -96.72671576
  lat: 36.69808103
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e139a5cd822e58c024b0de4d5c594240a504b3f8832e58c0423f53af5b594240cf86fc33832e58c07a1c06f357594240e2e3b8f8802e58c0c6850321595942408e6f9461812e58c08448861c5b594240ede75e71822e58c01950148d5a594240e139a5cd822e58c024b0de4d5c594240
  bbox:
  - -96.7268049
  - 36.6979965
  - -96.7266218
  - 36.6981294
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 84000314 — Bank of Burbank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Bank of Burbank one-story native sandstone coursed ashlar, flat roof 3ft parapet except rear, NW corner First/McCorkle no adjoining buildings, east facade two large fixed windows concrete lintels/sills, south two fixed windows + door, north plain no openings, west rear 1/1 window, cutaway entry round arch five concrete steps half-round transom, '19BANK10' inscription. Photo footprint-scale building ~13m, nomination dims OCR-uncertain.

## Match decision

Chosen GERS `1d778822-47ed-445b-a71c-0e65c1b2fbd3` v1, score 90.0, dist 0.0 m,
area 131.9 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 131.9m2 extents 13.3x12.8m, margin 79.2.
Anchor = footprint ring vertex-mean (-96.72671576, 36.69808103), never the NRHP point
(-96.72663628199996, 36.69805696000003). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.3×12.8 m block on footprint axes
   (u at -71.6°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (3 front / 3 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture ashlar.
Heights eave 4.6 m / total 5.5 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 84000314 Bank of Burbank
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Bank of Burbank one-story native sandstone coursed ashlar, flat roof 3ft parapet except rear, NW corner First/McCorkle no adjoining buildings, east facade two large fixed windows concrete lintels/sills, south two fixed windows + door, north plain no openings, west rear 1/1 window, cutaway entry round arch five concrete steps half-round transom, '19BANK10' inscription. Photo footprint-scale building Model: 1. Massing: footprint-rooted 13.3×12.8 m block on footprint axes (u at -71.6°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (3 front / 3 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculp Match: score 90.0, dist 0.0 m, area 131.9 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 131.9m2 extents 13.3x12.8m, margin 79.2. Anchor = footprint ring vertex-mean (-96.72671576, 36.69808103), never the NRHP point (-96.72663628199996, 36.69805696000003). Identity: identity ok. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
