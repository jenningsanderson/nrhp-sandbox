---
nrhp_ref: '80004058'
name: Cambria Casino
state: wyoming
county: Weston
city: Newcastle
address: N of Newcastle
gers_id: 58843799-0766-483b-8b27-9dd7d4ce4b00
status: held
lon: -104.19312876363637
lat: 43.95559523636364
eave_height_m: 6.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004058
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.19312876363637
  lat: 43.95559523636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000b0000002334dd465e0c5ac0ea132f055afa4540bd7ca136600c5ac06db0cb4b59fa4540e2b77c7f5e0c5ac090edc6cc4ffa45400c3ac6ba5d0c5ac0b9c8981650fa4540ad4ece505c0c5ac0c9f08e4248fa45402571fb8a5a0c5ac0cfdbd8ec48fa4540e955ae015b0c5ac09e93837e4bfa45406eb99ff8560c5ac0a3923a014dfa454014f8d4fb570c5ac06506859c52fa454054a7a89f5c0c5ac0ada415df50fa45402334dd465e0c5ac0ea132f055afa4540
  bbox:
  - -104.1933724
  - 43.9553302
  - -104.1928083
  - 43.9558722
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 80004058 - Cambria Casino

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** (sculptor did not
judge own work).

## Evidence

- 1927 two-story sandstone Tudor/medieval lodge (Flying V Cambria Inn), irregular L plan: north-south wing 32 x 106 ft, east-west wing 60 x 106 ft, wings joined over only 16 ft with notch at SW corner of L, semi-circular towered stairwell flanking east-west breezeway, random ashlar sandstone walls, dark half-timbering with stucco nogging, prominent ashlar chimney stacks, first-floor segmental-arch arcades, ballroom on second floor of east-west wing with gable roof ridge ~20 ft above dance floor and small upper windows, chapel/museum at north end with nine stained-glass windows and steeply gabled open-timber roof, turret with neon V, asbestos shingle roofs replacing wood.
- Photo: Nomination Photos PDF viewed (south face looking north; SW view; ballroom interior): long stone ballroom wing with arched ground-floor openings, half-timbered central gable dormer, two massive stone chimneys, steep gable roof, tower/chapel wing behind.
- Evidence quality: digitized Text + Photos.

## Match decision

Candidate 58843799 'Cambria Casino' v1 accepted: exact name, 1.9 m from NRHP point, 976 m2 vs documented L wings ~906 m2. In 18-degree frame N-S wing 11.7 x 32.8 m (documented 9.8 x 32.3 m) and E-W wing 30.5 m long (documented 32.3 m). footprintProblem: E-W wing footprint depth ~20-28 m exceeds documented 60 ft (18.3 m), likely including enclosed veranda/additions; modelled main wing at 20 m depth plus lower SW block to fill footprint, anchor unverified. Bath house/stables (contributing) not in this footprint, not modelled.

## Stages

1. Massing: principal volumes/roof forms rooted in the Overture footprint (see sculpt.py Stage 1).
2. Openings/features: documented bays, doors, windows and identity features (Stage 2).
3. Materials/refinement: bands, trim, steps, chimneys/porches and palette (Stage 3 = candidate).

## Palette / heights

Random ashlar sandstone, cream stucco/half-timber dormer with dark timber band, dark shingle gable roofs, massive stone chimneys. Eave 6.2 m, ballroom ridge 10.6 m, chimneys 12.4 m.

## Gaps / held concerns

- Anchor unverified (footprint ring vertex-mean); see match decision for footprint-fit evidence and any footprintProblem for the coordinator's index.
- Detail beyond the evidence above is approximated at model scale; judge to assess.

## Stage 5 fix round (pending-rejudge)

Judge mean 2.70 HELD; largest discrepancy = buried tower + invented
SW block. Candidate saved as `rounds/stage-5.gltf`; render.png from
the south/main-facade photo viewpoint (render_fit az 85, elev 11,
z-buffered; flat-shaded colours, wall texture averaged).

- Semi-circular tower moved to protrude from the south face flanking
  the breezeway gateway, conical dark-shingle cap, eave ring, tower
  windows, neon-V finial bars at the apex.
- Invented SW gabled block REMOVED: documented SW notch / restricted
  wing contact restored; the footprint's SW excess is left unfilled
  and stays flagged footprintProblem rather than modelled.
- Chapel/museum north end is now a distinct steeper-gabled volume
  with nine stained-glass windows (3 north, 3 west, 3 east).
- Three half-timber gable dormers on the ballroom south slope (was
  one central box); half-timbering proper on the south upper story
  (stucco band, dark studs/rails); dormer faces studded.
- South arcade regularised (5 segmental arches east of tower), small
  regular ballroom upper windows between studs; chimneys enlarged
  to massive ashlar stacks (2.7 m); stone texture, lighter roof.
- Regression/detail check: window regularity improved, no opening
  made irregular; silhouette (tower cap/V, chimneys, dormers, chapel
  gable) checked against photos. Nothing reverted; no fix skipped.
  Bath house/stables remain unmodelled (not in footprint).

## Judge reviews

# Judge review — 80004058 Cambria Casino

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically per repo
SKILL.md judge loop against nomination Section 7 + photos and render.png.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

- Massing/roof: 2.5
- Openings/bays: 2.5
- Features: 2.5
- Materials/color: 3.0
- Footprint fit: 3.0
- **Mean: 2.70**
- **Verdict: HELD**

## Evidence checked

Section 7 + Photos viewed (south face, SW, ballroom interior, tower/main facade). L plan 32x106 ft N-S + 60x106 ft E-W, ashlar sandstone, half-timbering, arcades, ballroom gable, chapel, turret.

## Identity check

Confident identity (exact Overture name 'Cambria Casino', 1.9 m from NRHP point), but footprintProblem flagged: E-W wing depth in footprint (~20-28 m) exceeds documented 60 ft/18.3 m, and the model fills the excess with an invented SW lower block. Anchor unverified.

## Largest discrepancy

The semi-circular towered stairwell/turret — the signature feature in the tower photo (conical cap, neon V) — is buried at the wing junction and invisible in render.png, while an invented SW gabled block fills the documented SW notch (wings joined over only 16 ft), contradicting the irregular-L plan.

## Regression / detail check

Stage 1 -> 2 -> 3 compared via rounds/ and render.png (candidate =
stage 3). Stage-3 refinement adds bands/trim/features, but a detail
regression is visible across the render: diagonal panelization lines and
white/black triangular shards inside window/door openings make regular
rectangular/arched openings read as irregular broken shapes. Complexity
added without evidence (invented/unevidenced elements noted in fixes) is
counted as a defect even where it raises nominal feature count.
Silhouette details (statues/finials, chimneys, dormers, parapets,
signage/ornament) were checked against Section 7/photos as listed below.

## Specific fixes for next round

1. Move/expose the tower so it flanks the E-W breezeway as photographed, with conical cap and finial/V; verify against tower photo viewpoint.
2. Remove or shrink the invented SW block; restore the SW notch and 16-ft wing contact; do not fill footprint excess with unevidenced massing — flag footprintProblem instead.
3. Chapel/museum north end: steeply gabled distinct volume with nine stained-glass windows (model has one north window); add half-timber dormers plural on the ballroom south slope as photographed, not one central box.
4. South arcade: segmental arches should read as a regular arcade; upper ballroom windows small and regular. Fix white triangular window shards/panelization diagonals.
5. Chimneys: make ashlar stacks massive as photographed (render shows small stacks); half-timbering should be dark timber + stucco nogging pattern, not a single band.

Judge did not edit sculpt.py or README.md.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop against nomination Section 7 + photos, sculpt.py and
rounds/stage-5.gltf/render.png. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Render artifacts are not geometry and were not scored.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.40** |

Verdict: HELD

## Largest remaining discrepancy

The tower is now exposed flanking the breezeway with conical cap and V, and the invented SW block is gone, but the tower is a full round cylinder protruding well south rather than the semi-circular/apse-like towered stairwell of Section 7 and the tower photo, wing contact is still about 8 m rather than the documented 16 ft, and a continuous stucco-and-stud half-timber band is invented across the whole south upper facade where photos show half-timbering concentrated in dormers/gables over ashlar stone. Chapel stained-glass count is now nine, but chapel windows overlap the generic N-S wing windows. Render artifacts were not counted as geometry.

Identity flag: confident identity (exact Overture name, 1.9 m from NRHP point); footprintProblem remains — E-W footprint depth exceeds documented 60 ft and the excess is now correctly left unfilled; anchor unverified.

Improved vs round 1 (mean 2.70 HELD): tower, SW notch, chapel volume/nine windows, plural dormers, massive chimneys and regular arcade all improved; no regression, but mean remains below the 3.5 pass bar.

Re-judge did not edit sculpt.py or README.md.
