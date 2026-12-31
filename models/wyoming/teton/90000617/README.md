---
nrhp_ref: '90000617'
name: String Lake Comfort Station
state: wyoming
county: Teton
city: Moose
address: Off Teton Park Rd. at String Lake
gers_id: 4b1b9b6f-17f3-4b14-ba98-a56ef242c524
status: finished
held_reason: null
footprint_problem: none — candidate named Strong Lake Comfort Station in OSM is a
  name typo for String Lake; identity by place/form convergence, see body
footprint_evidence: candidate 4b1b9b6f 'Strong Lake Comfort Station' (25.2 m from
  NRHP point, 54.3 m2, OSM, name-sim 0.96); scrutinized — see body
lon: -110.730323
lat: 43.7887965
eave_height_m: 2.65
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000617.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000617.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000617
sculpt: sculpt.py
anchor:
  lon: -110.730323
  lat: 43.7887965
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000050000006a2794cfbcae5bc0ed293927f6e44540db0dec42bdae5bc0999537d1f8e44540ecba5c69beae5bc01689096af8e445407bd404f6bdae5bc06a1d0bc0f5e445406a2794cfbcae5bc0ed293927f6e44540
  bbox:
  - -110.7303718
  - 43.7887497
  - -110.7302741
  - 43.7888433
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
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000617 - String Lake Comfort Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256 `c1c2cd0047e0da0808156c4eaa3467d0c353c62da33d1f2a95fdddda18bc737b`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary, never Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photo viewed)

Text+Photos fetched cache-first sequentially 2026-12-31 (no 429); STR-1 front 3/4 looking northeast viewed. Small one-story Rustic log comfort station, steep gabled roof, very high windows for light/privacy, board-and-batten doors, rough-cut millwaste trim, brown-stained log walls, green wood shingles, concrete foundation; 1934-39 NPS standard plan; moved early 1960s to String Lake picnic ground; no outbuildings.

## Match decision / footprintProblem (scrutinized)

Candidate is named 'Strong Lake Comfort Station' — scrutinized as a possible wrong building. It is defensible: 'Strong' is an OSM typo for String Lake (no Strong Lake here), it is the only comfort-station candidate at String Lake, 25.2 m point offset is within NRHP error, and outline 5.84x9.26 m with steep-gable form fits the photo; the unnamed 33.3 m candidate is smaller/secondary. footprintProblem: none (typo noted). Anchor ring vertex-mean, unverified.

## Stages

1 Log block to outline, steep gable. 2 Very high side/gable windows, gable-end doors, steps. 3 Log coursing, saddle-notch corners, millwaste trim, door battens, purlin ends. Render viewed vs STR-1.

## Palette / heights

Brown log, green wood-shingle roof. Eave 2.65 m, ridge 5.35 m estimated from photo pitch.

## Gaps

Single building; interior partitions not modelled.

## Judge reviews

# JUDGE — 90000617 String Lake Comfort Station (stage 3, independent)

Judge did not sculpt this model. Evidence: README/render.png vs cached nomination Text/Photos (Section 7; STR-1 front 3/4 looking northeast). No NPS fetch needed (cache complete); never Overpass.
Candidate == stage-3 verified: sha256 `c1c2cd0047e0da0808156c4eaa3467d0c353c62da33d1f2a95fdddda18bc737b` for both files.

## Identity / footprintProblem
Identity defensible despite OSM name 'Strong Lake Comfort Station': scrutinized as typo for String Lake — only comfort-station candidate at String Lake, 25.2 m point offset within NRHP error, 5.84x9.26 m outline and steep-gable form fit STR-1. footprintProblem **none** (typo noted). Single contributing building, no outbuildings — not partial.

## Scores (pass: mean >=3.5, no category <3, footprint fit >=3)
| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 4.0 | Small one-story log block, steep gable, generous overhangs match photo/standard-plan form |
| Openings/bays | 3.5 | Very high windows for light/privacy correctly placed; exact count (4/side + gable) and doors at both gable ends are plausible but not documented in text/single photo |
| Features | 3.5 | Board-and-batten door, steps, purlin ends, log corners present; millwaste trim subtle/pale |
| Materials/color | 3.5 | Brown-stained log + green wood shingles correct; roof flat/saturated, no shingle texture, trim pale |
| Footprint fit | 3.5 | Outline/form/place converge; name typo and 25 m offset keep it from higher |
| **Mean** | **3.60** | |

## Verdict: PASS (mean >=3.5, no category <3, footprint fit >=3)
Largest stage-5 fixes (optional polish, not required to pass): (1) verify window/door count against Jenny Lake standard-plan twins before adding detail; (2) shingle coursing/texture and darker rough-cut millwaste trim; (3) keep 'Strong' typo flag in index/README so identity scrutiny is not lost.
