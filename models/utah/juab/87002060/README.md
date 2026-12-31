---
nrhp_ref: 87002060
name: Juab County Jail
state: utah
county: juab
city: Nephi
address: 45 W. Center
gers_id: 78c1c446-0311-4714-94a4-1689afbe55f5
overture_version: 2
status: held
lon: -111.83706495
lat: 39.70834
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002060
anchor:
  lon: -111.83706495
  lat: 39.70834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eac1ee8593f55bc01fb0bcf5abda434014419c8793f55bc0a380a3d3a9da434074aecd6b91f55bc0bbc271cfa9da43404a2f206a91f55bc037f28af1abda4340eac1ee8593f55bc01fb0bcf5abda4340
  bbox:
  - -111.8371295
  - 39.7083072
  - -111.8370004
  - 39.7083728
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 87002060 — Juab County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1892 two-story rectangular brick Juab County Jail, sandstone foundation, metal hip roof, segmental brick arches over windows/doors, corbeled brick bands below eaves, 1915 concrete basement heating plant north with large brick chimney (Prairie geometric cast-concrete top), small barred windows. Photos pp.1-4 viewed (NW corner with chimney, south facade 4 bays).

## Match decision

Top/nearest candidate score 32.6, 7.4 m, 79.3 m2 11.1x7.3 m jail block; next is Daughters of Utah Pioneers Museum/courthouse block, rejected. Accept nearest <=25 m.
Anchor = footprint ring vertex-mean (-111.83706495, 39.70834), never the NRHP
point [-111.83693337699998, 39.70837372700004]. Footprint 79.3 m2, dist 7.4 m,
score 32.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.2 m. Eave 7.0/hip top 9.2, chimney 12.5 m from photos; Overture height 3.97 m ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: heating-plant chimney rebuilt round/tapered (stacked cylinders) with Prairie cast-concrete top at north plant, small barred segmental-arch windows in 4-bay rhythm (narrowed + bars), corbeled eave bands, sandstone foundation, brick tone. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 87002060 (juab)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 4/3/3/2/4 = 3.20
Verdict: HELD
Largest discrepancy: Heating-plant chimney is an oversized square shaft and jail windows are tall decorative arches rather than small barred openings; brick is beige.
footprintProblem: none

Fix instructions: Make chimney round/tapered with Prairie cast-concrete top at north plant, small barred segmental-arch windows in 4-bay rhythm, corbeled eave bands, sandstone foundation, brick tone.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 4/3/3/2/4 = 3.20
Verdict: HELD
Largest discrepancy: Jail massing/hip roof and small barred windows now read and chimney is round/tapered, but chimney is pale/oversized-capped and brick reads beige, corbeled bands invisible.
footprintProblem: none
Regression check: Improved vs stage-3 (square shaft replaced, windows narrowed); no regression.
