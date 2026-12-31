---
nrhp_ref: '73000504'
name: Ivy Dale Farm
state: delaware
county: kent
city: Smyrna
address: S of Smyrna off DE 9
gers_id: 5565eacf-8ddd-4fb7-8c4e-e370389796c9
overture_version: 2
status: held
lon: -75.5794623
lat: 39.286866338461536
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000504
anchor:
  lon: -75.5794623
  lat: 39.286866338461536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009070b5a915e552c094957032bba44340ab60af0b1ae552c0b416b02eb8a44340e8397d9818e552c0aaa8b008b4a4434054104dea15e552c0dee34c13b6a443403656629e15e552c06252d735b5a44340b491eba614e552c026aab706b6a443401f8a5d3615e552c090e4a892b7a443406753646314e552c0909cf122b8a443403742f5c514e552c018946934b9a4434013ae916e15e552c0965929a9b8a44340e98a08b515e552c0cbc80f4bb9a44340c66f0a2b15e552c065170caeb9a443409070b5a915e552c094957032bba44340
  bbox:
  - -75.5797147
  - 39.2867442
  - -75.5793694
  - 39.2869628
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 9ffab8f3-0e47-4b08-8db4-4a46711429eb
  judge_agent: 37271ca0-058a-44fd-9c37-490fed14bead
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000504 — Ivy Dale Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (awaiting independent judge).

## Evidence

NPS Text Sec.7 + Photos (3 views: west, northwest, front from southwest) viewed. Quote: 'the southwest frontage grew to five bays; a center hall now serves flanking rooms; and a rear wing has joined the kitchen to the main house block'; 'frame porch covering the center three bays, and a scrolled, bracketed cornice. Three dormers pierce the roof'; southwest facade seven-course common-bond brick veneer; rear wing to northeast at cross axis with hall/dining/kitchen. Photos: 2.5-story brick main block, screened porch center front, shuttered sash, 3 dormers, stuccoed gable end with stepped chimney, slate/metal gable roofs, tall brick chimneys.

Match decision: Top candidate chosen: exact Overture name 'Ivy Dale Farm', score 54.1, dist 10.9 m, area 393.0 m2. FOOTPRINT PROBLEM (merged): outline is a near-solid 15.9x25 m block plus NE/E lobes (393 m2) far larger than any single house volume - ML/OSM merge of main block + rear wing + kitchen lobe + porch/yard. Model places main block at SW end, rear wing along NW side to the NE stucco gable, kitchen/service lobes in the E/NE protrusions, leaving the merged middle empty rather than inventing volume; footprint fit will score low honestly. Identity confident by exact name.

Chosen GERS 5565eacf-8ddd-4fb7-8c4e-e370389796c9 v2, score 54.1, dist 10.9 m, area 393.0 m2,
Overture height 4.549678325653076, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Ivy Dale Farm',
evidence ['dist 10.9m', "name-sim 1.00 'Ivy Dale Farm'"]. NRHP point [-75.57928586399998, 39.28695315500005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5794623, 39.286866338461536), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/portico as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.2 m. Main eave 6.4 m / ridge 9.6 m, chimneys 10.2 m from Photos proportions (2.5 stories + dormers); Overture height 4.55 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Stage 5 fix (judge KJ5 HELD 3.0/3.5/3.5/3.5/2.0=3.1)
Largest discrepancy addressed: removed invented kitchen lobe, NE service block, low link, their openings/chimney/plinths; only documented five-bay main block + cross-axis rear wing remain, merged E/NE footprint left empty (footprint fit stays honestly low). Related: dark shutters added to SW front bays (photos), rear-wing gable ends now stucco/trim material. Regression check: front bay rhythm unchanged/regular, silhouette now compact L-plan matching photos, no new complexity. Rendered candidate.gltf and viewed: compact main+wing, porch/dormers/chimneys intact. rounds/stage-5.gltf = candidate.

## Judge reviews

# Judge KJ5 — 73000504 Ivy Dale Farm
Final scores: 3.0/3.5/3.5/3.5/2.0 = 3.1
Verdict: HELD
Largest discrepancy: Invented kitchen/NE service lobes and low link sprawl across the merged footprint, far beyond the documented main block plus cross-axis rear wing.
footprintProblem: merged
Justification: Massing/roof 3.0 — five-bay 2.5-storey main block, three dormers and rear wing are recognisable, but extra E/NE blocks create a compound the photos do not show. Openings/bays 3.5 — five-bay SW front, centre door and regular sash rhythm correct; shutters missing. Features 3.5 — screened centre porch, bracketed cornice, dormers and stepped stucco-gable chimney captured. Materials/color 3.5 — brick veneer plausible; stucco gable only partly distinguished. Footprint fit 2.0 — 393 m2 merged outline is honestly not filled as one volume, yet the placed lobes still root invented volume in ML/OSM merge artefacts. Regularity/silhouette: facade bays regular; overall silhouette too sprawling/low compared with compact house in photos.
Identity: Confident — exact Overture name 'Ivy Dale Farm' — but footprint is a merged complex outline, so placement of subsidiary volumes is unsure.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: 393 m2 merged footprint's E/NE lobes remain unbuilt and unexplained by the model, so the compact main-block-plus-rear-wing does not fill/root in its footprint outline.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render + sculpt.py vs nomination photos/text: invented kitchen lobe, NE service block and low link removed — only the documented five-bay 2.5-storey main block plus cross-axis rear wing remain, silhouette now compact L-plan as photographed, no sprawl regression. Dark shutters added to SW front bays; screened centre porch, three dormers, bracketed cornice, tall chimneys and stepped stucco-gable chimney retained; rear-wing gable ends now stucco/trim. Openings regular five-bay rhythm with centre door (4.0). Deductions: rear-wing length/openings and main/wing split are inferred within the merged outline, roof intersection reads messy in render, brick/stucco distinction only partial. Identity confident by exact Overture name 'Ivy Dale Farm', but subsidiary placement unsure. HELD on footprint fit 2.5 (<3) and mean 3.4 (<3.5); candidate.gltf == rounds/stage-5.gltf.
