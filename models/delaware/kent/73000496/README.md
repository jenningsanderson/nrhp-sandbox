---
nrhp_ref: '73000496'
name: Ruth Mansion House
state: delaware
county: kent
city: Leipsic
address: Main St.
gers_id: ea6c33e0-becf-492e-9f44-00aea9f84e24
overture_version: 2
status: finished
lon: -75.51409346875
lat: 39.24059323125
eave_height_m: 6.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000496
anchor:
  lon: -75.51409346875
  lat: 39.24059323125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007f7dbe77e5e052c0ef82d261cf9e4340ee128bcee8e052c0b43c0feece9e43408fdc3fbbe8e052c07fe7cd97cd9e4340c50c439ae7e052c0d2133bbfcd9e4340d71b107ce7e052c050df32a7cb9e4340351e11f8e8e052c0d9380774cb9e434018a941e2e8e052c03f7a79f0c99e43408f0dee18e8e052c0da6c510bca9e4340e3f43f0ae8e052c0342e1c08c99e434001fa7dffe6e052c0345c2e2cc99e43409cd54c08e7e052c02e0f88c6c99e4340971e4df5e4e052c02d6bac0eca9e434002767f06e5e052c0a453573ecb9e43408b5c2679e4e052c0038aa251cb9e43400e0d3098e4e052c07fb9bb73cd9e4340254c625ae5e052c07986ba59cd9e43407f7dbe77e5e052c0ef82d261cf9e4340
  bbox:
  - -75.5142193
  - 39.24051
  - -75.5139449
  - 39.2407038
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f3804ca2-0170-4b09-a59d-9a4747e89fc5
  judge_agent: 0ecbda97-325c-48ea-8913-30a14f70f219
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000496 — Ruth Mansion House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1 (oval-light door),3 (east front),5 (rear). 'five-bay, two-story-plus-attic Georgian house with an east frontage... Flemish bond... belt course partially obscured by a first-floor porch, covering the three center bays, and a centrally-located second-floor bay window... To the north, a lower two-bay frame wing... with its two-story porch. To the west a brick wing... Several frame additions extend the house to the west'. Photo p.3 screened porch, bay window, end chimneys, north frame wing with two-story porch.

## Match decision

Top candidate accepted: Overture name 'Ruth Mansion', score 51.4, dist 8.6 m, 330.0 m2 complex polygon. Decomposed footprint-faithfully: brick main block (east front u=9.7), screened porch strip to u=12.6, north frame wing along +v/west, rear brick wing SW, south frame addition. Merged additions make exact internal divisions inferred - flagged.
Chosen GERS ea6c33e0-becf-492e-9f44-00aea9f84e24 v2, score 51.4, dist 8.6 m,
area 330.0 m2, Overture height 4.105597496032715, name 'Ruth Mansion',
evidence ['dist 8.6m', "name-sim 0.80 'Ruth Mansion'"]. NRHP point [-75.51389586499994, 39.24049332200008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51409346875, 39.24059323125), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers/portico as documented.

Heights: eave 6.2 m, total 10.4 m. Main eave 6.2 m, ridge 9.6 m, chimneys 10.4 m (2 stories+attic, Photo p.3); north wing eave 5.0/ridge 7.0, rear wing 5.5/7.8. Overture height 4.11 m not used.
Unseen elevations follow the documented bay rhythm; inferred divisions are
labelled in the sculpt.py docstring and match decision above.

Stage 5 (fix round, judge HELD 3.40): north frame wing cut from 17.6 m
4-bay block to lower two-bay wing (u 0..8.6, 2 windows/floor north face,
Sec.7); remaining west merged-footprint area remodelled as low 1-story
frame addition (eave 3.2, ground windows only), wing chimney moved onto
two-bay wing. Related: south gable 2+2 -> single window west of chimney
per floor (2 attic kept); screened-porch posts/head rail added. Render
checked: wing/addition hierarchy reads lower than main, no window
irregularity. Awaiting re-judge.

## Judge reviews

# Judge — 73000496 Ruth Mansion House (Kent, DE)
Separate critical judge (KJ1 retry), did not sculpt. Evidence: README+sculpt.py, cache-K3 nomination Text/Photos (east front, rear, oval-light door viewed), fresh render of candidate.gltf.
Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: North frame wing modelled as a 17.6 m, 4-bay, 2-story block, whereas Section 7 describes a lower two-bay frame wing with two-story porch — merged-footprint decomposition overextends it.
footprintProblem: merged
Identity: confident as Ruth Mansion (Overture name match, 8.6 m, east-front 5-bay block + porch + bay window as photographed), but internal divisions of the 330 m2 merged complex polygon are inferred.
Justification: Massing/roof 3.5 — main 2-story-plus-attic gabled block, screened porch, rear brick wing and additions present, but wing/addition volumes approximate. Openings/bays 3.5 — east 5-bay rhythm, center door, upper bays and bay window correct; south gable given symmetric 2+2 windows vs text's single window west of chimney plus 2 attic windows; north wing bay count wrong (above). Features 3.5 — central 2nd-floor bay window, 3-center-bay porch, belt course, cornice, end chimneys, north two-story porch deck/columns; porch modelled as solid walls with large windows rather than open screening. Materials/color 3.5 — brick main/rear wing vs pale frame wings correct in kind. Footprint fit 3.0 — merged additions polygon, exact splits unverifiable. Regularity fine, no overlapping-window regression; silhouette chimneys/porches plausible. HELD on mean <3.5.

## Re-judge (stage 5, KR2, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Screened east porch remains solid-walled with large window panels rather than open screening, and internal divisions of the merged complex polygon are still inferred.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render (candidate == stage-5) vs stage-3 and Photos p.3: north frame wing cut to a lower two-bay wing (2 windows/floor, eave 5.0 vs main 6.2) with two-story porch, remaining west merged area now a low 1-story frame addition, south gable corrected to single window per floor west of chimney plus 2 attic windows, screened-porch posts/head rail added. No regression: east 5-bay rhythm, central bay window, belt course/cornice and end chimneys unchanged and regular; no overlapping/irregular windows. Massing/roof 3.5 (wing/addition hierarchy now reads correctly, volumes still approximate), openings/bays 4.0, features 3.5, materials/color 3.5 (brick main/rear vs pale frame), footprint fit 3.0 (merged additions polygon). Identity confident: Overture name match 'Ruth Mansion', 8.6 m, form as photographed. Passes exactly at mean 3.50, no category <3.
