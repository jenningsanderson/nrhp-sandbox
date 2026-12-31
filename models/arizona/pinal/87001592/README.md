---
nrhp_ref: '87001592'
name: Avenenti, Encarnacion, House
state: arizona
county: pinal
city: Florence
address: 203 Butte St.
gers_id: a7ab84cf-0547-4939-9227-4e608ce1f00c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3858577
lat: 33.0309094
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001592
sculpt: sculpt.py
anchor:
  lon: -111.3858577
  lat: 33.0309094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b0822914b3d85bc0586a6226f68340403f3d111fb3d85bc02aaa7ea5f3834040c3b1d3b4b0d85bc03cb94b87f383404034f7eba9b0d85bc06a792f08f6834040b0822914b3d85bc0586a6226f6834040
  bbox:
  - -111.3859327
  - 33.0308694
  - -111.3857827
  - 33.0309494
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 87001592 — Avenenti, Encarnacion, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1894 Sonoran/Early Transitional house, inventory form in Photos PDF + Section 7: 1 story, 40x36 ft, adobe stucco, pyramid roof rolled asphalt, exposed rafters, rare ridge vent incorporated in hip roof, wood windows, off-center wood-panel entry, concrete veranda slab uncovered. Photo: steep pyramid roof with ridge vent and chimney, plain stucco walls.

## Match decision

Chosen GERS `a7ab84cf-0547-4939-9227-4e608ce1f00c` v4, score 25.6, dist 14.4 m,
area 116 m², sources Microsoft ML Buildings, margin 2.4 over next
candidate (score 23.2, 146 m²).
awaiting judge; identity_held - score 25.6, nearest 14.4m, margin only 2.4 over neighbours, assumptive match by size (116m2 vs 134m2 inventory). Anchor = footprint ring vertex-mean (-111.3858577, 33.0309094), never the NRHP point
(-111.38585402499996, 33.03107744700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -1.7°,
   modelled extent 13.8×8.4 m, front +v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.86, 0.78, 0.64, 1] / roof [0.42, 0.4, 0.4, 1] / accent [0.38, 0.3, 0.22, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.4 m /
total 5.9 m from nomination form, photo proportion and Overture height
3.4188172817230225. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): remodelled as documented near-square 40x36 ft pyramid-roof house with ridge vent, dense regular windows, veranda slab; identity_held retained. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 87001592 Avenenti, Encarnacion, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: identity_held assumptive match (score 25.6, 14.4 m, margin 2.4) and modelled 13.8x8.4 m rectangle vs near-square 40x36 ft pyramid-roof house
footprintProblem: wrong-building

## Critique
Pyramid/hip roof, ridge vent, chimney, plain stucco and off-center entry are present and palette apt, matching the rare ridge-vent form in photos. But plan proportions are elongated, openings sparse, concrete veranda slab barely reads, and neighbouring candidates are nearly as good, so footprint fit cannot pass.

## Regression / detail check
Windows sparse; silhouette pyramid+vent+chimney correct in kind, no dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held assumptive match (score 25.6, 14.4 m, margin 2.4) caps footprint fit despite stage-5 near-square 40x36 ft pyramid-roof form
footprintProblem: wrong-building

### Critique
Pyramid roof, ridge vent, chimney, plain stucco, off-centre entry, denser windows and veranda slab now match the rare ridge-vent house in photos; palette apt. Neighbouring candidates nearly as good, so identity cannot pass.

### Regression / detail check
Regression/detail: elongated stage-3 plan corrected, vent/chimney retained, openings regularised, no unevidenced complexity. Windows bowtie in painter render; no black bands/detached dormer.
