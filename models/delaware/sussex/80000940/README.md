---
nrhp_ref: '80000940'
name: Redden Forest Lodge, Forester's House, and Stable
state: delaware
county: sussex
city: Georgetown
address: Redden State Forest
gers_id: 03e59569-4b96-4b1b-bc92-fd1caf5a12c7
overture_version: 2
status: held
lon: -75.40830855
lat: 38.74106168
eave_height_m: 3.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000940
anchor:
  lon: -75.40830855
  lat: 38.74106168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000013584ae020da52c0c2c073efe15e43408985104622da52c03f863364e15e434090bbad9921da52c0be9f1a2fdd5e43402a7dd75622da52c04fdc3bb4d95e4340b800d99024da52c080f67efed65e43408923b48a23da52c0223c35f2d45e4340a7fd7b9521da52c0cd4b0f54d75e4340ef0b9ef820da52c0dffeb7edd65e4340083d9b551fda52c03cef1010dd5e434031d0b52f20da52c07d68d59ddd5e434013584ae020da52c0c2c073efe15e4340
  bbox:
  - -75.4084818
  - 38.7408736
  - -75.4081625
  - 38.74127
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 29907a9d-62ce-437f-a64f-efed83edde55
  judge_agent: 645464d1-6c04-4f44-99cc-0a3729d12ab8
  fix_agent: a3bd578e-5ca8-4a74-a840-bcc83e9672d1
  rejudge_agent: 9d6b4aae-b04b-4cb7-b295-c874ba56c193
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000940 — Redden Forest Lodge, Forester's House, and Stable

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge. Status held (unjudged).

## Evidence

Text Sec.7: Redden Forest Lodge (S-825.3), 1900-02 rustic Shingle style, 'broad V-shaped structure with a rear porch extending off the bottom of the V... one-and-a-half story... frame and cypress shingle construction... central section is seven bays wide and each wing is also seven bays wide. In the center of each wing are four closely spaced six-over-six double hung sash windows with larger... windows at the end of each wing and evenly spaced on each side of the doorway in the central section. All have board-and-batten shutters... Five six-over-six windows are located in the rear walls of each wing while the central section has three windows and two doorways leading onto the rear porch. Both the main building and the rear porch are hip-roofed. The porch is supported by heavy bracketed timbers... Two gable-roofed dormers are located in the front roof slope of the central section with one dormer in the rear roof slope... Massive chimneys of brick extend through the roof at the point where the wings join the central section... brick foundation.' South wing rebuilt after early-1970s fire approximating original. Photos pp.1-2 viewed (front west, rear east with porch).

## Match decision

Matched building ONLY: top candidate 'Redden Forest Lodge' score 44.4, polygon-overlap 1.00, area 442.7 m2 (dist 263.7 m is to the complex locator point, not the building). FLAGGED NOT MODELLED: Forester's House (S-825.2) and Stable (S-825.1), ~1400 ft west along entrance road (candidates 'Park Office'/'Education Center' etc. are other complex/forest buildings, rejected for this model). Footprint is the bent V bar + east rear porch.
Chosen GERS 03e59569-4b96-4b1b-bc92-fd1caf5a12c7 v2, score 44.4, dist 263.7 m, area 442.7 m2, Overture height 4.935360908508301, name 'Redden Forest Lodge', evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.58 'Redden Forest Lodge'"]. NRHP point [-75.41145925655185, 38.74143473920441] (never the anchor). Anchor = footprint ring vertex-mean (-75.40830855, 38.74106168), unverified. No Mapillary used; NPS text/photo sufficient.

## Model / stages / heights

Three hip-roofed shingle bars (north wing, central, south/rebuilt wing) eave 3.4/ridge 6.6 following the V footprint, shuttered 6/6 windows (four closely spaced centre-wing front, larger end/doorway windows, five rear per wing), two front + one rear central dormers, two massive brick junction chimneys to 8.4, east rear hip-roof porch on heavy timbers, hooded front stoop, brick foundation band.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Materials/refinement: palette/texture (shingle-wall), trim bands, cornices/chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 3.4 m, total 8.4 m. Eave 3.4/ridge 6.6 m (1.5 story), chimneys 8.4 m from Photos pp.1-2 proportions; Overture height 4.94 m between eave and ridge.

## Uncertainties

Segment junctions/angles are footprint-rooted approximations of the broad V; bay counts compressed to fit footprint lengths; porch outline approximated from footprint east protrusion; Forester's House and Stable flagged, not modelled.

## Stage 5 (fix, 2026-12-30)
Judge largest discrepancy addressed: bar inner ends extended (outer ends unchanged at footprint tips, width 7.8→7.2 m) so the three bars overlap into one continuous broad V; rear porch rebuilt parallel to the central bar (75°) with its west edge tucked into the central rear wall and heavy timbers on its outer east edge, so it no longer reads detached/floating. Related: front/rear openings swapped to the correct faces (front west v=+3.6, rear/porch east v=-3.6, incl. dormers and stoop), shutters now rotated flush with angled walls via frame box_at instead of axis-aligned blocks, junction chimneys reduced 1.7 m sq/8.4 m → 1.16 m sq/7.6 m total, dormers enlarged. Regression: window counts/rhythm unchanged and regular, no new complexity. Render viewed: continuous V, attached porch. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 80000940 Redden Forest Lodge, Forester's House, and Stable (independent, did not sculpt)

Final scores: 2.5/3.0/2.5/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: The three angled bars and east rear porch do not join into one continuous broad-V building; the porch reads detached/floating in the render.
footprintProblem: too-big

Justification: Massing/roof 2.5 — three hip-roofed 1.5-story bars gesture at the V, but junctions overlap/gap and bar lengths overshoot the bent footprint outline. Openings/bays 3.0 — documented counts attempted (four closely spaced wing-front windows, larger end/doorway windows, five rear per wing, central door), but bays are compressed and axis-aligned shutter boxes protrude irregularly from angled walls, breaking bay rhythm. Features 2.5 — two front and one rear central dormers, junction chimneys, rear porch timbers and hooded stoop present, but chimneys are oversized square towers to 8.4 m and the porch is detached from the central section. Materials/color 3.5 — brown cypress-shingle walls, darker shutters and brown-grey hip roofs fit Sec.7/photos; brick chimneys/foundation are only approximated in wall/accent tones. Footprint fit 2.5 — named lodge footprint is the right outline, but the modelled bars/porch exceed and misalign with it. Regression/detail: shutter blocks and disjoint porch are complexity without evidence; dormer silhouette is correct but undersized.
Identity: Confident for the Lodge only — named candidate with polygon overlap 1.00; Forester's House and Stable are correctly flagged as not modelled, so this verdict covers the Lodge model alone.

Re-judge scores: 3.0/3.0/3.0/3.5/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Rear porch now attaches but its oversized flat grey roof slab and sparse timbers read as a separate pavilion, and bar-junction roof intersections remain crude overlapping hips.
footprintProblem: too-big
Justification: Stage-5 fix verified in render (candidate = stage-5): three bars now overlap into one continuous broad V, porch rebuilt parallel to central bar with west edge tucked in, front/rear openings and dormers on correct faces, shutters flush with angled walls, chimneys reduced; no window-count regression. Still below pass: massing 3.0 (junctions/porch slab vs Photos 1/3 hip roofs), openings 3.0 (documented rhythm attempted but bays compressed, shutter blocks still protrude), features 3.0 (dormers/chimneys/stoop present, porch timbers sparse), materials 3.5 (brown shingle/dark shutters fit), footprint 3.0 (right named outline, bars/porch still approximate/overshoot at junctions). Identity: confident for Lodge only; Forester's House and Stable flagged not modelled.
Re-judge: separate critical judge, did not sculpt/fix. Compared stage-5 render with nomination photos/text and prior JUDGE.md.
