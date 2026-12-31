---
nrhp_ref: '76000579'
name: Rockwood
state: delaware
county: new_castle
city: Wilmington
address: 610 Shipley Rd.
gers_id: 6bb55ce9-89fc-4a9b-9d12-a3bc109b334e
overture_version: 2
status: finished
lon: -75.52075685581396
lat: 39.77249071162791
eave_height_m: 8.2
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000579
anchor:
  lon: -75.52075685581396
  lat: 39.77249071162791
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002b000000ad0617e15ce152c0a44ba4d9e1e243400cf846be5ce152c0d67f8c6fdee24340b54bc05458e152c017cb3ed9dee24340562c7e5358e152c0e1f9fb7bdfe2434086b652be56e152c0e1f9fb7bdfe243400f3e39af56e152c041eec792dee243406342cc2555e152c04d54cac6dee243405721e52755e152c0fffe3971dee243402872d24554e152c0b233e087dee243407c702d4954e152c05287cbe0dee243402f66f09c52e152c0f9b1930bdfe2434041a3cfa252e152c0e72cfd95dfe243403bcf8e0a52e152c08e57c5c0dfe24340ac14a7ff51e152c0ab425e6adfe2434059750c7e51e152c07cbec172dfe2434059750c7e51e152c08824c4a6dfe2434065deaaeb50e152c08824c4a6dfe24340771b8af150e152c0cf746506e0e2434072ba76b350e152c0cf746506e0e2434030cbe89150e152c0b7bccd76e0e24340d7c79e9850e152c099d134cde0e2434072ba76b350e152c0452ffe11e1e2434065deaaeb50e152c07be69b23e1e24340bff8fdf650e152c027446568e1e24340fa6cd38e51e152c057c80160e1e24340598c159051e152c039dd68b6e1e243408ffbfb3152e152c00426cba4e1e243408ffbfb3152e152c051950046e1e24340dcacb0cf52e152c081199d3de1e2434035c703db52e152c015bfcef2e1e243409a4af55352e152c0e63a32fbe1e243404147ab5a52e152c0f1b4a107e3e24340d6becaeb52e152c021393effe2e24340d6becaeb52e152c0a9786d80e3e24340dbd48a8054e152c0a9786d80e3e243404c31ac8754e152c02cb3ad0be4e24340c8940f4155e152c0c7777302e4e24340c8940f4155e152c00981a66fe3e243404554974256e152c0d3c9085ee3e24340fe76233d56e152c021393effe2e24340dfe7aedb56e152c0804177eee2e2434086cd5bd056e152c05d0f7052e2e24340ad0617e15ce152c0a44ba4d9e1e24340
  bbox:
  - -75.5212939
  - 39.7724132
  - -75.5205426
  - 39.7725844
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000579 — Rockwood

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'two-and-a-half-story mansion is made of rough, dark, Brandywine granite, with finished, gray granite quoins, window and door surrounds. Wooden bargeboards, finials and pendants... roof is gabled, covered with tin, and surmounted by clustered, red brick chimneys'; entrance (north) front 'Two large, projecting, gabled bays frame the two-bayed center section... projecting entrance porch is supported by slender Gothic columns'; 'glass-enclosed conservatory projects in an easterly direction'; garden front 'single-story veranda spans the entire front and the seven bays are organized into a 3:1:3 grouping... small gables top the side sections and echo... large gable of the central pavilion'; west/servant wing includes 1856 and 1895 additions. Porter's house, gardener's cottage, stable/carriage house are separate (carriage house candidate 4ad7155b, NOT modelled). Photos pp.1 (garden front, veranda, central/side gables, chimneys) and 3 (west wing) viewed.

## Match decision

Top candidate chosen: exact Overture name 'Rockwood', point-in-footprint, polygon-overlap 1.00, score 145.0, dist 0.0 m, area 762.2 m2. Identity confident. Footprint merges mansion + west wing + conservatory (64 m long); decomposed by Section 7. Complex outbuildings flagged, not modelled.

Chosen GERS 6bb55ce9-89fc-4a9b-9d12-a3bc109b334e v2, score 145.0, dist 0.0 m,
area 762.2 m2, Overture height 5.317594528198242, name 'Rockwood',
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Rockwood'"]. NRHP point [-75.52070652639931, 39.77245901044555] (never the anchor).
Anchor = footprint ring vertex-mean (-75.52075685581396, 39.77249071162791), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Granite main mansion u-14..13.2 v-7..8.8 with steep tin gable, central garden pavilion gable + side gables, full-width south veranda, north entrance porch and projecting gabled bays, east glass conservatory, long lower west wing in two sections with south balcony, clustered chimneys, finials.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/porticos as documented; lettering not modelled.

Heights: eave 7.8 m, total 12.4 m. Two-and-a-half-story mansion eave 7.8 m, gable ridge/finials 12.4 m, west wing lower, from Photos pp.1,3; Overture height 5.32 m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

5. Fix round (stage-5, judge HELD 3.3, largest discrepancy: north projecting
   gabled bays missing, garden gables flat triangles, mansion not dominating
   the west wing): built the two large projecting gabled bays on the north
   entrance front (u-12..-5.5 and 5.5..12, projecting to v10.6, gable ridges
   11.4 m, paired regular windows per floor plus a gable window) framing a
   re-centred two-bayed centre section with the entrance porch centred over
   it on four slender columns (was offset). Garden side sections are now
   projecting gabled bays (to v-8.0, ridges 10.8 m, finials) echoing the
   central pavilion, with the 3:1:3 window grouping moved onto the bay
   fronts; flat facade triangles removed. Mansion raised to eave 8.2 m /
   ridge 12.2 m (chimneys 12.9 m) and west wing lowered (eaves 6.2/5.6 m,
   ridges 8.8/8.0 m, balcony/window tops following) so the mansion dominates.
   Render checked both isometric sides: cross-gabled bays read on both
   fronts, windows regular; painter-sort artifacts in the flat render hide
   some north bay windows that are present in the geometry. Red-brick
   chimney colour still not available as a separate material.

## Judge reviews

# Judge review — 76000579 Rockwood (tranche NJ10, separate critical judge)

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: The north entrance front's two large projecting gabled bays are missing (flat wall with windows), and the garden side gables are flat facade triangles rather than projecting gabled bays.
footprintProblem: merged

Identity confidence: high — exact Overture name 'Rockwood', point-in-footprint; the 64 m outline merges mansion, west wing and conservatory, decomposed per Section 7, outbuildings excluded.

Justification: Massing/roof 3.0 — steep-gabled granite main block, central garden pavilion, long lower two-section west wing and east conservatory are present, but the mansion does not dominate the long wing as in Photos pp.1/3 and projecting bays are absent. Openings/bays 3.5 — garden front approximates the 3:1:3 seven-bay grouping over two floors, wing windows regular; north front bay arrangement is invented around an offset porch. Features 3.0 — full-width veranda slab on sparse columns, finials and paired clustered chimneys present, but bargeboards/pendants, quoins/surrounds and Gothic porch columns are missing and chimneys are not red brick. Materials/color 3.5 — dark stone texture/granite palette, dark tin roof, glazed conservatory. Footprint fit 3.5 — merged outline followed end to end; internal splits are inferred.

## Re-judge — stage-5 fix (NR8, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Gothic ornament still absent — no bargeboards/pendants, quoins/surrounds, and clustered chimneys are granite-toned, not documented red brick.
footprintProblem: merged

Identity confidence: high — unchanged; exact Overture name 'Rockwood', point-in-footprint, 64 m merged mansion/west-wing/conservatory outline decomposed per Section 7, outbuildings excluded.

Justification: Massing/roof 3.5 (was 3.0) — two large projecting gabled bays now frame the north entrance front, garden side sections project as gabled bays echoing the central pavilion (ridges 10.8 m below central 11.7 m/main 12.2 m, preserving Photo p.1 hierarchy), mansion raised to 8.2 m eave and west wing lowered so the mansion dominates. Openings/bays 3.5 — garden 3:1:3 grouping moved onto bay fronts, north bays have paired regular windows per floor plus gable windows, two-bayed centre re-centred; some north windows hidden only by flat-render painter-sort, present in geometry/sculpt.py; no regularity regression. Features 3.5 (was 3.0) — centred entrance porch on four slender columns, full-width veranda, finials, paired clustered chimneys, west-wing balcony and east conservatory present; ornament/red-brick chimneys above remain the gap. Materials/color 3.5 — scored from sculpt.py palette (flat renderer ignores wall texture): dark granite WALL [0.38,0.36,0.34] with stone texture, dark tin roof, glazed/dark conservatory accent. Footprint fit 3.5 — merged outline followed end to end, internal splits inferred. Passes at threshold: mean 3.5, none below 3, footprint 3.5.
