---
nrhp_ref: '73000505'
name: Thomas Sutton House
state: delaware
county: kent
city: Woodland Beach
address: DE 79, with Woodland Beach Wildlife Area
gers_id: 9e1ae216-1d31-43ba-b4fa-8e435e783d19
overture_version: 1
status: finished
lon: -75.50595804
lat: 39.3254234
eave_height_m: 6.2
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000505
anchor:
  lon: -75.50595804
  lat: 39.3254234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075fb517960e052c003475dc6a8a94340fda4daa763e052c00fe1a991a7a94340a42e635463e052c0b1266085a5a94340e7e4452660e052c03a4ceabaa6a9434075fb517960e052c003475dc6a8a94340
  bbox:
  - -75.5060825
  - 39.3253638
  - -75.5058685
  - 39.3254631
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 9ffab8f3-0e47-4b08-8db4-4a46711429eb
  judge_agent: 0ecbda97-325c-48ea-8913-30a14f70f219
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000505 — Thomas Sutton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (awaiting independent judge).

## Evidence

NPS Text Sec.7 + 1 Photo viewed. Quote: 'two-story brick house, constructed on a single pile, hall and parlor plan. The stuccoed north frontage features a belt course and a simple box cornice. The facade is composed of three bays. The center entry is surmounted by a rectangular light, but the center bay receives no fenestration on the second floor'; 'To the west is a lower two-story wing... two bays on the first floor, but receives only one window on the second'; completely stuccoed except rear five-course common-bond brick, segmental arches, rear similar to north, rear door to kitchen in west wing. Photo: white stucco main block right with gable roof + end chimneys, lower west wing left, screened porch across wing front.

Match decision: Top candidate chosen: Overture name 'Thomas Sutton House', score 38.8, dist 17.0 m, area 123.1 m2, clean 17.2x7.1 m rectangle. Footprint includes screened porch strip in front of west wing (wing front wall recessed in model, porch fills footprint edge); main/wing split inferred from photo proportions. Identity confident by name+form.

Chosen GERS 9e1ae216-1d31-43ba-b4fa-8e435e783d19 v1, score 38.8, dist 17.0 m, area 123.1 m2,
Overture height None, sources ['OpenStreetMap'], name 'Thomas Sutton House',
evidence ['dist 17.0m', "name-sim 0.63 'Thomas Sutton House'"]. NRHP point [-75.50569907399995, 39.32532295200008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.50595804, 39.3254234), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/portico as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.3 m. Main eave 6.2 m / ridge 8.8 m, wing eave 5.0/ridge 7.0 m from Photo proportions (two-story + lower wing); no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

# Judge — 73000505 Thomas Sutton House (Kent, DE)
Separate critical judge (KJ1 retry), did not sculpt. Evidence: README+sculpt.py, cache-K4 nomination Text/Photo (north front viewed), fresh render of candidate.gltf.
Final scores: 4.0/4.0/4.0/3.5/3.5 = 3.80
Verdict: PASS
Largest discrepancy: Rear wall modelled in white stucco like the rest, whereas Section 7 says the rear is five-course common-bond brick (only elevation not stuccoed).
footprintProblem: none
Identity: confident — Overture name 'Thomas Sutton House', clean 17.2x7.1 m rectangle, main-east/lower-west-wing/screened-porch form matches photo and text.
Justification: Massing/roof 4.0 — 2-story single-pile main + lower 2-story west wing, both gabled, correct height step. Openings/bays 4.0 — north 3-bay main with center entry, rectangular transom light and deliberately blank center 2nd-floor bay; wing 2 bays below / 1 window above, all per text, regular rhythm. Features 4.0 — belt course, box cornice, screened porch across wing front filling footprint strip, end chimneys and wing stack, entry steps. Materials/color 3.5 — white stucco correct for front/ends; rear brick not differentiated (above). Footprint fit 3.5 — rectangle includes porch strip and main/wing split is photo-inferred, but overall extent matches footprint. No regression; silhouette (stepped roofs, three stacks, porch) matches photo.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
