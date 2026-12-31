---
nrhp_ref: '86002632'
name: Price, W. Y., House
state: arizona
county: pinal
city: Florence
address: 1612 Willow St.
gers_id: cf728434-3f34-4372-954b-2385d689b7e5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3897033
lat: 33.0300065
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002632.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002632.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002632
sculpt: sculpt.py
anchor:
  lon: -111.3897033
  lat: 33.0300065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009047156af2d85bc08be07f2bd9834040372dc25ef2d85bc07596b43dd5834040c70a2362efd85bc0bd8a3155d58340402025766defd85bc06794d343d98340409047156af2d85bc08be07f2bd9834040
  bbox:
  - -111.3897958
  - 33.0299451
  - -111.3896108
  - 33.0300679
publishable: false
footprint_problem: merged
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

# 86002632 — Price, W. Y., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1910-1912 Queen Anne/Neo-Colonial house, inventory form in Photos PDF (Text not digitized): 1 story, 30x30 ft, brick, hip roof metal sheathing, box cornice, fixed wood sash, central entry, veranda with four turned wood columns, stone foundation, rear addition 1960s. Photo: white-painted brick, broad hip roof, full veranda, two small chimneys.

## Match decision

Chosen GERS `cf728434-3f34-4372-954b-2385d689b7e5` v4, score 38.7, dist 1.3 m,
area 226 m², sources Microsoft ML Buildings, margin 18.1 over next
candidate (score 20.6, 67 m²).
awaiting judge; footprint 226m2 vs 30x30ft (84m2) - veranda/rear addition/ML merged, footprintProblem likely merged/too-big. Anchor = footprint ring vertex-mean (-111.3897033, 33.0300065), never the NRHP point
(-111.38959718799998, 33.029983354000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 1.1°,
   modelled extent 17.0×13.2 m, front +v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.9, 0.85, 0.76, 1] / roof [0.6, 0.62, 0.6, 1] / accent [0.32, 0.36, 0.34, 1], texture brick,
from the documented materials above (not generic tan). Heights eave 3.8 m /
total 6.4 m from nomination form, photo proportion and Overture height
5.1447367668151855. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank merged 226 m2 outline to documented 30x30 ft house, white-painted brick, four-column veranda, dense fixed sash, two chimneys. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 86002632 Price, W. Y., House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 226 m2 footprint (veranda/rear addition/ML merged) modelled whole vs 30x30 ft (84 m2) house, so hip roof and walls are far overscaled
footprintProblem: merged

## Critique
Broad hip metal roof, veranda and two chimneys match the photo in kind, but extent 17.0x13.2 m, sparse fixed-sash openings, barely legible turned-column veranda and tan walls (photo: white-painted brick) keep it from reading as the documented house. Match itself is strong (38.7, 1.3 m).

## Regression / detail check
Windows too few for wall area; silhouette hip+chimneys correct, veranda columns token, no dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: 226 m2 merged footprint (veranda/rear addition) vs 30x30 ft (84 m2) house caps fit; four-turned-column veranda reads mainly as a side slab, columns not legible on front
footprintProblem: merged

### Critique
Stage-5 documented-size square house, broad hip metal roof, denser fixed sash, two chimneys and white-painted-brick palette match photo in kind. Central entry/veranda composition still weak in render. Match itself strong (38.7, 1.3 m), footprint size is not.

### Regression / detail check
Regression/detail: shrink and denser openings improve stage-3, chimneys/veranda retained, no unevidenced complexity. One chimney token-sized; no black bands/detached dormers.
