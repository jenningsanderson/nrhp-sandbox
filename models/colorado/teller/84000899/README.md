---
nrhp_ref: 84000899
name: Midland Terminal Railroad Depot
state: colorado
county: teller
city: Victor
address: 230 N. 4th St.
gers_id: 8ce365a1-1f11-4768-9d9e-2922e975276e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.14053515
lat: 38.71262205
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000899
sculpt: sculpt.py
anchor:
  lon: -105.14053515
  lat: 38.71262205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065f3829900495ac095849f93395b434088e06eff00495ac0d2c26515365b4340baa4c574fc485ac0fda36fd2345b434097b7d90efc485ac0bf65a950385b434065f3829900495ac095849f93395b4340
  bbox:
  - -105.1406859
  - 38.7125495
  - -105.1403844
  - 38.7126946
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000899 — Midland Terminal Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest, footprint oversize. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1895 one-story north-facing red brick depot 28x64ft stone foundation, short tower conical roof finial center north projecting bay three arched windows, arched freight door east of bay identical south, west two arched windows+rectangular door blond brick lintels, rock stone sills rusticated stone foundation band corbelled belt sill pilasters blond brick, east one south three arched windows, hipped roof two brick chimneys corbelled caps wooden brackets wide eaves. Photo 1 viewed conical tower bay, wide hip roof, arched windows/door.

## Match decision

Chosen GERS `8ce365a1-1f11-4768-9d9e-2922e975276e` v2, score 23.9, dist 16.1 m,
area 294 m², sources OpenStreetMap, Microsoft ML Buildings. score23.9 dist16.1m nearest margin7.0, footprint 24.5x12m vs text 19.5x8.5m oversize; assumptive nearest<=25m flagged.
Anchor = footprint ring vertex-mean (-105.14053515, 38.71262205), never the NRHP point
(-105.14085762099995, 38.712532700000054).

## Model / stages / palette / heights

1 one-story hip-roof brick depot within footprint; 2 north bay arched windows freight/rect doors side arched windows; 3 conical tower finial belt band brackets chimneys. Palette red/blond brick.

Heights eave 4.2 m / total 6.8 m: Eave 4.2/total 6.8m hip, tower cone 8.3m photo; Overture 3.73m eave-ish.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 84000899 Midland Terminal Railroad Depot (teller, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 4/2.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Hip roof and conical tower/bay match photo, but arched window/door rhythm on all sides is sparse and blond-brick/stone banding is a single crude strip.
footprintProblem: too-big

Assumptive nearest, footprint oversize vs 28x64ft text, depot inset. Red/blond brick palette plausible. Close but below bar.
