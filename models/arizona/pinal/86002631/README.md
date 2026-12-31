---
nrhp_ref: '86002631'
name: Lorona, Andronico, Second House
state: arizona
county: pinal
city: Florence
address: 704 Silver St.
gers_id: 34f56dec-ab0f-4fcb-88ea-969ef82d3627
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3812661
lat: 33.0347669
eave_height_m: 3.4
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002631
sculpt: sculpt.py
anchor:
  lon: -111.3812661
  lat: 33.0347669
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000006fcd0bb67d85bc07379bd4571844040676902a065d85bc0e4bed53a71844040614d0a9865d85bc0b242363575844040cb3f44b467d85bc0d6bcf4407584404006fcd0bb67d85bc07379bd4571844040
  bbox:
  - -111.3813314
  - 33.0347055
  - -111.3812008
  - 33.0348283
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002631 — Lorona, Andronico, Second House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

c.1880 Sonoran house transformed to Early Transitional, inventory form in Photos PDF (Text not digitized): 1 story, width 32 ft, adobe with stucco, first section original mud roof under corrugated metal sheathing, 6/6 wood double-hung windows with splayed lintels, central solid wood door, no porch; built in three stages. Photo: plain stucco walls, very low pitched metal roof, regular door/window rhythm, no chimney visible.

## Match decision

Chosen GERS `34f56dec-ab0f-4fcb-88ea-969ef82d3627` v4, score 36.1, dist 3.9 m,
area 161 m², sources Microsoft ML Buildings, margin 9.6 over next
candidate (score 26.5, 142 m²).
awaiting judge. Anchor = footprint ring vertex-mean (-111.3812661, 33.0347669), never the NRHP point
(-111.38137250199998, 33.034789560000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 89.3°,
   modelled extent 13.4×12.0 m, front +v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.84, 0.74, 0.6, 1] / roof [0.66, 0.68, 0.68, 1] / accent [0.36, 0.28, 0.2, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.4 m /
total 4.7 m from nomination form, photo proportion and Overture height
3.99741268157959. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): lowered roof to very low-pitched long-ridge hip (total 4.7->4.2 m), splayed lintels over front openings, dense regular 6/6 windows all walls, small flue. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 86002631 Lorona, Andronico, Second House

Independent judge (did not sculpt this model). Evidence: inventory form + photo in Photos PDF (Text PDF not digitized stub) from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: roof modelled as a steep pyramid/hip whereas photo/inventory show a very low-pitched corrugated-metal roof over the Sonoran adobe block
footprintProblem: none

## Critique
Plain stucco adobe walls, no porch, regular 6/6 window rhythm and central door match the Sonoran form; footprint 161 m2 at 3.9 m with margin 9.6 is plausible for the three-stage 32 ft-wide house. Roof pitch is the main silhouette error, splayed lintels not legible, small flue in photo absent, openings sparse on side walls.

## Regression / detail check
Windows regular; silhouette roof too steep/pointed, no porch/chimney/signage invention beyond missing flue.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: roof still reads as a steep pyramid/hip rather than the very low-pitched corrugated-metal roof over the Sonoran adobe block; splayed lintels and small flue not legible
footprintProblem: none

### Critique
Plain stucco adobe walls, no porch, central door and denser regular 6/6 windows match inventory/photo; stucco/metal palette apt. Footprint 161 m2 at 3.9 m, margin 9.6, plausible for three-stage 32 ft-wide house. Roof pitch/silhouette keeps massing below pass quality.

### Regression / detail check
Regression/detail: roof lowered and windows densified vs stage-3, no evidenced deletion or unevidenced complexity. Windows vary/bowtie in painter render; no chimney/dormer/signage invention beyond evidenced flue.
