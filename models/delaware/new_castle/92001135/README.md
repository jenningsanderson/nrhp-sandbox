---
nrhp_ref: '92001135'
name: Savin--Wilson House
state: delaware
county: new_castle
city: Smyrna
address: Co. Rd. 326, between DE 12 and Co. Rd. 83, Duck Creek Hundred
gers_id: 762f998e-9ed0-43bf-a8ba-948f0c53aee9
overture_version: 1
status: finished
lon: -75.5353173909091
lat: 39.28645825454545
eave_height_m: 6.2
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001135
anchor:
  lon: -75.5353173909091
  lat: 39.28645825454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004f2ca68842e252c0b30d373bada443402b7e9de543e252c084471b47aca44340130ebdc543e252c0134abac1aba4434007a51e5844e252c09c757c6aaba443401f2fa4c343e252c0b5053a49a9a4434084b2953c43e252c0c16b3c7da9a443405b7b9faa42e252c081ca9d3ea7a443400941fd1d40e252c03e31fcf1a8a443404aa3b89940e252c0c6e0bc93aaa44340c146489341e252c0b5bd82d9a9a443404f2ca68842e252c0b30d373bada44340
  bbox:
  - -75.5354214
  - 39.2863539
  - -75.5351634
  - 39.2865366
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001135 — Savin--Wilson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Built about 1820, 'main block ... two-story, five-bay, gable-roofed brick building with an interior brick chimney pile at either gable end. A one-story, gable-roofed frame kitchen wing abuts the south wall. The house faces roughly west'; 42' x 20', Flemish-bond front, three-course belt course and brick cornice, cement porch at entry, five-light transom; kitchen wing late-19th-c. frame (Sec.7 + cont. p.2; text also says 'front (north)', a template inconsistency - west used, per road/photo). Photo p.1: whitewashed 5-bay front with shutters, south gable with two attic windows, white frame wing to south with end chimney and small rear shed.

## Match decision

Top candidate exact name 'Savin-Wilson House', score 45.3, dist 19.7 m, 212.0 m2. Frame u=113.2deg (NNW): main u-4.73..7.74 x v-4.06..3.93 (12.5x8.0 m vs text 12.8x6.1 m - footprint deeper), south wing u-10.56..-4.73. Footprint also has a front (west) protrusion u-1.94..5.86 x v3.93..7.26 and a rear block behind the wing, neither in the 1989 photo; modelled as open porch and low rear shed respectively, flagged. Identity confident. Chosen GERS 762f998e-9ed0-43bf-a8ba-948f0c53aee9 v1,
score 45.3, dist 19.7 m, area 212.0 m2,
Overture name 'Savin-Wilson House', height None, sources ['OpenStreetMap'],
evidence ['dist 19.7m', "name-sim 1.00 'Savin-Wilson House'"]. NRHP point [-75.53556854599998, 39.28662213600006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5353173909091, 39.28645825454545), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering not modelled.

Heights: eave 6.2 m, total 9.7 m. Main eave 6.2 m, ridge 8.8 m, chimney tops 9.7 m from Photo p.1 proportions; no Overture height.
Uncertainties: Front protrusion and rear block are footprint-only, modelled low/open so documented facade stays readable. Rear fenestration inferred from 5-bay rhythm. Nomination says Kent County; filed under new_castle per assignment/match record.

## Stage 5 fix (fixer NF34, judge NJ31 HELD 3.1)
Largest discrepancy addressed: removed the invented large open front porch (platform, shed roof, columns) and footprint-only rear shed block that obscured the documented entry; the cement porch is now only a small stoop with steps at the central door, per Section 7/Photo p.1. Main block depth reduced from footprint 8.0 m to documented 20 ft (6.1 m), front facade plane kept, rear wall/bands/chimneys/wing rear realigned to it. Added documented five-light transom panel over the front door and dark ground-floor front shutters from Photo p.1. Regression check: five-bay rhythm unchanged and regular, no new complexity without evidence, silhouette no longer sprawls front/rear. `rounds/stage-5.gltf` saved byte-equal to `candidate.gltf` (cmp verified); render viewed.

## Judge reviews

# Judge NJ31 — 92001135 Savin-Wilson House (separate critical judge, did not sculpt)
Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: A large open front porch and rear shed are invented to fill footprint protrusions absent from the 1989 photo, obscuring the documented cement-step entry.
footprintProblem: too-big
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 3.0 — two-story five-bay main block and lower south frame wing with end chimneys recognisable, but main depth 8.0 m vs text 20 ft and the added porch/shed volumes distort it. Openings 3.5 — regular five-bay rhythm, central door, gable attic windows and wing windows; photo shutters and five-light transom missing. Features 3.0 — belt course, brick cornice and three chimneys present; invented porch is not a documented feature. Materials 3.5 — whitewashed-brick palette, white frame wing and dark roof broadly correct. Footprint 2.5 — outline is oversize front/rear/depth versus nomination/photo, so filling it harms identity. Regularity: bays regular; silhouette sprawls beyond photo.
Identity: Building confident — exact Overture name 'Savin-Wilson House' and form match; footprint extent is not trusted.

## Re-judge NR26 — stage 5 (independent, did not sculpt/fix)
Re-judge scores: 4.0/4.0/3.5/3.5/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Overture outline remains oversize front/rear; the documented model correctly leaves those footprint-only protrusions empty, so footprint coverage is incomplete and wing depth/fenestration remain partly inferred.
footprintProblem: too-big
Justification: candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp) and rendered fresh; compared with cache-NC32 nomination text/photos and prior NJ31 HELD 3.1. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 4.0 — invented open front porch and rear shed removed, main block now documented 42x20 ft two-story five-bay gable form with lower south frame wing and end chimneys as in Photo p.1; no silhouette sprawl/regression. Openings 4.0 — regular five-bay front, central door with added five-light transom, dark ground-floor shutters, gable attic windows and wing windows; rear rhythm inferred. Features 3.5 — belt course, brick cornice, three chimneys and small cement stoop/steps now match text/photo instead of obscuring entry. Materials 3.5 — scored from sculpt.py palette/texture, not flat render: whitewashed-brick WALL [0.86,0.82,0.74] with brick texture, trim/white frame wing, dark asphalt roof [0.30,0.30,0.32]. Footprint 3.0 — front plane/length rooted in footprint and documented depth restored, but outline extent is still too big and not filled.
Identity: High confidence — exact Overture name 'Savin-Wilson House', form/photo/text converge; footprint extent not trusted.
