---
nrhp_ref: '74000268'
name: Union Station
state: vermont
county: Windham
city: Brattleboro
address: Jct. of Bridge St. and Boston and Maine RR. tracks
gers_id: a7033e36-79e6-4ace-bcf9-7045249c5604
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Terraced decomposition
  into 1-story west block, 2-story east main and south baggage room, each hipped, with gable entrance
  pavilion/canopy/arched transom/date-stone band, paired double windows and trackside oriel. Still held:
  masses read as large blank hip-roof slabs, entrance pavilion is not legible in render, windows remain
  sparse, and identity is assumptive-nearest.'
lon: -72.55627784285714
lat: 42.85163850714286
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000268
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Terraced decomposition
    into 1-story west block, 2-story east main and south baggage room, each hipped, with gable entrance
    pavilion/canopy/arched transom/date-stone band, paired double windows and trackside oriel. Still held:
    masses read as large blank hip-roof slabs, entrance pavilion is not legible in render, windows remain
    sparse, and identity is assumptive-nearest.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.0
footprint_problem: assumptive nearest 13m; named modern station footprint rejected as later building
sculpt: sculpt.py
anchor:
  lon: -72.55627784285714
  lat: 42.85163850714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001ccea1b19b2352c0cec5dff6046d45405c2a25ba9d2352c0b789496e036d45400f62670a9d2352c03583537a016d4540c26e33709b2352c0bda8ddaf026d4540c3b6eadf9a2352c0dcf5d214016d4540ed0a22f7992352c05e5e25c4016d454046843584992352c0f437a110016d45401d1f2dce982352c04df3339a016d45409ae4ec42982352c0b939950c006d4540005471e3962352c071b5a915016d454035c35785972352c0344f09e3026d45403592a927982352c0520c9068026d45408212b067992352c04a8567f8056d4540a527767e9b2352c0a48ee964046d45401ccea1b19b2352c0cec5dff6046d4540
  bbox:
  - -72.5565019
  - 42.851564
  - -72.5560845
  - 42.8517447
publishable: false
---

# 74000268 — Union Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1915-16 Union Station: rough-cut random stone, slate hip roof, rectangular main block + south baggage room, terraced (1 story west, basement+2 east), gable entrance pavilion with canopy/arch transom/date stone, large double windows, trackside oriel.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen a7033e36 score 27.3, dist 12.7m, area 309m2; evidence ['dist 12.7m']. Rejected neighbours: 0cbc14af (15, 25m), dd380445 (14, 71m). Anchor = footprint ring vertex-mean (-72.55627784285714, 42.85163850714286), never
the NRHP point ([-72.55658522599998, 42.85154048100003]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 13m; named modern station footprint rejected as later building.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 27°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.2, 3.6), (4.6, 6.0)].
3. Materials/refinement: stone texture, wall [0.66, 0.62, 0.56], roof [0.32, 0.34, 0.38];
   eave 6.4 m, roof ridge 9.8 m, overall 9.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.0, HELD): Rectangle 26.8x22.5m is 1.96x the footprint area: main block and south baggage room become one deep hip-roof slab, terraced 1-story-west/2-story-east section lost, gable entrance pavilion with arch transom/date stone in photo 1 replaced by a small slab porch, large double windows become sparse arched slits, stone texture is the main correct cue; assumptive identity.

Fix applied: Footprint decomposed into terraced masses: 1-story west block, 2-story east main block and south baggage room, each hipped; gable entrance pavilion with canopy, arched transom and date-stone band replaces slab porch; large paired double windows; trackside oriel on baggage room.
