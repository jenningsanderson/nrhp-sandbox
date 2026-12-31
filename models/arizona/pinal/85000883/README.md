---
nrhp_ref: '85000883'
name: Cruz Trading Post
state: arizona
county: pinal
city: Casa Grande
address: 200 W. Main St.
gers_id: 86d913b4-1329-4b4c-bb09-9535b260ec61
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7557883
lat: 32.87664055
eave_height_m: 3.7
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000883
sculpt: sculpt.py
anchor:
  lon: -111.7557883
  lat: 32.87664055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003afd45755ff05bc0d6f72bae3b704040030c265962f05bc04a41b797347040404d9c81365ef05bc01da1b0d52f704040848da1525bf05bc0a85725ec367040403afd45755ff05bc0d6f72bae3b704040
  bbox:
  - -111.7560027
  - 32.8764598
  - -111.7555739
  - 32.8768213
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000883 — Cruz Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

Cruz Trading Post: stuccoed adobe rectangular, one storey front stepping to two-storey rear addition, Pueblo Revival projecting vigas flat roof stepped parapets, lower arcade full front width rounded openings stepped parapet, infilled smaller entry + glass-block/plywood front window symmetrical, rear upper double-hung windows equally placed, random other openings; lot 25ft on Main x 100.5ft.

## Match decision

Chosen GERS `86d913b4-1329-4b4c-bb09-9535b260ec61` v1, score 90.0, dist 0.0 m,
area 828.9 m², sources OpenStreetMap, USGS Lidar. point-in-footprint score 90 but 829m2 footprint is merged downtown block; narrow 25x100ft trading-post portion modelled within footprint only; identity_held merged.
Anchor = footprint ring vertex-mean (-111.75578830, 32.87664055), never the NRHP point
(-111.75579952299995, 32.87671263400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.36, 0.64, 0.02, 0.98) of footprint extents
   (-14.62, 14.62, -14.27, 14.27) m, u at -124.6°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): vigas rebuilt as projecting dark beam ends under arcade roof and rear parapet at readable scale, stepped parapets as stepped silhouette boxes on arcade and rear block (front+sides) instead of bands, upper/lower side windows restricted to their modelled wall segments; merged footprint unchanged.

Palette WALL [0.91, 0.86, 0.76, 1] texture `stucco` (documented material), ROOF [0.48, 0.4, 0.32, 1],
ACCENT [0.34, 0.27, 0.2, 1]. Heights eave 3.7 m / total 7.5 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 85000883 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: 829 m2 merged downtown-block footprint; modelled 25-27 ft wide portion is plausible but identity/footprint remain merged, and vigas/stepped parapets are token
footprintProblem: merged

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
One-storey front stepping to two-storey rear, full-width lower arcade with three rounded openings, infilled entry/window behind arcade, upper rear windows and stucco Pueblo Revival massing fit documented 25x100 ft lot (model ~27x90 ft). Vigas are tiny dots, stepped parapets only bands. Text PDF not digitized; judged from Photos/inventory + photos.

## Regression / detail check
Regression/detail: arcade arches regular and legible; viga ends too small to read, parapet stepping absent in silhouette.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: 829 m2 merged downtown-block footprint; modelled 25-27 ft wide portion plausible but identity/footprint remain merged
footprintProblem: merged

### Critique
Vigas rebuilt as projecting dark beam ends at readable scale under arcade/rear parapet, stepped parapets as stepped silhouette boxes front+sides, side windows restricted to modelled segments; one-to-two-storey stepping, three rounded arcade openings, infilled entry/window and stucco Pueblo massing fit 25x100 ft lot. Text PDF not digitized.

### Regression / detail check
vs stage-3: viga ends and parapet stepping now legible in silhouette, arcade arches regular, no complexity without evidence.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: 829 m2 merged downtown-block footprint; modelled 25-27 ft wide portion is plausible but identity/footprint remain merged
footprintProblem: merged

Vigas rebuilt as projecting dark beam ends under arcade roof/rear parapet at readable scale and stepped parapets are now stepped silhouette boxes on arcade and rear block; side windows restricted to modelled wall segments. One-storey front stepping to two-storey rear, full-width arcade with three rounded openings and stucco Pueblo Revival massing match inventory/photos (text PDF not digitized).

Regression/detail: arcade arches regular/legible, viga ends and parapet stepping now read in silhouette, no invented chimney/dormer; merged footprint unchanged by design.
