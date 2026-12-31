---
nrhp_ref: '96000638'
name: Triplett Company Building
state: arkansas
county: lafayette
city: Lewisville
address: 2nd St., W of jct. with Spruce St.
gers_id: 27eb5321-5079-4c46-8006-48b20810b3d8
overture_version: 4
status: held
held_reason: assumptive nearest matching road, score 32.3, strong size convergence
lon: -93.58023692
lat: 33.3566129
eave_height_m: 7.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000638
sculpt: sculpt.py
anchor:
  lon: -93.58023692
  lat: 33.3566129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ad307daf216557c0e6eb32fca7ad404018b08971236557c0b062a70ea8ad4040ac866984236557c006e973ffa2ad40400c67c8c2216557c03c72ffeca2ad4040ad307daf216557c0e6eb32fca7ad4040
  bbox:
  - -93.5802928
  - 33.3565346
  - -93.580181
  - 33.3566912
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
  held_reason: assumptive nearest matching road, score 32.3, strong size convergence
  sculptor_agent: 256234ff-dccd-4ea5-b50a-2eecf90c43fa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000638 — Triplett Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, see JUDGE.md).
Status held: stage-5 fix candidate awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF not digitized; Mapillary none)

Section 7 read from Text PDF. Photos PDF not digitized (placeholder); Mapillary panoramas within 400 m: 0. c.1915 two-storey panel-brick commercial building, brick foundation, built-up tar roof, rectangular plan, modern metal awning across south front, wooden exterior staircase on west elevation, two short brick flues at northern parapet ends. South front: 4 symmetrically placed upper 6/1 bays under raised parapet with panelled cornice, 2 large storefront windows (4 stationary panes + 8 transom panes) flanking paired single-leaf entrances. East blank below / 4 windows above; west 2 upper windows flanking 2nd-storey entrance; north 4 upper, 2 central lower, west single-leaf entrance, filled east entrance. Associated gable-roof corrugated-metal storage building immediately to rear is the 2nd contributing resource, not modelled (matched building only).

## Match decision

Chosen GERS 27eb5321-5079-4c46-8006-48b20810b3d8 v4, score 32.3, dist 7.7 m, area 170.3 m2, 9.98 x 17.07 m, source Microsoft ML Buildings; margin 24.5 over next candidate (32.2 m). Assumptive nearest <=25 m with matching road (2nd St. south front, west of Spruce), identity_held per brief though convergence is strong: 10 m front fits 4 upper bays + paired storefronts/entrances, 17 m depth fits 4-window east elevation. Identity confidence moderate-high, flagged identity_held because score <34.
Anchor = footprint ring vertex-mean (-93.58023692, 33.35661290), never the NRHP point
(-93.58024268799994, 33.35646645300005).

## Model / stages / palette / heights

1. Massing: two-storey flat tar-roof block, raised brick parapet (u east at -1.4 deg, front south).
2. Openings: south 4 upper bays, storefronts with transom panes, paired entrances; east 4 upper; west 2 upper + 2nd-storey door; north 4 upper/2 lower/door/filled door.
3. Refinement: flat metal awning slab on brackets, panelled cornice band + front panels, wooden west staircase with landing/rail, two northern brick flues.
5. Fix round (judge largest discrepancy, JUDGE.md 4/4/3/3/3 HELD): west staircase rebuilt open-tread (thin treads on sawtooth stringers + support posts + landing deck/post, no solid block) in wood-brown accent (doors likewise; glazing and metal awning now dark); south awning sloped (3.95 m at wall to 3.55 m fascia) instead of flat slab; storefronts divided into documented 4 stationary panes + 8 transom panes (4x2 rows, alignment inferred); south upper bays given documented 6/1 sash division (6-light upper over 1-light lower); panelled cornice restricted to front elevation with brick panels; flue caps slimmed (0.5 m, tops 8.2 m = total height). Regression check vs stage-3: same footprint/opening counts/positions, detail only where documented.
Palette: red-brown brick inferred (colour not stated), dark tar roof/glazing/metal awning, wood-brown stair/doors. Heights inferred (parapet 7.6 m, flues/total 8.2 m; Overture height 6.38 m). Gaps: no photos; awning slope, stair geometry, transom row split, panel detailing and colours are text-based inference; rear storage building excluded.

## Judge reviews

# Judge review — 96000638 Triplett Company Building

Independent judge (did not sculpt this building). Evidence: nomination Text PDF
Section 7 read in full from cache-ar1-1; Photos PDF is a not-digitized
placeholder, no Mapillary — text-only judging, colours/heights unverifiable.
Candidate render viewed (cache render-96000638.png; isometric painter-sort
partly obscures openings, so geometry was also checked in sculpt.py). The
associated rear gable-roof metal storage building (2nd contributing resource)
is not modelled, per matched-building-only scope.

Scores: 4/4/3/3/3 = 3.4
Verdict: HELD
Largest discrepancy: The west wooden exterior staircase is modelled as a solid grey stepped block (accent metal colour, no open stringer/treads) and the south awning as a flat slab, while the storefronts lack their documented 4 stationary + 8 transom pane division — the two most distinctive documented features read as generic masses.
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

- Massing/roof 4: Two-storey rectangular block (9.98 x 17.07 m), flat tar roof
  behind a raised parapet, correct commercial massing. Parapet height 7.6 m is
  inferred above the Overture height (6.38 m) with no measured height in the
  nomination.
- Openings/bays 4: South 4 symmetric upper 6/1 bays, 2 large storefronts
  flanking paired single-leaf entrances; east blank below / 4 above; west 2
  upper flanking the 2nd-storey door; north 4 upper, 2 central lower, west
  door, filled east door — every count matches Section 7. Pane divisions
  (6/1 sash, storefront 4+8) are not modelled.
- Features 3: Awning, panelled cornice band with front panels, west staircase
  with landing/rail, and two short northern brick flues are present in
  position, but the stair is a solid block, the awning is flat rather than
  sloped, the pale trim cornice band wraps all elevations where the text
  describes panel-brick detailing at the front parapet, and the flue caps read
  oversized in the render.
- Materials/color 3: Brick walls/foundation and asphalt roof follow the
  materials list, but brick colour is inferred (not stated, no photos), the
  wooden staircase is grey accent rather than wood, and the pale cornice trim
  is invented.
- Footprint fit 3: Assumptive identity_held match (score 32.3, nearest 7.7 m,
  margin 24.5) — 10 m south front on 2nd St. west of Spruce fits the 4-bay
  front and paired storefronts, 17 m depth fits the 4-window east elevation;
  convergence is strong but score is below the 34 threshold, so fit is capped
  at 3. No evidence of a wrong/too-big/too-small footprint, hence
  footprintProblem: none.

## Regression / detail check

Bay rhythm is regular and symmetric on the front; no irregular or overlapping
windows. Silhouette: two short northern flues present as documented, no
invented dormers/signage; awning and staircase are documented features but
over-simplified into solid masses (complexity without the documented form).
Fix round: open-tread wooden stair in a wood colour, sloped awning, and
storefront/sash pane divisions would lift features and materials.

## Re-judge after stage-5 fix

Independent re-judge (did not sculpt or fix this building). Evidence:
nomination Text PDF Section 7 re-read from cache-ar1-1; Photos PDF is a
not-digitized placeholder, no Mapillary — text-only judging,
colours/heights unverifiable. Stage-5 candidate render viewed fresh
(candidate.gltf = rounds/stage-5.gltf, hash-identical; isometric
painter-sort partly obscures the south front and hides the west
staircase, so geometry was also checked in sculpt.py). The associated
rear gable-roof metal storage building (2nd contributing resource) is
not modelled, per matched-building-only scope. The stage-5 fix
addresses the prior largest discrepancy: the west staircase is rebuilt
as open treads on sawtooth stringers with support posts, landing deck
and rail in wood-brown accent (no solid grey block), the south awning
is sloped (3.95 m at wall to 3.55 m fascia) in dark metal, storefronts
carry the documented 4 stationary + 8 transom panes, south upper bays
carry 6/1 sash division, the panelled cornice is restricted to the
front elevation, and flue caps are slimmed.

Final scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: The panelled cornice still reads as an invented
pale trim band with brick panels rather than panel-brick detailing in
the raised brick parapet itself, and brick colour, parapet/flue heights
(7.6/8.2 m vs Overture 6.38 m), awning slope, stair geometry and
transom row split are text-based inference with no photos to check
them against; identity is still an assumptive identity_held match and
the rear storage building is excluded by scope.
footprintProblem: none

Critique (massing/roof, openings/bays, features, materials/color,
footprint fit):

- Massing/roof 4: Two-storey rectangular block (9.98 x 17.07 m), flat
  tar roof behind a raised parapet, correct commercial massing.
  Inferred parapet/flue heights above the Overture height, with no
  measured height in the nomination, cap this below 5.
- Openings/bays 4: South 4 symmetric upper 6/1 bays (now with 6-light
  upper sash division), 2 large storefronts now divided into 4
  stationary + 8 transom panes flanking paired single-leaf entrances;
  east blank below / 4 above; west 2 upper flanking the 2nd-storey
  door; north 4 upper, 2 central lower, west door, filled east door —
  every count matches Section 7. Opening sizes/positions and the
  undifferentiated side/rear windows are inferred, not photo-checked.
- Features 4: Sloped metal awning with fascia/brackets, front-only
  panelled cornice, open-tread wooden west staircase with landing/rail
  aligned to the 2nd-storey door, and two short northern brick flues
  are present in documented position and now read as their documented
  forms rather than solid masses. Cornice detailing and stair/awning
  geometry remain inferred.
- Materials/color 3: Brick walls, asphalt/tar roof, dark metal awning
  and wood-brown staircase/doors now follow the materials list and
  Section 7, but brick colour is inferred (not stated, no photos) and
  the pale cornice/pane trim is invented against the panel-brick
  description.
- Footprint fit 3: Assumptive identity_held match (score 32.3, nearest
  7.7 m, margin 24.5) — 10 m south front on 2nd St. west of Spruce fits
  the 4-bay front and paired storefronts, 17 m depth fits the 4-window
  east elevation; convergence is strong but score is below the 34
  threshold, so fit stays capped at 3. No evidence of a
  wrong/too-big/too-small footprint, hence footprintProblem: none.

Regression / detail check: vs stage 3, same footprint and opening
counts/positions; detail added only where documented (pane/sash
division, open stair, sloped awning, front-only cornice, slimmer flue
caps) with no new undocumented features. Bay rhythm remains regular and
symmetric on the front; no irregular or overlapping windows; silhouette
keeps the two short northern flues with no invented dormers/signage.
Pass bar met (mean 3.6 >= 3.5, none < 3, footprint 3), with
identity_held, text-only inference and the excluded rear storage
building flagged above for the coordinator.
