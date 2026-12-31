---
nrhp_ref: '93001182'
name: Wilson--Winslow House
state: rhode-island
county: Kent
city: Coventry
address: 2414 Harkney Hill Rd.
gers_id: dccdcf7d-1184-4750-b72b-5087f8c4d463
overture_version: 4
status: finished
lon: -71.67845455
lat: 41.68602048
eave_height_m: 6.1
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001182
sculpt: sculpt.py
anchor:
  lon: -71.67845455
  lat: 41.68602048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003eb14e956feb51c032c04f66cdd74440c944a56c6ceb51c0ea27f796cdd74440ce609d746ceb51c03791f4c4ced7444071ac8bdb68eb51c02bb528fdced74440ad6818e368eb51c0362f9809d0d7444076d954826aeb51c0c5bb6df0cfd74440e73576896aeb51c0303e16ecd0d74440f9b4d48b6beb51c0240626dcd0d744407016e5886beb51c060387c77d0d744409de799a86feb51c03058bb37d0d744403eb14e956feb51c032c04f66cdd74440
  bbox:
  - -71.6786901
  - 41.6859558
  - -71.678275
  - 41.6860633
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 93001182 — Wilson--Winslow House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Wilson-Winslow ca.1812: 2.5-story wood clapboard post-and-beam, granite ashlar foundation, facing south, main five bays x two bays, 1-story two-bay west addition (1950s bow/screened porch rear), 1.5-story ell east approx20x17ft, attached outbuildings/barn east, pedimented centre entrance fluted pilasters semicircular fanlight dentils, 12/12 sash splayed lintels first floor, dentil eaves cornice mitred around 2nd windows, centre chimney. Photo ph-01 south front+west side: paired windows, dark door, large chimney, west addition left, barn right.

## Match decision

Chosen dccdcf7d score90 point-in-footprint dist0 area241.8, long string main+west addition+east ell+barn converges. Identity: confident, merged complex; barn modelled lower east.
Chosen GERS dccdcf7d-1184-4750-b72b-5087f8c4d463 (Overture version 4, score 90.0,
dist 0.0m, area 241.8m2). Anchor = footprint ring vertex-mean
(-71.67845455, 41.68602048), never the NRHP point (-71.67861034199996, 41.68601485000005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.1m/ridge 8.8m 2.5 stories; Overture h4.70 under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.10): main block shortened to footprint step u=-3.4 at full depth, u-3.4..6.6 reassigned to east ell at ell height/depth (north bump u1.5..6.6/v3.1..4.5 only, per footprint); main facade re-spaced as five bays (paired windows + central door u=-7.95, chimney/pilasters/pediment re-centred), ell upper windows added; west bow/screened porch modelled at rear of west addition (glazed cylinder, base and flat cap), splayed lintels on main first floor, barn upper windows; accent granite grey-brown, glass dark. Regression check: west addition, ell/barn string, dentil cornice and centre chimney retained; no footprint overfill southeast of main block; windows regular. Candidate = rounds/stage-5.gltf, rebuilt exit 0 and rendered; awaiting re-judge.

## Judge reviews

# Judge review — 93001182 Wilson--Winslow House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-1 south front/west side, ph-2 rear/
east), README, `sculpt.py`, and `judge-render.png` rendered from
`candidate.gltf` (= `rounds/stage-3.gltf`, md5 identical) with
`pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: The main block extends about 4.9 m too far east at full depth, overfilling the footprint southeast of the house, so the five-bay main block reads as a long six-window block
footprintProblem: partial

## Per-category justification

- Massing/roof 3/5: 2.5-story main block with gable roof (eave 6.1 m, ridge
  8.8 m), one-story west addition, 1.5-story east ell and lower attached barn
  follow the documented string of buildings in ph-1/ph-2. Deduction: main
  block (u -12.5..1.5, v -6.5..3.1; 14.0 x 9.6 m) is too long for a
  five-by-two-bay house; west addition hip roof does not match the bow/
  screened-porch form in ph-2.
- Openings/bays 3/5: Paired windows flank the central door on both floors,
  side walls have three bays, west addition three front windows, ell and barn
  have regular windows/doors. Deductions: main facade has six windows plus
  door per floor, not five bays; right pair (u -0.4, 1.0) crowds the east
  corner with a large gap from the door; ell upper floor and barn upper walls
  are blank.
- Features 3.5/5: Pedimented centre entrance with pilasters, arched fanlight,
  dentil brackets/band, large centre chimney and steps are present.
  Deductions: splayed lintels absent; west bow window/screened porch absent;
  barn is a plain gabled block with three windows and an end door.
- Materials/color 3.5/5: White clapboard, dark roof and brown-red chimney/
  foundation accent match the photos in value. Deduction: granite ashlar
  foundation is a uniform brown band.
- Footprint fit 2.5/5: Footprint (u -19.5..14.9, v -6.5..4.5, u at 2 deg)
  steps back at u -3.4 from v -6.5 to v -2.4, but the model main block keeps
  full depth to u 1.5, overfilling roughly u -3.4..1.5, v -6.5..-2.4
  (~20 m2) outside the footprint. West addition, ell and barn otherwise
  follow the footprint string. Identity itself is confident
  (point-in-footprint, score 90).

## Identity assessment

Confident merged-complex match: long string main + west addition + east ell +
barn converges with text and both photos. The defect is decomposition of the
merged footprint (main block too wide), not wrong identity.

## Regression/detail check

Stage 1 massing -> stage 2 openings/chimney -> stage 3 bands/brackets/
pilasters/pediment: no regression; windows stay regular rectangles. The
six-window facade is a stage-1/2 decomposition defect, not stage-3
over-complication. Silhouette: centre chimney correct, no spire/finial
confusion.

## Concrete fix instructions (fix round)

1. Shorten the main block eastward to the footprint step (about u -3.4 at
   full depth) and reassign u -3.4..1.5 to the east ell at ell height/depth.
2. Re-space the main facade as five bays (paired windows + central door)
   within the shortened block; add ell upper windows.
3. Model the west bow/screened porch and splayed lintels; recolour
   foundation to granite grey.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: East ell and barn read as one long roofed string dominating the shortened main block; west bow/screened porch is at the rear and does not read as in ph-1
footprintProblem: none

Massing/roof 3.5: main block shortened to footprint step u=-3.4, reassigned depth at ell height; ell/barn string bulky. Openings 3.5: five-bay main facade re-spaced, ell/barn upper windows added, regular rhythm. Features 3.5: bow/screened porch, splayed lintels, pediment/fanlight/dentils/centre chimney. Materials 3.5: white clapboard/dark roof, granite grey-brown accent. Footprint 4: prior southeast overfill removed, string follows footprint, confident identity. Regression: no regression; west addition, dentil cornice and chimney retained.
