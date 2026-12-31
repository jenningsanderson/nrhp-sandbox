---
nrhp_ref: '89000329'
name: Spori, Jacob, Building
state: idaho
county: madison
city: Rexburg
address: 100 E. 2nd South
gers_id: a4a812b9-3ac0-46a8-9a94-bfb31b6530ef
overture_version: 2
status: held
lon: -111.782446843
lat: 43.82084693
eave_height_m: 11.4
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000329
sculpt: sculpt.py
anchor:
  lon: -111.782446843
  lat: 43.82084693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001800000083609f4a17f25bc031b0332a15e94540addf4c4c17f25bc0fda8e1b611e94540addf4c4c17f25bc003c875f810e945401820764b17f25bc00ae7093a10e94540c4211b4817f25bc02fe301c00ce9454049f2012615f25bc017a133c40ce945407e92962515f25bc059aa66310ce94540374591ff13f25bc018e9ea330ce9454073edb02e13f25bc0416898350ce9454020add62e12f25bc0416898350ce94540c206fafa10f25bc018e9ea330ce94540f7a68efa10f25bc04d58d1d50ce945406f6d97ec0ef25bc0f95976d20ce94540f2ef8ee70ef25bc02578431a15e9454003b16ce610f25bc0e3b6c71c15e94540395101e610f25bc084c2fb0516e945401a7ad51412f25bc0ad41a90716e945401a7ad51412f25bc0e9595a5716e9454008686cf912f25bc07d19315816e9454079ef03eb13f25bc012d9075916e94540434f6feb13f25bc01882d20616e945409cf05c2915f25bc0ad41a90716e945406650c82915f25bc07271af2715e9454083609f4a17f25bc031b0332a15e94540
  bbox:
  - -111.782672
  - 43.8206846
  - -111.7821597
  - 43.8209945
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000329 — Spori, Jacob, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story hip-roof grey rhyolite stone academic building, massive rectangle, sandstone string courses, narrow square-headed windows, central projecting entrance, detached stone columns, projecting cornice, second-story recessed porch balustrade four columns, third-story round-headed pair, checkered panel, pedimented gable bracketed cornice, hipped dormers all sides. Photo looking south, front north.

## Match decision

Name identity a4a812b9 'Jacob Spori Building' name-sim0.70 area1268.9m2 h10.9 dist109.3m point displaced; rejected nearest Riviera Apartments named 253.8m2 dist9.3m, other named campus buildings. Chosen GERS `a4a812b9-3ac0-46a8-9a94-bfb31b6530ef` v2, score 17.5,
dist 109.3 m, area 1268.9 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.782446843, 43.820846930), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.15×34.26 m block on footprint axes (u at 0.0°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 11.4 m / total 15.2 m from nomination form and
photo proportion. Palette wall [0.58, 0.55, 0.5, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture ashlar. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: documented 125x67 ft (38.1x20.4 m) block instead of filling the 41x34 m envelope; central projecting entrance enlarged to photo scale — detached stone columns, entablature, second-storey recessed porch with balustrade and four columns, checkered panel, third-storey round-headed pair, bracketed pediment cornice; narrow square-headed sash in regular rhythm, string/sill courses, projecting cornice brackets, larger dormers all sides. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Orientation fixed/clarified: enlarged entrance pavilion centred on the long (38.1 m) north front, block centred in envelope depth; detached columns, porch balustrade, checkered panel retained; dark square-headed sash; side/rear bays reduced so long front reads first. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 89000329 Spori, Jacob, Building (madison, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Central projecting entrance with recessed second-story porch, columns, checkered panel and pedimented gable is miniaturized at the far end under an oversized shallow hip roof
footprintProblem: none

Photo: three-story grey rhyolite block, sandstone string courses, narrow square-headed windows, hipped dormers, prominent central entrance/porch. Model has regular three-story rhythm, dormers and name-identity footprint (1,269 m2), but windows sparse/star-mullioned and entrance features undersized. Fix: enlarge entrance pavilion/porch/columns, square-headed sash, stronger string courses/cornice.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Central projecting entrance/porch is displaced to the short end instead of centre of long front (orientation regression); dormers/string courses otherwise regular
footprintProblem: none

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Entrance pavilion now centred on long front with dormers/string courses, but block and hip roof oversize and pavilion miniaturised vs photo
footprintProblem: none
