---
nrhp_ref: 71000053
name: Thornton, Matthew, House
state: new-hampshire
county: rockingham
city: Derry Village
address: 2 Thornton St.
gers_id: 56842804-33d2-4a18-adc1-7ee7cfb36b74
overture_version: 1
status: finished
lon: -71.31251572
lat: 42.89409598
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000053
sculpt: sculpt.py
anchor:
  lon: -71.31251572
  lat: 42.89409598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000046a68d3402d451c0445db57c6e724540666ce866ffd351c0bd9987026c724540bab59613fed351c03e3e213b6f72454048af61e1ffd351c0ccf2d0d2707245402a85e574fed351c0bf38a74874724540188a856bffd351c0e8cbc12275724540dc9c4a0600d451c0ddc71baa737245408ecbb8a901d451c0d68ee21c75724540769d578602d451c0545ada047372454029aa23ec00d451c02b0f779a7172454046a68d3402d451c0445db57c6e724540
  bbox:
  - -71.3126541
  - 42.8939212
  - -71.3123826
  - 42.8941997
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000053 — Thornton, Matthew, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Two-story saltbox frame house, main house almost 36 ft square, five bays wide/two deep, gable roof sloping steeply to rear over one-story lean-to on north rear, two interior chimneys behind ridge, Greek Revival remodel: giant corner pilasters, one-bay one-story portico at center south door, clapboards, louvered shutters, first-story window cornices. One-story service ell about 16x44 ft at right angles from NW rear corner (L-shape). Photo 1968 rear/side: white clapboard, dark shutters, steep rear saltbox slope, two brick chimneys, low 1-story ell with own chimney.

## Match decision

confident: top candidate score 103.7, dist 7.2 m, area 356.7 m2. Footprint is merged/oversize vs text main+ell (~186 m2); model main block + service ell rooted inside SE/NW portions of outline, excess footprint flagged, identity not in doubt.
Chosen GERS `56842804-33d2-4a18-adc1-7ee7cfb36b74` v1, score 103.7, dist 7.2 m, area 356.7 m².
Anchor = footprint ring vertex-mean (-71.312515720, 42.894095980), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at -39°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, portico/steps, pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: main block shrunk from 14.0m to documented almost-36ft square (11.0x11.0m) with tighter 5-bay rhythm, west main elevation fenestrated, first-story window cornices and louvered shutters added, chimneys brick; excess merged-footprint area east/north deliberately unmodeled and still flagged. Awaiting re-judge.

Heights eave 6.0 m / total 8.8 m. Eave 6.0m front/ridge 8.8m/rear lean-to 3.0m from two-story saltbox form + photo; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged in match decision.

## Judge reviews

# Judge review — 71000053 Thornton, Matthew, House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Shrink main block to the documented ~36 ft square and resolve the merged footprint's excess area
footprintProblem: merged
Saltbox profile with steep rear slope over lean-to, 5-bay front, portico, giant front pilasters and 16x44 ft service ell are all present.
Main block is 14.0 m wide vs text almost 36 ft (11 m) square, inflating the front bay spacing.
First-story window cornices and louvered shutters are not differentiated; west main elevation is blank.
White clapboard is right; accent-black chimneys should be brick.
Footprint is merged/oversize (361 m2 vs ~250 m2 modeled); identity is confident but footprint fit cannot pass until excess is explained.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Explain or exclude the merged footprint's excess east/north area; service-ell east face remains blank
footprintProblem: merged
Main block is now the documented almost-36-ft square (11.0x11.0 m) with tighter regular 5-bay rhythm, west elevation fenestrated, first-story cornices, shutters and brick chimneys.
Improvement vs prior mean 3.00; regression check clean — shrinking restored bay regularity, no invented detail.
Identity is confident, but the deliberately unmodeled merged-footprint excess caps footprint fit at 3.
