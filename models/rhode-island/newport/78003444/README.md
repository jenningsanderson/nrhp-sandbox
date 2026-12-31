---
nrhp_ref: '78003444'
name: Oak Glen
state: rhode-island
county: Newport
city: Portsmouth
address: 745 Union St.
gers_id: 7cad1dc1-51a9-4e5d-be8e-e0e664cfa0d8
overture_version: 4
status: held
lon: -71.2812822
lat: 41.5592822
eave_height_m: 6.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003444
sculpt: sculpt.py
anchor:
  lon: -71.2812822
  lat: 41.5592822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f5b3a217ffd151c030dba91496c744409b7faac0ffd151c01e9eca0e96c744402a3a92cbffd151c01d64480499c744402f50526001d251c0d06adcf698c744404792205c01d251c08f39cfd897c744403b2982ee01d251c012bcc6d397c74440cfd14fdd01d251c06dffca4a93c74440fbb8910dffd151c0b5f3476293c74440f5b3a217ffd151c030dba91496c74440
  bbox:
  - -71.2813679
  - 41.5591825
  - -71.2811922
  - 41.5593572
publishable: false
held_reason: assumptive match score 21.1 dist 18.9m T-plan convergence; identity provisional
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive match score 21.1 dist 18.9m T-plan convergence; identity
    provisional
  sculptor_agent: bb6ce746-164c-435f-ad13-09af9a90c3cd
  judge_agent: 537bd097-ff0d-4c95-9a9f-4c2443c757eb
  fix_agent: 41ed7b37-eb52-42b1-bfab-9f89f16f4b88
  rejudge_agent: 243104d3-fb2e-44f7-92a0-212595d4d2d5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003444 — Oak Glen

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (judge fix round), `stage-7.gltf`
(re-judge fix round), `stage-9.gltf` (re-judge fix round; candidate =
stage-9, no stage-6/8 models -- re-judge gates).
Stage-9 = candidate, verified standalone rerun exit 0, sha256[:16] decfb9e4aa49d6e7.
Facade render `render-facade.png` (z-buffer, Oak Glen SW) compared
with nomination photos; `render.png` is the same stage-9 facade render.
**Stage-9 fix round applied; awaiting independent re-judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Oak Glen c.1870s white-painted wood frame, clapboard front section, shingled older rear ell, T-shape, high brick basement; south two-story front high gambrel almost mansard with jerkinhead ends, three-bay main front, two large peak-roofed cross gables flanking small hip dormer, single first-story windows flanking central entrance with peak-roofed portico, stick-style plank corner/horizontal boards, louvered blinds, 6/6 sash, tall glazed oak door with sidelights; older 1.5-story gabled ell with dormers and one-story sitting porches both sides with chamfered piers/brackets and sawn railings. Photo1 from southwest shows steep cross gables, dark shutters, brick chimney.

## Match decision

Chosen 7cad1dc1 v4 score21.1 dist18.9m area225.7m2 nearest footprint, T-plan (south front block + north ell) matches text; assumptive nearest<=25m convergence, flagged provisional.
Chosen GERS 7cad1dc1-51a9-4e5d-be8e-e0e664cfa0d8 (Overture version 4).
Anchor = footprint ring vertex-mean (-71.28128224, 41.55928219), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor palette in `sculpt.py`,
   panelized walls (1.1 m), openings proud; Front eave 6.0m/ridge 9.8m from two-story gambrel/mansard text+photo (Overture h7.44 between); ell lower.
5. Stage-5 judge fixes: true two-pitch gambrel-almost-mansard profile lofted through clipped end profiles (jerkinhead ends; was plain steep gable), jerkinhead ell end, fenestrated front-block end walls and ell north end (inferred rhythm, labelled inference — unseen in photos), shingled ell in trim tone vs clapboard front (valid clapboard texture), legible stick plank corner/horizontal/vertical boards and vergeboards with cutout teeth, hip centre dormer, brick-tone basement/chimneys, proud 6/6 sash with glazing bars. Identity/footprint/anchor unchanged (unsure-match retained).
9. Stage-9 re-judge fixes (candidate): front (and end-wall) sash TALL NARROW louvered 6/6 -- 0.68x1.75 m, thinner muntins/casing, not wide square checkerboard grids; shutters CONTINUOUS solid dark blinds with a single mid-rail (segmented trim slat lines removed); high brick basement CONTINUOUS across the front -- plinth bands + water table on the projecting cross gables at the same 1.12 m height as the recessed centre front, subtle mortar coursing (bold stripes removed), glazed basement lights on both cross-gable faces and the centre front either side of the steps. Identity/footprint/anchor/GERS unchanged (unsure-match retained).
7. Stage-7 re-judge fixes: front sash/entrance at documented scale -- single shuttered 6/6 sash (0.88x1.5 m, narrow louvered blinds, true 2x3-per-sash muntins, mid-tone glazing material split from blinds) and a single fully-glazed oak door with small square panes + narrow sidelights (was overscaled black grids/double door); ell sitting porches with chamfered (octagonal) piers, angular brackets to a beam, fascia-edged roof and sawn vertical-boarding railing (was roof slabs); high brick basement in brick material with mortar coursing, water table and glazed basement lights front/sides/rear; taller brick chimneys; shingled ell in shingle tone. Identity/footprint/anchor/GERS unchanged (unsure-match retained).
Gaps/inference: unseen elevations follow documented rhythm (labelled
inference where fenestrated without photo evidence); fine ornament is
proud bands/blocks/strips at signature scale. Held, publishable false,
awaiting independent re-judge.

## Judge reviews

# JUDGE — 78003444 Oak Glen (Newport N8, independent judge, stage-3 gate)

Final scores: M/O/F/Mat/FP = 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Signature high gambrel-almost-mansard front roof rendered as plain steep gable; jerkinhead ends absent
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Method: candidate = stage-3 (e0f6e31f…); README + Section 7/photos read; own z-buffer renders vs photos. Judge did not sculpt this.

Identity: provisional convergence accepted, not proven — nearest footprint 18.9 m, score 21.1, T-plan (south front + north ell), 225.7 m2 match text; no name/address corroboration, so a similar neighbouring T-plan house cannot be fully excluded. Neighbour risk low-moderate, successor risk low; retain unsure-match.
Massing/openings/features: south front reads well — two peak cross gables, central dormer, 3 bays, portico, dark shutters; ell dormers + both side porches. Gambrel/mansard curvature is a straight gable plane (README-noted approximation, still largest discrepancy); front-block end walls and ell north end largely blank.
Materials/footprint: explicit white/dark palette, brick basement/chimneys; shingled ell not distinguished. Cross-gable/porch projections extend beyond ring; identity assumptive (FP 3).
Stage-5 fix list: (1) two-pitch gambrel/mansard roof + jerkinheads; (2) end-wall/ell-end windows; (3) shingle tone on ell; (4) legible stick plank boards.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30 (massing/openings/features/materials/footprint)
Verdict: HELD
Largest discrepancy: Front single sash and entrance rendered as overscaled black multi-pane grids/double door, dwarfing the documented three-bay front
footprintProblem: unsure-match

Method: candidate = stage-5 verified sha256 5890f63690d9c092… (identical hashes); README stage-5 notes checked against own z-buffer facade renders (az 0/90/180/270, low + elevated) vs nomination photos/text and stage-3 for regression. Judge did not sculpt or fix this.
Massing/features: stage-5 fix is real — side elevations now show a true two-pitch gambrel-almost-mansard profile with clipped jerkinhead ends, hip centre dormer, two peak cross gables, portico, legible stick plank boards, ell dormers and side-porch roofs/rails; no regression vs stage-3. Ell porches still read as roof slabs without chamfered piers/brackets, and chimneys are stunted vs the tall brick stack in photo 1.
Openings/materials: end walls and ell end now fenestrated (inferred rhythm), proud glazing bars throughout, shingled ell in a darker trim tone vs clapboard front, white/dark palette correct; but front windows merge sash+shutters into huge black grids and the door/sidelights into a black double slab, unlike the single shuttered sash in the photos. Basement reads brown patches, not high brick.
Identity/footprint: no new evidence; assumptive nearest-footprint convergence retained, FP capped at 3, unsure-match retained.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40 (massing/openings/features/materials/footprint)
Verdict: HELD
Largest discrepancy: Front sash still reads as wide square checkerboard grids with segmented black shutters, and the high brick basement is discontinuous striped patches on the front, vs tall narrow shuttered 6/6 sash and a continuous high brick basement in text/photo
footprintProblem: unsure-match

Method: candidate = stage-7 verified sha256 499c12047be6a1a4… (candidate and rounds/stage-7.gltf identical, matching README rerun claim; sculpt not rerun by judge); README stage-7 notes checked against own z-buffer facade renders (S/N/E/W low + iso SE/NW/NE/SW, cache-newport-8/rejudge-stage7) vs nomination photos/text and stage-5 for regression. Judge did not sculpt or fix this.
Massing/features: no regression — two-pitch gambrel-almost-mansard with jerkinhead ends, two peak cross gables flanking hip dormer, portico, stick plank boards, ell dormers retained; stage-7 ell sitting porches now legible with chamfered piers, angular brackets to a beam, fascia roof edge and sawn vertical-boarding railing on both sides; chimneys taller, closer to photo 1 stack.
Openings/materials: single fully-glazed oak door with small square panes and narrow sidelights is now correct and to scale (was black double slab); glazing is mid-tone split from blinds. But front sash glazing blocks remain near-square/wide with black segmented shutter blocks, not the tall narrow louvered-blind 6/6 of the photo; basement brick coursing reads as bold horizontal stripes, discontinuous across the front (corner/centre patches only, no visible glazed basement lights there), though continuous on sides/rear; shingled ell tone distinguished from clapboard front.
Identity/footprint: no new evidence; assumptive nearest-footprint convergence retained, FP capped at 3, unsure-match retained.

## Independent re-judge — stage-9
Re-judge scores: 3.5/4/3.5/3.5/3 = 3.50 (massing/openings/features/materials/footprint)
Verdict: PASS
Largest discrepancy: Cross-gable triangles remain tall blank cream planes merging into the dark main roof, with stick verge/plank boards faint cream-on-cream; front basement lights are inference, as the text calls the high basement well lighted at the rear on the sloping grade
footprintProblem: unsure-match

Method: candidate = stage-9 verified sha256 decfb9e4aa49d6e7… (candidate and rounds/stage-9.gltf identical, matching README rerun claim; sculpt not rerun by judge); README stage-9 notes checked against own z-buffer facade renders (S/N/E/W low + iso SE/NW/NE/SW, cache-newport-8/rejudge-stage9) vs nomination photos/text and stage-7 for regression. Judge did not sculpt or fix this.
Massing/features: no regression — two-pitch gambrel-almost-mansard with jerkinhead ends, two peak cross gables flanking hip dormer, portico with glazed oak door/sidelights, ell dormers, chamfered-pier sitting porches with brackets and sawn railing, and brick chimneys retained and legible in iso views.
Openings/materials: stage-9 fixes are real — front and end-wall sash are now tall narrow 6/6 with continuous solid dark louvered blinds (single mid-rail, segmented slat blocks gone), matching photo 1 proportions; the high brick basement is now continuous across the projecting cross gables and recessed centre front at one height, with subtle coursing and glazed basement lights on both cross-gable faces and either side of the steps. Shingled ell tone remains distinguished from the clapboard front. Front basement lights are not directly photo/text-confirmed (see largest discrepancy), so materials stop at 3.5.
Identity/footprint: no new evidence; assumptive nearest-footprint convergence retained, FP capped at 3, unsure-match retained. Pass bar met exactly (mean 3.50, no category < 3, footprint 3).
