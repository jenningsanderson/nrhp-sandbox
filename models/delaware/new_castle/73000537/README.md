---
nrhp_ref: '73000537'
name: Augustine Beach Hotel
state: delaware
county: new_castle
city: Port Penn
address: 1919 Augustine Beach Rd.
gers_id: b1c97d09-5a4f-4869-a14e-fc993ff11eb8
overture_version: 3
status: finished
lon: -75.57952298181819
lat: 39.50774411818182
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000537.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000537.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000537
anchor:
  lon: -75.57952298181819
  lat: 39.50774411818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a1342fe216e552c0a1b54714ffc04340a6304a2b19e552c0893f2f8100c14340407f468e19e552c0ef80a1fdfec04340d68c0c7217e552c066fff27ffdc043403bf6589f17e552c002b04b9efcc043403c3e100f17e552c09d18ed4cfcc04340cade52ce17e552c0f855b950f9c043404fe0e70915e552c0f8ffcc7bf7c04340afdaeb9312e552c071732a1900c143402a919fe815e552c0ab0fda6102c14340a1342fe216e552c0a1b54714ffc04340
  bbox:
  - -75.5796848
  - 39.5075526
  - -75.5792589
  - 39.5078852
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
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

# 73000537 — Augustine Beach Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

2016 additional documentation Sec.7 (Text pp. Sec.7 pp.4-8) + 1973 text + Photos pp.1-2 viewed. 'two-and-a-half-story, six-bay, brick section (c.1816)' + 'one-story, four-bay shingle-sheathed, frame dance hall addition (c.1870)'; 'full-length porch, one story with a hipped-roof' with seven chamfered columns; door 'fourth bay from the south'; 'two gabled dormers' front and rear; dance hall 'three gables' with gable widths 22ft1/18ft5/20ft5 on NE elevation, cedar shakes, corrugated metal roof, raised first floor; 'two-story, brick flounder service ell' to NW with sloping roofline; SW gable 3 bays + attic 3 windows + fanlight; one surviving large chimney. Photo p.1 front (SE) + SW gable, p.2 north side triple gables + flounder ell.

## Match decision

Top candidate accepted: name 'Augustine Tavern' (current bar use), point-in-footprint, score 104.9. Footprint 659 m2 is the whole complex (brick main + dance hall + flounder ell + porch), modelled as those three phases; no separate dependency modelled.
Chosen GERS b1c97d09-5a4f-4869-a14e-fc993ff11eb8 v3, score 104.9, dist 0.0 m,
area 659.0 m2, Overture height 5.488673686981201, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Augustine Tavern', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.59 'Augustine Tavern'"]. NRHP point [-75.57937084399998, 39.507718117000024] (never the anchor).
Anchor = footprint ring vertex-mean (-75.57952298181819, 39.50774411818182), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Brick main u[-15,1] v[-15,-2] (u=NE along SE front, v=NW), dance hall u[1,16.8] v[-15,1.7] as three gable sections along v, flounder ell u[-4.4,4.2] v[-2,14.6] shed roof sloping NE-high to SW-low, porch v[-17.3,-15] across front with columns/benches.

1. Massing (stage-1): footprint-rooted volumes and roof forms per evidence above.
2. Openings/features (stage-2): doors/windows/bays per Section 7 and photos.
3. Materials/refinement (stage-3 = candidate): palette/texture (brick), bands,
   chimneys/dormers/porch detail as documented.

Heights: eave 8.2 m, total 11.2 m. Brick eave 8.2/ridge 11.2 m: first floor raised 5ft10in (2016 Sec.7), 2.5 stories, Photos pp.1-2 proportions; dance hall eave 5.4, flounder ell to 7.0. Overture height 5.49 m is below brick ridge, not total.
Uncertainties: Split between brick main and dance hall at u=1 and ell junction inferred from footprint notches + gable widths; porch continuation across dance hall front follows Photo p.1 (2016 text says porch spans Period I); rear openings irregular per text, approximated; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round NF9)
Judge HELD (3.3): dance-hall triple roofs and flounder-ell shed roof
overscaled/tall vs the low one-story dance hall and ell in Photos
pp.1-2; cedar-shake dance hall same beige as whitewashed brick.
Fix: dance hall lowered eave 5.4->4.3 m, ridge 7.3->5.9 m, front/NE
windows and vents lowered to match; flounder ell lowered walls
5.6->4.9 m, shed roof 7.0->6.0 m, upper windows lowered; front porch
now steps down over the dance hall (hip 3.6/4.2 m, columns to match)
instead of one tall hip across both phases. Palette differentiated:
whitewashed brick wall lightened to [0.87,0.83,0.75] with wall
baseColorFactor set (lightened texture, no double-darkening) so it
reads in render, dance-hall walls/gables in dark weathered cedar
shake (accent [0.24,0.19,0.15], Photo p.2 near-black gables) vs dark
grey roofs and cream trim. SW gable crowding fixed to the documented
3 bays (door centre, no overlapping fourth window). Regression:
six-bay front, dormers, chimney, footprint/GERS/anchor unchanged; no
complexity added without photo/text evidence. Rendered with
pipeline/render_gltf_png.py and viewed vs Photos pp.1-2: triple
dance-hall roofs now sit well below the brick eave, dark shake band
reads under the stepped porch, ell subordinate. candidate.gltf
rebuilt no-args, copied byte-identical to rounds/stage-5.gltf
(cmp verified).

## Judge reviews

# Judge NJ11 — 73000537
Final scores: 3.5/3.0/3.5/3.0/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Dance-hall triple roofs and flounder-ell shed roof are overscaled/tall versus the low one-story dance hall and ell in Photos pp.1-2.
footprintProblem: none
Identity confidence: High — exact 'Augustine Tavern' name, point-in-footprint, 659 m2 complex matches brick main + dance hall + ell + porch phases.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: all three phases, porch and dormers present, but dance hall (eave 5.4/ridge 7.3) reads as three large overlapping roofs and ell shed dominates rear. Openings: six-bay front/door and SW attic/fanlight coded, yet render shows only four clear upper front bays and SW lower openings crowd beyond documented three bays. Features: hip porch/columns, two front+rear dormers, chimney present. Materials: pale whitewashed brick plausible, but cedar-shake dance hall is same beige as brick, not dark shingle. Footprint: fills complex, split at u=1 inferred.
Separate critical judge; did not sculpt. Compared README/sculpt.py, cached nomination text/photos (cache-NC9), and render in judge-scratch-NJ11/73000537.png. Pass bar mean>=3.5, no category <3, footprint>=3.

# Re-judge NR10 — 73000537 (stage-5)
Re-judge scores: 4.0/3.5/3.5/4.0/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Dance-hall triple roofs still read as broad overlapping slabs and the flounder-ell shed roof remains a large rear triangle, though both are now subordinate to the brick main.
footprintProblem: none
Identity confidence: High — 'Augustine Tavern' name, point-in-footprint, 659 m2 complex = brick main + dance hall + ell + porch.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 fix verified in render judge-scratch-NR10/73000537.png vs Photos pp.1-2 (cache-NC9): dance hall eave 4.3/ridge 5.9 and ell to 6.0 now sit well below brick eave 8.2/ridge 11.2, porch steps down over dance hall; no regression — six-bay front/door fourth from south, SW gable now documented 3 bays + attic/fanlight, two front+rear dormers, chimney, hip porch/columns retained. Materials judged on palette/baseColorFactor, renderer beige not penalised: wall whitewashed brick [0.87,0.83,0.75] vs accent dark cedar shake [0.24,0.19,0.15] vs roof [0.35,0.33,0.32], matching white main/dark dance hall in photos. Footprint fills complex; main/dance-hall split at u=1 inferred. candidate.gltf byte-identical to rounds/stage-5.gltf. Separate judge; did not sculpt/fix. Pass bar mean>=3.5, none<3, footprint>=3.
