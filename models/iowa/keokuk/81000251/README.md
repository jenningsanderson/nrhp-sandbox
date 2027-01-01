---
nrhp_ref: '81000251'
name: Keokuk County Courthouse
state: iowa
county: Keokuk
city: Sigourney
address: Main St.
gers_id: f26e3858-8576-4bd0-96b9-d3125070156d
status: held
footprint_problem: none
held_reason: "independent re-judge mean 3.20 below pass bar / footprint fit 3.5; largest: Central tower still too low/wide: clock stage now present but tall pyramidal spire+finial in NPS north/west photo is compressed to a short wide pyramid; pedimented central pavilions missing and low hip roofs overhang as dark slabs."
lon: -92.20454532
lat: 41.33323903
eave_height_m: 13.0
total_height_m: 24.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000251
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "independent re-judge mean 3.20 below pass bar / footprint fit 3.5; largest: Central tower still too low/wide: clock stage now present but tall pyramidal spire+finial in NPS north/west photo is compressed to a short wide pyramid; pedimented central pavilions missing and low hip roofs overhang as dark slabs."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.20454532
  lat: 41.33323903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d00000064b14d2a1a0d57c07f7676e8aaaa4440e73345251a0d57c0b288bc40a4aa44406441bc09190d57c070c74043a4aa4440cf81e508190d57c0dcf3fc69a3aa4440c5cb2e73150d57c0ee30dc6fa3aa4440902b9a73150d57c023ced435a4aa444002ea1736140d57c0e20c5938a4aa444049c78b3b140d57c020402bd5aaaa444037114768150d57c06101a7d2aaaa4440cbd01d69150d57c00740dcd5abaa44406ab9d859190d57c0cc834fceabaa4440d5f90159190d57c0a9f523eaaaaa444064b14d2a1a0d57c07f7676e8aaaa4440
  bbox:
  - -92.2047348022461
  - 41.33311080932617
  - -92.204345703125
  - 41.333370208740234
publishable: false
---

# 81000251 - Keokuk County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (same-agent review
fix round). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photos. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD** pending independent judge (same-agent second pass mean
3.40, not an independent verdict). Nomination Text+Photos PDFs
digitized, read/viewed (cache-first in iowa nps-cache, paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1909-11 Neoclassical courthouse (Wetherell & Gage), well sited on public square, each facade frontispiece with giant engaged Ionic columns set in antis above first floor, stone exterior, aluminum sash/entrance later. Photo north+west elevations: rusticated first floor, two upper floors behind giant columns, entablature/cornice, low hipped roof, central square clock tower with arched belfry openings, pyramidal spire and finial, pedimented central pavilions. Footprint shows central north/south pavilion projections.

## Match decision / footprintProblem

Footprint 30.4x28.4 m with central N/S projections, point-in-footprint and name match 'Keokuk County Courthouse' score 115. footprintProblem: none. Anchor = footprint ring vertex-mean
(-92.20454532, 41.33323903), unverified; placement never
uses the NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date/emblem ticks, foundation.
5. Fix round after same-agent second-pass review vs photos: Tower corner pilasters.

## Palette / heights

Wall [0.84, 0.79, 0.68, 1], roof [0.36, 0.38, 0.36, 1], accent [0.28, 0.36, 0.42, 1], texture
ashlar. Eave 13.0 m, total 24.3 m (nomination
dimensions where given, else photo proportion).

## Gaps

- Largest discrepancy (same-agent): E/W frontispieces applied without footprint projection; clock/belfry simplified.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, scores above are
  same-agent and must not be read as independent.

## Same-agent second pass (2026-12-31, sculptor - NOT independent)

Scores: massing/roof 3.5, openings/bays 3.0, features
3.5, materials/color 3.5, footprint fit 3.5; mean
3.40. Verdict **HELD** pending independent judge.
footprint_problem: none. Largest discrepancy: E/W frontispieces applied without footprint projection; clock/belfry simplified. Stage-5 fix:
Tower corner pilasters. Regression/detail check: regular windows/bay rhythm retained, no
bowtie/X openings, silhouette details checked against nomination text +
NPS photos. Full text in `JUDGE.md`. Candidate sha256 at README write:
`f814f36c16680a085e5eda188e614f2581199ab86d2956bf6fa3458f2bab96c0`.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf != rounds/stage-5.gltf: candidate == rounds/stage-6.gltf (md5 d69a80e4; stage-5 md5 50465152) - judged the actual candidate (stage 6); render.png was stale (pre-dated candidate) and has been replaced with a fresh render of candidate.gltf. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.0
- openings/bays: 3.0
- features: 3.0
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.20
- verdict: HELD
- footprint_problem: none

Largest discrepancy: Central tower still too low/wide: clock stage now present but tall pyramidal spire+finial in NPS north/west photo is compressed to a short wide pyramid; pedimented central pavilions missing and low hip roofs overhang as dark slabs.

Regression/detail pass: Giant engaged columns, rusticated first floor, regular sash rhythm and tower corner pilasters retained; no irregular openings.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
