---
nrhp_ref: 1835369
name: Temple Town Hall
state: new-hampshire
county: hillsborough
city: Temple
address: Main St., jct. of NH 45 and Gen. Miller Hwy.
gers_id: 683bef0c-da73-4129-95ef-1df82d2d1556
overture_version: 2
status: finished
lon: -71.85168815
lat: 42.8199707
eave_height_m: 5.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000551
sculpt: sculpt.py
anchor:
  lon: -71.85168815
  lat: 42.8199707
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f156a71485f651c077d1fcd6f3684540dde401767ff651c0c5d0a057f268454012fb5f097ff651c0295c8fc2f5684540276d05a884f651c0db5ceb41f7684540f156a71485f651c077d1fcd6f3684540
  bbox:
  - -71.8518726
  - 42.8198957
  - -71.8515037
  - 42.8200457
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000551 — Temple Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1842 Temple Town Hall, rectangular wood-frame Greek Revival, gable end east facing common, originally 36x44 ft + c.1880s 20 ft west extension full width + lower/narrower 2005 west addition; clapboard, facade entablature on wide corner pilasters, central entrance with 15-light transom, tall 16/16 windows flanking and 3+1 on each side, square attic window in gable, 2-stage tower: clapboard lower stage, tall belfry with corner pilasters/entablature, tall openings with panels below, parapet with pyramidal corner spires and diamond outlines. Photo 1 viewed (east facade). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 5.6 m / total 15.0 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `683bef0c-da73-4129-95ef-1df82d2d1556` v2, score 62.0, dist 3.0 m,
area 328.8 m², sources OpenStreetMap, Microsoft ML Buildings. confident: score 62, 3.0m, OSM name exact 'Temple Town Hall', footprint 28.5x11.7m = 36 ft width with extensions; library north candidate rejected by name.
Anchor = footprint ring vertex-mean (-71.8516882, 42.8199707), never the NRHP point
(-71.85161386099998, 42.82004209200005).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at -10.2°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 07000551 Temple Town Hall
Judge agent: separate judge
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Add belfry paneling below tall openings and diamond outlines on parapet; separate 2005 west addition from c.1880s extension.
footprintProblem: none
Rectangular Greek Revival gable-front hall, lower west extension and two-stage tower with parapet and pyramidal corner spires match photo 1 silhouette.
Central door with transom panel, tall flanking 16/16-type windows, attic gable window and four tall windows per side are regular and documented.
Wide corner pilasters, entablature band, belfry openings on three faces and corner spires present; diamond/panel detail missing.
White clapboard texture and gray asphalt roof correct.
Exact OSM name match and 36 ft width with extensions; footprintProblem none.
