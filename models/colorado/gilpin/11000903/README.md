---
nrhp_ref: 11000903
name: Russell Gulch I.O.O.F. Hall No. 47--Wagner and Askew
state: colorado
county: gilpin
city: Russell Gulch
address: 81 Russell Gulch Rd.
gers_id: a0eb6eeb-30d6-4838-9df3-a433dca93e9a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.534897075
lat: 39.780247925
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000903
sculpt: sculpt.py
anchor:
  lon: -105.534897075
  lat: 39.780247925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052a0aa9d3c625ac01861e52bdce34340299dfea23a625ac0b986be60dce3434083fc6ce43a625ac04ba47e28e2e34340e19fadde3c625ac015bfcef2e1e3434052a0aa9d3c625ac01861e52bdce34340
  bbox:
  - -105.5349652
  - 39.7801566
  - -105.5348289
  - 39.7803393
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000903 — Russell Gulch I.O.O.F. Hall No. 47--Wagner and Askew

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only (Photos PDF not digitized).

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1895 two-story masonry two-part commercial block 30x60ft flat roof, red brick south main facade, rubble stone remaining 2ft walls, storefront central recessed entry flanked plate-glass display windows transom band molded cornice brackets cast-iron pilasters, brick course at second-story sills, two sets 2/2 windows flanking centered stone IOOF plaque, corbelled brick cornice, east rear door+window, four brick chimneystacks east two west, west no fenestration, rear rubble stone upper door. Photos PDF not digitized.

## Match decision

Chosen GERS `a0eb6eeb-30d6-4838-9df3-a433dca93e9a` v1, score 90.0, dist 0.0 m,
area 203 m², sources OpenStreetMap. score90 point-in dist0 margin62.6; footprint 19.5x10.4m vs text 18.3x9.1m close.
Anchor = footprint ring vertex-mean (-105.534897075, 39.780247925), never the NRHP point
(-105.53487859099994, 39.78026935400004).

## Model / stages / palette / heights

1 two-story flat-roof block, front south short end; 2 storefront displays/door/transoms, upper paired windows; 3 cornice bands, plaque, chimneys. Palette red brick front (all walls brick approx, stone sides noted gap), grey roof.

Heights eave 7.6 m / total 8.2 m: Eave 7.6/total 8.2m two-story commercial inferred; chimneys 9.0m.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 11000903 Russell Gulch I.O.O.F. Hall No. 47--Wagner and Askew (gilpin, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/3/3/2.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Text-only: flat-roof two-story block, upper paired windows/plaque and chimneys present, but recessed storefront with plate glass/transom/pilasters is one crude opening and rubble-stone side walls are modelled brick.
footprintProblem: none

Footprint point-in, 19.5x10.4 vs 30x60ft text close. Fix storefront and stone sides.
