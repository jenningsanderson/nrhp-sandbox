---
nrhp_ref: '100000560'
name: Hailey Methodist Episcopal Church
state: idaho
county: blaine
city: Hailey
address: 200 2nd ve., S.
gers_id: 206bb484-f1d3-4f79-88ac-8e3a3584c658
overture_version: 4
status: finished
held_reason: null
lon: -114.31181678571429
lat: 43.519607535714286
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000560
sculpt: sculpt.py
anchor:
  lon: -114.31181678571429
  lat: 43.519607535714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000480be1e2f2935cc0e5d6ff9485c24540fb6d991df3935cc0214bd52c86c2454046555dd1f7935cc02876d95482c24540e794db51f7935cc08293c89981c24540e04735ecf7935cc0b8921d1b81c2454087d1bd98f7935cc077bd344580c24540db45e22ff7935cc0c412c59a80c245406a7693cef6935cc0830fcaa07fc2454018c627aef4935cc0d030105f81c24540366ca521f4935cc03ca583f57fc2454019bb8e82f1935cc00bd3f71a82c2454078c02b38f2935cc0b72a89ec83c245401900aab8f1935cc063b6645584c24540018d2d5ff2935cc0e560360186c24540480be1e2f2935cc0e5d6ff9485c24540
  bbox:
  - -114.312007
  - 43.5195199
  - -114.3116156
  - 43.5197197
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 100000560 — Hailey Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Carpenter Gothic one-story frame church, original 28.5x50.25ft, 17ft to eaves, steep ribbed-metal gable roof, outset 8'11" square belfry tower half-inset in facade rising near gable apex with shingled flared section, open bell tower, ogee steeple and short metal spire, lancet windows flanking double entry, circular louvered vent in gable, drop siding, rear/south-ell additions blending in. Photos in Text PDF: front entry detail, interiors. Photos PDF is placeholder.

## Match decision

Point-in-footprint score 90 area 383m2 including rear additions; historic nave modelled at documented scale inset, additions demoted lower. Merged-footprint flag.
Confidence: high. Candidate score 90.0, dist 0.0m,
area 382.7m2, Overture height 4.8513336181640625.
Anchor = footprint ring vertex-mean (-114.31181678571429, 43.519607535714286), never the NRHP point
(-114.31175879299997, 43.51960449400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 5.2 m / total 8.8 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.9, 0.85, 1], roof [0.45, 0.43, 0.4, 1], accent [0.25, 0.25, 0.28, 1], texture clapboard.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Steeple height corrected to documented total 8.8 m (tower 6.15 m, flared section, ogee cone and spire capped at 8.8 m; main ridge 7.6 m); lancet rhythm densified both sides and flanking entry, circular gable vent enlarged, belfry lancets on three faces; rear/south additions lightened to trim (no dark accent masses), plain dark glass with wall baseColorFactor. Openings offset from model/addition centres, not merged-envelope centroid.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 100000560 Hailey Methodist Episcopal Church

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.4

## Verdict
FAIL

## Largest discrepancy
Belfry/ogee steeple is exaggerated (model height 11.3 m vs stated total 8.8 m), lancets are sparse, circular gable vent weak, and rear/south additions render as dark accent masses.

## footprintProblem
true — Merged footprint incl. additions (383 m2); footprint capped at 3. Point-in-footprint identity sound.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 3
- mean: 3.5

## Verdict
PASS

## Largest discrepancy
Steeple corrected to 8.8 m, lancets densified and additions lightened vs stage-3 with no regression; belfry/ogee now reads small against the dominant main roof and circular vent is weak.

## footprintProblem
true — Merged footprint incl. additions (383 m2); footprint capped at 3. Point-in-footprint identity sound.
