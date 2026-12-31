---
nrhp_ref: '83003365'
name: Huckleberry Mountain Fire Lookout
state: wyoming
county: Teton
city: Teton National Forest
address: Off US 89/287
gers_id: 641e6feb-c1eb-454e-8012-748a4accbd75
status: finished
held_reason: null
footprint_problem: too-big — outline 6.22x5.75 m includes catwalk vs documented walls
  15x17 ft (4.57x5.18 m); walls inset, catwalk modelled to outline
footprint_evidence: named candidate 641e6feb 'Huckleberry Mountain Fire Lookout' (31.6
  m from NRHP point, 36.1 m2, OSM, name-sim 1.00)
lon: -110.5978109
lat: 44.0827501
eave_height_m: 5.0
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003365
sculpt: sculpt.py
anchor:
  lon: -110.5978109
  lat: 44.0827501
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000005000000fc5ef9e241a65bc011740f64980a46405b1cdf2843a65bc0e2ef726c980a4640a2f9522e43a65bc08fc93db8960a4640433c6de841a65bc0bf4ddaaf960a4640fc5ef9e241a65bc011740f64980a4640
  bbox:
  - -110.5978504
  - 44.0827236
  - -110.5977714
  - 44.0827766
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003365 - Huckleberry Mountain Fire Lookout

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256 `9c67a2a0a7688bde46ae1e91991ad6c3d5acc55338f612e5229c130cd18f7c93`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary, never Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Description read; photos viewed)

Text+Photos fetched cache-first sequentially 2026-12-31 to shared Wyoming NPS cache (no 429); Description read, photos viewed (north, northwest, southwest, south, interior observation room). 15x17 ft, 20 ft high two-story log structure (1938 USFS/CCC): first-floor storage entered west through board-and-batten door, no windows; upper observation room reached by exterior log stair at NE corner, entered east through wooden door with windows; 1/1 double-hung/fixed windows in all four walls with hinged wood shutters; wood-shingled pyramid roof. Photos show railed catwalk deck on posts around upper story.

## Match decision / footprintProblem

Named exact candidate; outline larger than documented walls because it includes the catwalk — walls inset to documented size, catwalk deck to outline. footprintProblem: too-big (catwalk included). Anchor ring vertex-mean, unverified.

## Stages

1 Lower log story, catwalk deck/posts, upper story, pyramid roof, chimney. 2 Catwalk rails, glazed walls all sides, west storage door, east upper door, NE exterior stair. 3 Log coursing, saddle-notch corners, shutters, door battens. Render viewed vs photos: two-story glazed lookout with catwalk reads correctly.

## Palette / heights

Brown log walls, dark wood-shingle pyramid, dark glass. Eave 5.0 m, total 6.1 m = documented 20 ft.

## Gaps

Single building; interior not modelled. Shutter count abstracted.

## Judge reviews

# JUDGE — 83003365 Huckleberry Mountain Fire Lookout (stage 3, independent)

Judge did not sculpt this model. Evidence: README/render.png vs cached nomination Text/Photos (Description + photo sheet: north/northwest/southwest/south/interior). No NPS fetch needed (cache complete); never Overpass.
Candidate == stage-3 verified: sha256 `9c67a2a0a7688bde46ae1e91991ad6c3d5acc55338f612e5229c130cd18f7c93` for both `candidate.gltf` and `rounds/stage-3.gltf`.

## Identity / footprintProblem
Identity firm: exact-named candidate. footprintProblem **too-big** accepted as documented: outline 6.22x5.75 m includes catwalk vs 15x17 ft (4.57x5.18 m) walls; walls inset and catwalk to outline is the right treatment, anchor unverified. Single building, no partial-resource issue.

## Scores (pass: mean >=3.5, no category <3, footprint fit >=3)
| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 3.5 | Two-story 20 ft form, shallow pyramid roof and catwalk read correctly; upper story too glassy/tall-looking vs log-walled shuttered photos |
| Openings/bays | 3.0 | Glazing all four sides, west storage door, east upper door present; 1/1 sash/shutters overwhelmed by full-height dark glass and pale mullion grid (200+ panes not legible as such) |
| Features | 3.0 | Catwalk/rails/stair/chimney present, but posts too numerous, thin and pale vs few log posts; NE log stair barely legible; chimney fat/dark vs thin pipe in photos |
| Materials/color | 3.0 | Brown log + dark shingle broadly right; trim/posts/deck far too pale, glass too blue-black, door too dark |
| Footprint fit | 3.5 | Documented walls inset in catwalk outline; residual too-big outline honestly flagged |
| **Mean** | **3.20** | |

## Verdict: HELD (below pass bar; ship with quality noted)
Largest stage-5 fixes: (1) rebuild upper walls as log with discrete 1/1 windows + hinged wood shutters, reducing glass area/height and pale trim; (2) fewer, thicker, darker log catwalk posts and a clearly readable NE exterior log stair with rails; (3) thin stovepipe chimney and darken deck/trim/door to weathered wood.

## Re-judge — stage 5 (independent critical, 2026-12-31)

Judge did not sculpt. Read SKILL.md, README, prior JUDGE above, cached
nomination text/photos, render.png. Candidate == rounds/stage-5.gltf
verified sha256 `e81ade522c7454595bce1fa7a8cf828a3a32dc372ae7d24cb207f3266f7dcb55`.
footprintProblem **too-big** (catwalk outline 6.22x5.75 m vs documented
15x17 ft walls): walls inset, catwalk to outline — correct treatment,
anchor unverified. Single building, no partial issue.

| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 4.0 | Two-story 20 ft log lookout, shallow wood-shingle pyramid, railed catwalk on posts all read vs photos |
| Openings/bays | 3.5 | Discrete upper windows all sides + east upper door; glazing reduced as directed, but panes read 2x2 not 1/1 and hinged shutters merge into dark log wall |
| Features | 3.5 | Fewer/thicker dark catwalk posts, thin stovepipe, NE exterior stair now legible; stair treads/stringers chunky, handrail weak, post foot pads not in photos |
| Materials/color | 3.5 | Weathered brown log/deck/rails and dark shingle improved; window frames still pale, east door panel pale |
| Footprint fit | 3.5 | Documented walls inset in too-big catwalk outline, honestly flagged |
| **Mean** | **3.60** | |

**Verdict: PASS** (mean >=3.5, no category <3, footprint >=3), too-big
flag retained. Regression/detail note: stage-5 glass reduction trades
against the documented 200+ panes / near-continuous observation band
(interior photos) — acceptable shuttered-exterior reading, but do not
reduce further; next round only for 1/1 sash legibility and shutter
contrast. Ship with quality noted.
