---
nrhp_ref: '75000995'
name: Grand Army of the Republic Hall
state: minnesota
county: meeker
city: Litchfield
address: 370 N. Marshall St.
gers_id: b05d3e1d-143e-42af-a566-0a7c7c92db95
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.5263904909091
lat: 45.12828401818182
eave_height_m: 5.5
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000995
sculpt: sculpt.py
anchor:
  lon: -94.5263904909091
  lat: 45.12828401818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000413278f3afa157c0981359106f90464076d20cf3afa157c06334e14d6d904640e7e6768ab0a157c06334e14d6d9046405e00d017b1a157c0ec8db51a6d904640fe81cd94b1a157c0d4939e8e6c9046409fd5b8edb1a157c07677f8c66b904640b773ab31b2a157c0290efb986a90464075988ae8b2a157c0290efb986a904640e0d8b3e7b2a157c01f44d72a66904640ba015592aba157c0de825b2d6690464019219793aba157c02cd32f116f904640413278f3afa157c0981359106f904640
  bbox:
  - -94.5265447
  - 45.1281179
  - -94.5260969
  - 45.1283895
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000995 — Grand Army of the Republic Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1885 GAR Memorial Hall, cream brick 28x60ft, walls 18ft, medieval-fortress manner: central front tower with arched door, fan transom, inscribed GAR/1885 stone, small round window above; two tall semi-elliptical 2/2 front windows flanking tower; small turrets at front corners and two more projecting from roofline along each side wall; four windows south wall, one north; 1961 brick museum addition butted to rear. Photo 1 viewed.

## Match decision

identity_held: nearest footprint is merged hall+1961 museum complex (925m2, score19.6 dist20.4m); 107m2 north candidate rejected as neighbouring house. Hall modelled as documented 8.5x18.3m sub-polygon at NE/east-front portion of merged footprint; subdivision inferred.
Chosen GERS `b05d3e1d-143e-42af-a566-0a7c7c92db95` v2, score 19.6, dist 20.4 m, area 925.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.5263904909091, 45.12828401818182), never the NRHP point [-94.52639312499997, 45.12857180000003].
Frame 8.5×18.3 m at -89.95°, front at +v, centre offset (-8.0, 6.0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 5.5 m / total 7.0 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.85, 0.78, 0.62, 1], roof [0.45, 0.46, 0.48, 1], accent [0.55, 0.3, 0.24, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 75000995 Grand Army of the Republic Hall

Scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 925 m2 hall+museum footprint with inferred subdivision; hall modelled inside it, and flat top reads hollow/open in render
footprintProblem: too-big

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Section 7/photo: cream-brick 28x60 ft fortress hall, central tower, arched door, round window, tall semi-elliptical front windows, corner/side turrets. Model captures tower, disc, plaque band, arched openings and turret rhythm, but turrets are round cylinders rather than the squarer masonry turrets in the photo, side turrets are oversimplified, and no roof/parapet cap closes the block. Cream brick palette is right.

Regression/detail check: Window rhythm regular and documented (2 front, 4 south, 1 north); no invented dormers/chimneys. Silhouette: tower present but turret shape and open flat top weaken fortress reading; GAR/1885 lettering absent (acceptable, plaque present).
