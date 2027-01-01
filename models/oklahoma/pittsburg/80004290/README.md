---
nrhp_ref: '80004290'
name: Mine Rescue Station Building
state: oklahoma
county: pittsburg
city: McAlester
address: 509 South 3rd St.
gers_id: a33b3607-2c16-4cdf-a1d8-f9da59bf27be
overture_version: 4
status: finished
held_reason: null
lon: -95.76840658
lat: 34.9262747
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004290
sculpt: sculpt.py
anchor:
  lon: -95.76840658
  lat: 34.9262747
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de7b139e2bf157c045fc1e50917641402f9c10df2ef157c0dfbaacd39276414041a841872ff157c075a098068f764140bae7af462cf157c0dbe10a838d764140de7b139e2bf157c045fc1e5091764140
  bbox:
  - -95.7685259
  - 34.9261936
  - -95.7682872
  - 34.9263558
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 80004290 — Mine Rescue Station Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Mine Rescue Station Building: 1910 two-story red brick (later painted tan with brown trim), 1914 one-story north wing, flat/parapet roof with stepped central parapet (photo), regular rectangular windows, central entrance with steps; photo front viewed.

## Match decision

Chosen GERS `a33b3607-2c16-4cdf-a1d8-f9da59bf27be` v4, score 90.0, dist 0.0 m,
area 251.1 m², sources ['Microsoft ML Buildings']. score 90.0 point-in-footprint area 251.1, margin 53.9 over 99.8m2 neighbour.
Anchor = footprint ring vertex-mean (-95.76840658, 34.92627470), never the NRHP point [-95.76836232299996, 34.92620400900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9.44,9.44] v[-6.67,6.67] m on footprint axes
   (u at -15.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80004290 Mine Rescue Station Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mine Rescue Station Building: 1910 two-story red brick (later painted tan with brown trim), 1914 one-story north wing, flat/parapet roof with stepped central parapet (photo), regular rectangular windows, central entrance with steps; photo front viewed. Model: 1. Massing: footprint-rooted rect u[-9.44,9.44] v[-6.67,6.67] m on footprint axes (u at -15.7°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 251.1 m², sources ['Microsoft ML Buildings']. score 90.0 point-in-footprint area 251.1, margin 53.9 over 99.8m2 neighbour. Anchor = footprint ring vertex-mean (-95.76840658, 34.92627470), never the NRHP point [-95.76836232299996, 34.92620400900006]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
