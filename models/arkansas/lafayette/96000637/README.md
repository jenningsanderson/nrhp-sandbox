---
nrhp_ref: '96000637'
name: Peoples Bank and Loan Building
state: arkansas
county: lafayette
city: Lewisville
address: Jct. of Spruce and 3rd Sts., SW corner
gers_id: 4b4c53ad-8d13-4561-9302-4254b115420a
overture_version: 4
status: held
held_reason: assumptive nearest <=25m matching roads, score 20.2 margin 2.1, identity
  moderate
lon: -93.57795972
lat: 33.3567563
eave_height_m: 5.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000637.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000637.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000637
sculpt: sculpt.py
anchor:
  lon: -93.57795972
  lat: 33.3567563
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f7aba525fb6457c00da1ef13acad40406b71d75cff6457c001c5234cacad40400048b76fff6457c04b83914da8ad404056e2f038fb6457c0575f5d15a8ad4040f7aba525fb6457c00da1ef13acad4040
  bbox:
  - -93.5780906
  - 33.356692
  - -93.5778288
  - 33.3568206
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive nearest <=25m matching roads, score 20.2 margin 2.1, identity
    moderate
  sculptor_agent: 256234ff-dccd-4ea5-b50a-2eecf90c43fa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000637 — Peoples Bank and Loan Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, see JUDGE.md).
Status held: stage-5 fix candidate awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF not digitized; Mapillary none)

Section 7 read from Text PDF. Photos PDF not digitized (placeholder); Mapillary panoramas within 400 m: 0. 1915 single-storey Classical Revival frame/brick-masonry bank, brick + terra-cotta walls, concrete foundation, built-up tar roof, rectangular plan with central recessed east porch, brick pilasters on concrete bases with concrete capitals flanking two terra-cotta Ionic columns in antis, concrete entablature inscribed 'Peoples Bank and Loan Company', pediment with projecting cornice + dentil course + '1915' in tympanum, raised brick parapet above pediment, double-leaf entry with quoins + transom, two tall windows flanking entry, north elevation 8 tall windows (2 brick-filled), west single small central window, south party wall.

## Match decision

Chosen GERS 4b4c53ad-8d13-4561-9302-4254b115420a v4, score 20.2, dist 19.8 m, area 322.6 m2, 23.94 x 13.48 m, source Microsoft ML Buildings. Assumptive nearest <=25 m with matching roads, identity_held: footprint sits SW of the Spruce/3rd corner exactly as addressed (west of Spruce, south of Third, east front to Spruce, long north elevation for 8 windows, south party wall). Explicitly rejected: 0bbac49d (score 18.1, 21.9 m) NE across Spruce on the courthouse-square side, and c44ea7dc (12.3, 27.7 m) spanning east across Spruce. Margin over next candidate only 2.1 in score, but road-corner + elevation convergence is decisive; identity confidence moderate, flagged identity_held per brief.
Anchor = footprint ring vertex-mean (-93.57795972, 33.35675630), never the NRHP point
(-93.57766624399994, 33.35692944400006).

## Model / stages / palette / heights

1. Massing: single-storey flat tar-roof block, raised brick parapet (u east at -1.8 deg, front east).
2. Openings: east entry + transom + flanking tall windows, north 8 tall windows (2 modelled brick-filled, positions inferred), west small window, south party wall blank.
3. Refinement: pilasters with concrete bases/capitals, Ionic columns, entablature/inscription band (lettering not modelled), dentil course, pediment, 1915 date tablet (numerals not modelled), quoins, entry step.
5. Fix round (judge largest discrepancy, JUDGE.md 3/4/3/3/3 HELD): east porch genuinely recessed 1.4 m behind the front plane between anta returns at v=+-5.15 with porch floor; entry/flanking windows/quoins moved to the recessed back wall; Ionic columns moved to u=U-0.25, proud of the back wall between the pilasters, so the porch in antis reads; entablature/dentil/pediment compressed (4.3/4.75/4.92 m) so pediment apex 5.45 m sits below the raised brick parapet 5.6 m per Section 7; glazing darkened. Regression check vs stage-3: same footprint/opening counts, no new features.
Palette: red-brown brick + pale terra-cotta/concrete trim inferred (colours not stated), dark tar roof/glazing. Heights inferred (parapet/total 5.6 m, pediment apex 5.45 m; Overture height 4.66 m). Gaps: no photos; filled-window positions, porch depth, pediment proportions and colours are inference.

## Judge reviews

# Judge review — 96000637 Peoples Bank and Loan Building

Independent judge (did not sculpt this building). Evidence: nomination Text PDF
Section 7 read in full from cache-ar1-1; Photos PDF is a not-digitized
placeholder, no Mapillary — text-only judging, colours/heights unverifiable.
Candidate render viewed (cache render-96000637.png; isometric painter-sort
partly obscures the east front, so geometry was also checked in sculpt.py).

Scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The Classical Revival front does not read as documented — the two Ionic columns are centred at u=U-0.55, entirely inside the flat east wall, so the recessed porch in antis is invisible, and the pediment apex (6.35 m) rises above the raised brick parapet (5.6 m) where Section 7 states the parapet rises above the pediment.
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

- Massing/roof 3: Single-storey rectangular block (23.94 x 13.48 m) with flat
  tar roof and raised parapet is the right massing, but the pediment/parapet
  height relationship is inverted against the text, and the 5.6 m parapet is
  inferred well above the Overture height (4.66 m) with no measured height in
  the nomination.
- Openings/bays 4: East double-leaf entry with transom flanked by two tall
  windows, north elevation 8 tall windows with 2 brick-filled, west single
  small central window, south party wall blank — counts and placement match
  Section 7. Filled-window positions are inferred (flagged in README); the
  flanking windows sit inside the pilaster span, which the text does not
  confirm.
- Features 3: Pilasters with concrete bases/capitals, entablature/inscription
  band, dentil course, pediment, 1915 date tablet, and entry quoins are all
  attempted, but the columns are buried in the wall and there is no actual
  porch recess, so the building's defining feature is absent in the render.
  Inscription and date numerals are blank bands/tablet.
- Materials/color 3: Brick + terra-cotta walls, concrete foundation/trim, and
  tar roof follow the materials list, but the red-brown brick and pale
  terra-cotta colours are inferred (not stated, no photos), and terra-cotta is
  not distinguished from concrete trim.
- Footprint fit 3: Assumptive identity_held match (score 20.2, nearest
  19.8 m, margin only 2.1) — SW-of-corner position, east front to Spruce, long
  north elevation for 8 windows, and south party wall converge well and the
  across-Spruce candidates were explicitly rejected, but identity is not
  proven, so fit cannot score above 3. No evidence the footprint is the wrong
  building, hence footprintProblem: none.

## Regression / detail check

North window rhythm is regular (8 even bays, 2 filled as documented); no
irregular/overlapping openings. Silhouette: pediment present but too tall
against the parapet (see largest discrepancy); no invented chimneys, dormers,
or signage beyond the documented inscription/date. Fix round: recess the porch
wall or move the columns proud of the wall between the pilasters, and lower
the pediment apex below the raised parapet (or raise the parapet above it).

## Re-judge after stage-5 fix

Independent re-judge (did not sculpt or fix this building). Evidence:
nomination Text PDF Section 7 re-read from cache-ar1-1; Photos PDF is a
not-digitized placeholder, no Mapillary — text-only judging,
colours/heights unverifiable. Stage-5 candidate render viewed fresh
(candidate.gltf = rounds/stage-5.gltf, hash-identical; isometric
painter-sort partly obscures the east front/north elevation, so geometry
was also checked in sculpt.py). The stage-5 fix addresses the prior
largest discrepancy: the east porch is now genuinely recessed 1.4 m
between anta returns at v=+-5.15 with entry, transom, flanking tall
windows and quoins on the recessed back wall; the two Ionic columns at
u=U-0.25, v=+-2.1 stand proud of that back wall between the pilasters,
so the porch in antis reads in the render; and the pediment apex
(5.45 m) now sits below the raised brick parapet (5.6 m), as Section 7
states.

Final scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: Text-only inference remains the limit — the
inscription and 1915 date are blank band/tablet (no lettering/numerals),
terra-cotta is not distinguished from concrete trim, and heights
(parapet 5.6 m vs Overture 4.66 m), porch depth/proportions, filled-window
positions and brick/terra-cotta colours are inferred with no photos to
check them against; identity is still an assumptive identity_held match.
footprintProblem: none

Critique (massing/roof, openings/bays, features, materials/color,
footprint fit):

- Massing/roof 4: Single-storey rectangular block (23.94 x 13.48 m),
  flat tar roof, raised parapet now correctly above the pediment, and a
  real recessed central east porch. Inferred parapet height well above
  the Overture height, with no measured height in the nomination, caps
  this below 5.
- Openings/bays 4: East double-leaf entry with transom flanked by two
  tall windows (now on the recessed back wall), north 8 tall windows
  with 2 brick-filled, west single small central window, south party
  wall blank — counts and placement match Section 7. Filled-window
  positions and flanking-window placement within the pilaster span are
  inferred, not confirmed by text.
- Features 4: Pilasters with concrete bases/capitals, two Ionic columns
  in antis now visible in the recess, entablature/inscription band,
  dentil course, pediment below parapet, date tablet and entry quoins
  are all present in documented position. Blank inscription/date
  lettering and inferred porch/pediment proportions keep this at 4.
- Materials/color 3: Brick + terra-cotta walls, concrete trim/bases and
  tar roof follow the materials list, but colours are inferred (not
  stated, no photos) and terra-cotta is merged with pale concrete trim;
  no distinct concrete foundation band reads.
- Footprint fit 3: Assumptive identity_held match (score 20.2, nearest
  19.8 m, margin only 2.1) — SW-of-corner position, east front to
  Spruce, long north elevation for 8 windows and south party wall
  converge, and across-Spruce candidates were explicitly rejected, but
  identity is not proven, so fit stays capped at 3. No evidence the
  footprint is the wrong building, hence footprintProblem: none.

Regression / detail check: vs stage 3, same footprint and opening
counts/positions; the fix recesses the porch and compresses the
entablature/pediment without adding undocumented features. North window
rhythm remains regular (8 even bays, 2 filled as documented); no
irregular/overlapping openings; silhouette now has parapet above
pediment with no invented chimneys, dormers or signage beyond the
documented inscription/date (both blank). Pass bar met (mean 3.6 >= 3.5,
none < 3, footprint 3), with identity_held and text-only inference
flagged above for the coordinator.
