---
nrhp_ref: '73000523'
name: Lesley-Travers Mansion
state: delaware
county: new_castle
city: New Castle
address: 112 W. 6th St.
gers_id: bae26296-99b3-43af-a9e1-b68432b38255
overture_version: 2
status: held
lon: -75.56962385882353
lat: 39.660742505882354
eave_height_m: 7.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000523
anchor:
  lon: -75.56962385882353
  lat: 39.660742505882354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000033880fec78e452c0f62a8df392d443404e243db173e452c0939f9e888fd44340b31a5c8473e452c0b6d1a52490d443400cc2813573e452c0daef3fe88fd44340d1c0d9f772e452c0802e75eb90d44340adb9484673e452c0bc18141791d4434024ed461f73e452c0df4a1bb391d44340b300b73874e452c07f564f9c92d443407111291774e452c0679eb70c93d4434024d3a1d373e452c0fc2f7ce992d44340011764cb72e452c05455682096d44340a7b1bd1674e452c04e64e60297d4434006a051ba74e452c067c691bd94d44340be045db175e452c0546f0d6c95d4434035385b8a75e452c0b35da10f96d4434034d3629577e452c0a1ec777297d4434033880fec78e452c0f62a8df392d44340
  bbox:
  - -75.5698805
  - 39.6606303
  - -75.5695065
  - 39.6608718
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000523 — Lesley-Travers Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'five-bay, center-entry structure, to which are joined several appendages and wings'; 'executed in a Gothic Revival vocabulary'; 'walls, laid in common bond brick with flush joints, were intended to receive paint'; 'door and window jambs are splayed, the entrance doors have arched heads'; 'windows are framed by cast-iron sills and hood mouldings'; 'Sheathed in slate shingle the roof is trimmed with tin gutters, ridges, and valleys'; 'stone foundation walls faced with brick'. Photos viewed: front three-quarter with tall square tower with steep pyramidal slate cap and dormerlets, steep cross-gables with decorative bargeboards/finials, one-story bay window at one end, two-story wing at the other with regular sash, arched entrance porch.

## Match decision

Top candidate chosen: exact name, point-in-footprint, score 115. Identity confident. Footprint is a large merged mansion plan (483 m2) with appendages; decomposed into east Gothic block, west wing, rear (SW) wing and bay; tower placed at the junction on the NE front face per photos (tower does not protrude in outline, so its exact plan position is inferred). Front taken as the +v (NE) face so bay/tower/wing read left-to-right as in photos.

Chosen GERS bae26296-99b3-43af-a9e1-b68432b38255 v2, score 115.0, dist 0.0 m,
area 483.4 m2, Overture height 4.576770305633545, name 'Lesley-Travers Mansion',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Lesley-Travers Mansion'"]. NRHP point [-75.56957151799998, 39.66076612100005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.56962385882353, 39.660742505882354), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: East block u-9.8..2.1 v-0.9..9.3, west wing u2.1..19.7 v-7.3..9.3, rear wing u-5.4..2.1 v-13..-0.9, bay u-11.6..-9.8 v3.5..7.2, tower u-1..3.5 v5..9.3 to 12.6 m with steep pyramidal (hip-form) cap to 16 m; steep slate gables/hip, Gothic-arch windows, arched door, finials, chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   chimneys/dormers/porches as documented; lettering not modelled.
   Stage-3 saved from the final build, so stage-3 = candidate exactly.

Heights: eave 7.2 m, total 16.0 m. Eave 7.2 m (two tall stories), tower pyramid top 16.0 m from photo proportions; Overture height 4.58 m is far below the tower/ridges and not used.

## Uncertainties

Unseen elevations follow the documented bay rhythm. Inferred block splits,
porch projections beyond the outline, and any tower/split positions noted in
the match decision are labelled inferences, not surveyed fact. Anchor
unverified. Held pending independent judge.

5. Stage-5 fix (judge HELD 2.90; largest discrepancy: tower/cross-gables
   swallowed by merging roofs): roofs de-merged — east block now a steep
   front-facing cross-gable (ridge along v, 11.2 m) with bargeboards, finial
   and gable window; west front wing a lower plain gable (8.9 m) with three
   regular front bays; footprint rear zone dropped to low appendages instead
   of the near-square hip. Tower raised to 13.6 m walls with a true steep
   pyramid cap to 17.4 m (finial 17.6 m) so it stands clear of all ridges.
   Bay widened (v 2.9..7.7, three arched windows), chimneys reseated on
   ridges with embedded bases, hood-moulding string course added. Render
   checked vs nomination photos: tower/pyramid and cross-gable now read.
   `rounds/stage-5.gltf` = candidate (byte-identical).

## Judge reviews

# Judge review — 73000523 (Delaware New Castle tranche NJ7, wave 2)

Separate critical judge; did not sculpt this model. Evidence: README.md, sculpt.py,
cached nomination Text/Photos PDFs (cache-NC8), and candidate.gltf rendered with
pipeline/render_gltf_png.py into judge-scratch-NJ7/73000523-render.png.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2.5/3.0/2.5/3.5/3.0 = 2.90
Verdict: HELD
Largest discrepancy: Tower and steep cross-gables are swallowed by oversized merging hip/gable roofs; the defining pyramidal tower cap does not read in the render.
footprintProblem: merged

## Justification
Massing/roof 2.5: east block, west wing, rear wing and bay are present, but the west wing is a near-square 17.6x16.6 m hip-roofed block and the intersecting roofs bury the square tower (walls to 12.6 m, cap to 16 m in code) that dominates both nomination photos; steep Gothic cross-gables/bargeboards are largely absent. Openings/bays 3.0: arched east/tower openings and regular west sash are plausible, but the front does not read as the documented five-bay center-entry composition and the one-story bay is far narrower than the wide bay in photos. Features 2.5: finials, entrance hood and bands are token; chimneys sit detached/floating above roof edges in the render, hood mouldings/bargeboard ornament missing. Materials/color 3.5: pale painted-brick tone and dark slate are broadly right. Footprint fit 3.0: exact-name point-in-footprint match, but the 483 m2 merged mansion outline decomposition and tower position are inferred and modelled boxes slightly overfill it.

Identity confidence: high — exact Overture name 'Lesley-Travers Mansion', point-in-footprint, score 115; uncertainty is internal decomposition, not identity.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/3.5/3.0 = 3.20
Verdict: HELD
Largest discrepancy: West wing and rear appendages remain plain bulky gabled masses and the documented five-bay center-entry front still does not read.
footprintProblem: merged
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); rendered to judge-scratch-NR5/73000523.png and compared with cache-NC8 nomination photos. Stage-5 fix addressed the prior largest discrepancy: tower raised with true steep pyramid cap now stands clear of ridges, east block is a steep front cross-gable, bay widened with three arched windows, chimneys reseated on ridges — no regression in openings regularity. Remaining: west two-story wing is a plain near-blank gabled block versus the regular sash wing in photos, rear low appendages still merge into large roof masses, bargeboard/finial/hood-moulding detail is token and tower-cap dormerlets absent, front composition is not five-bay center-entry. Materials pale painted brick/dark slate broadly right. Footprint exact-name point-in-footprint but 483 m2 merged outline decomposition/tower position inferred. Identity: high, exact name 'Lesley-Travers Mansion', score 115.
