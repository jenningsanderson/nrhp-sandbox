---
nrhp_ref: '74000043'
name: Commandant's Residence, Quarters Number One, Fort Adams
state: rhode-island
county: Newport
city: Newport
address: Harrison Ave., Fort Adams
gers_id: 858c7c95-8c82-4dc4-90c1-5a7bd83d4d2f
overture_version: 2
status: finished
lon: -71.3419394
lat: 41.4714866
eave_height_m: 7.2
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000043
sculpt: sculpt.py
anchor:
  lon: -71.3419394
  lat: 41.4714866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000081785dbfe0d551c0ce82f52455bc444058ce39d3dfd551c08b6d52d158bc4440939e33b3e0d551c0556efd4f59bc4440ab3fc230e0d551c0cb6a15585bbc44407b174a81e0d551c030d461855bbc4440b749a01ce0d551c0188c5b165dbc4440c2da183be1d551c0b83b6bb75dbc4440f78e1a13e2d551c0a2a9e8595abc4440744ea214e3d551c0cce0deeb5abc44404a42226de3d551c019085d1d5bbc44402c4080b1e3d551c04f4f690e5abc4440a947bf22e4d551c0613024cc59bc444085121c4de4d551c09701672959bc4440d322916ce4d551c0b5beedae58bc4440fc5c2338e4d551c08654f60258bc4440a9a3e36ae4d551c0d339f53757bc44406ea873a0e2d551c02dfbbf3456bc444081785dbfe0d551c0ce82f52455bc4440
  bbox:
  - -71.3420669
  - 41.4713484
  - -71.3417862
  - 41.47161
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: 5b4c3f3c-ae3e-4cf8-b4d9-3a3fbb14dbab
  rejudge_agent: 2cd07ea6-939f-4e85-aa03-bfd0a5c31392
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000043 — Commandant's Residence, Quarters Number One, Fort Adams

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round). Stage-5 = candidate (sha256[:16] d4139d311e8d4320), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-5.gltf`). Facade renders (S/E/N/W + iso) compared with
nomination photos/text. **Sculptor fix round only — awaiting independent
re-judge; no score claimed.**

## Stage-5 fix round

- East sun porch glazed in detailed grid units on south/east/north faces (photo 1), no longer a blank dark block; large central cross-gable built with arched window and Stick bargeboard strips, hooded central second-storey window added; three tall corbelled brick chimneys (plus ell chimney), dentilled cornice, piazza brackets/rails; rear ell and side walls fenestrated at documented rhythm.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- 1872-73 two-storey clapboard house, high mansard roof, mansarded rear ell; main block three bays wide, two deep; semi-octagonal bay full height on west side; piazza on three principal elevations, chamfered/braced posts, flat roof, east end enclosed as glassed sun porch; modillioned/dentillated cornice at mansard skirt, heavy moulded curb at deck, Stick Style bargeboards on dormers; three brick chimneys with raised panels/corbel belts plus ell chimney; symmetrical three-bay south elevation, central entrance, hooded central second-storey window, central cross-gable; regular fenestration, equal openings, 2/2 sash dormer/second floor, tall first-floor windows to floor, some French doors. Photo 1 south facade viewed and matched.

## Match decision

Chosen candidate score 25.1 at 14.9 m, area 367 m2, name 'Eisenhower House' (the nomination's common name for the Commandant's Residence); nearest<=25 m convergence, assumptive flagged in held_reason. 52 m2 candidate rejected as outbuilding.
Chosen GERS 858c7c95-8c82-4dc4-90c1-5a7bd83d4d2f (Overture version 2, score 25.1, distance 14.9 m, area 367.0 m2).
Anchor = footprint ring vertex-mean (-71.34193945, 41.47148665), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 7.2 m / mansard top 10.9 m from documented two storeys plus high mansard; Overture height 6.8 m is eave-level.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 74000043 Commandant's Residence, Quarters Number One, Fort Adams

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-74000043.png`
(az 0/90/180/270 + iso). Candidate sha256
631a5b7aa058f2ec43223c15717b238929beda3f2bb914ea0f0f75f4b76ddcf9 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: East glassed sun porch is a blank dark block and the large central cross-gable/hooded central window of photo 1 are weak/absent, so the south front loses its signature centre
footprintProblem: none

## Identity assessment

Assumptive-nearest identity accepted: candidate named 'Eisenhower House' is the nomination's common name for the Commandant's Residence, 14.9 m/367 m2, with mansard+ell+piazza plan convergence; 52 m2 outbuilding correctly rejected. Name convergence removes wrong-building doubt; anchor still unverified, footprint_problem none.

## Per-category justification

- Massing/roof: two-storey mansarded main block, mansarded rear ell, semi-octagonal west bay and three-sided piazza read well; mansard deck very flat/large, rear ell walls blank and bulky.
- Openings/bays: symmetrical three-bay south front, dormers and tall first-floor openings match photo 1; hooded central second-storey window missing, east sun-porch glazing absent, rear/side fenestration sparse.
- Features: piazza posts/roof present; Stick bargeboards, modillion/dentil cornice, braced posts and three tall panelled brick chimneys (photo) reduced to stubs/bands.
- Materials/color: explicit clapboard [0.94,0.92,0.86], roof [0.36,0.38,0.42], trim [0.97,0.96,0.93] plausible; chimneys near-black not brick.
- Footprint fit: follows 367 m2 footprint including ell/piazza; no documented inset needed or inflation seen.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Glaze east sun porch with grid windows as photo 1; build central cross-gable with arched window and hooded central second-storey window.
2. Raise three brick chimneys with corbel belts; add Stick bargeboard/cornice detail.
3. Fenestrate rear ell/side walls; reduce blank piazza-end block.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 d4139d311e8d432012643c3c8228a8c661ca61727555a4c174ad71dfe0e08a5e). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-74000043.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: North/rear elevation of the main block is still a large largely blank wall and the mansard deck reads flat and oversized against photo 1
footprintProblem: none

- Massing/roof: two-storey mansarded main block, mansarded rear ell, semi-octagonal west bay and three-sided piazza read well; central cross-gable now gives the south front its signature centre.
- Openings/bays: symmetrical three-bay south front with dormers, tall first-floor openings and hooded central second-storey window matches photo 1; east sun porch glazed in grid units on S/E/N faces, no longer a blank dark block; rear/side fenestration improved but north main wall sparse.
- Features: cross-gable arched window with Stick bargeboard strips, three tall corbelled brick chimneys plus ell chimney, dentilled cornice, piazza brackets/rails all legible.
- Materials/color: clapboard is a valid plain_texture kind and courses render; white wall [0.94,0.92,0.86], slate roof/glazing, brick accent photo-consistent.
- Footprint fit: 'Eisenhower House' named footprint incl. ell/piazza followed, no inflation, anchor unverified.
- Regression/detail: vs stage-3 iso, sunporch glazing/cross-gable/chimneys improve with regular openings; no irregular overlapping detail or invented silhouette.
