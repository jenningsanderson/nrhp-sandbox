---
nrhp_ref: 89001996
name: US Post Office--Nephi Main
state: utah
county: juab
city: Nephi
address: 10 N. Main
gers_id: 1dfc8eeb-80c1-40ce-9b44-deb64cdabf74
overture_version: 2
status: held
lon: -111.83578041666668
lat: 39.708815933333334
eave_height_m: 6.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001996
anchor:
  lon: -111.83578041666668
  lat: 39.708815933333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000025c8adee7df55bc0abb7616fbdda43405a79138d7ff55bc016f88a6ebdda4340c5b93c8c7ff55bc0cc722376b7da434078afffdf7df55bc06132fa76b7da4340430f6be07df55bc0cbe2b496b8da4340a290099d7cf55bc060a28b97b8da43406df0749d7cf55bc0789ca223b9da43404aa764ef7bf55bc0789ca223b9da43401407d0ef7bf55bc064c91ccbbbda4340d22bafa67cf55bc064c91ccbbbda4340d22bafa67cf55bc094331477bcda43405a6842ee7df55bc0ff733d76bcda434025c8adee7df55bc0abb7616fbdda4340
  bbox:
  - -111.8359101
  - 39.7087238
  - -111.8356894
  - 39.7089061
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 89001996 — US Post Office--Nephi Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story cream-brick Nephi Post Office on raised basement, Italian Renaissance, west front 3 sections/3 bays (center projecting, arched entry, coupled round-arch windows in wings), rich sandstone basement/water table/belt/bracketed cornice/coping/quoins, flat tar roof. Photos pp.1-4 viewed.

## Match decision

Named top candidate 'Nephi Post Office', point-in, score 104.3, 292.7 m2. Confident.
Anchor = footprint ring vertex-mean (-111.83578041666668, 39.708815933333334), never the NRHP
point [-111.83577236299999, 39.70883261000006]. Footprint 292.7 m2, dist 0.0 m,
score 104.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Nephi Post Office.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.2 m, total 6.6 m. Parapet 6.2/total 6.6 m from photos; Overture height 6.0 m corroborates.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: center-projecting 3-section west front enlarged with arched entry, coupled round-arch wing windows enlarged, sandstone basement/water table/belt/bracketed cornice/coping/quoins enlarged, cream brick. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 89001996 (juab)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Center-projecting 3-section west front and sandstone trim/cornice/quoins are absent from the flat beige box.
footprintProblem: none

Fix instructions: Project center section with arched entry, coupled round-arch wing windows, sandstone basement/water table/belt/bracketed cornice/coping/quoins, cream brick.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Center-projecting 3-section front is weak and coupled round-arch wing windows render garbled; sandstone cornice/quoins/trim are only faint banding on cream box.
footprintProblem: none
Regression check: Slightly improved vs stage-3 (darker arches, trim bands); arch geometry garbling persists, rhythm regular.
