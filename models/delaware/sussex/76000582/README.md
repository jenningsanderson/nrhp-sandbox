---
nrhp_ref: '76000582'
name: Indian River Life Saving Service Station
state: delaware
county: sussex
city: Bethany Beach
address: N of Bethany Beach on DE 14
gers_id: 6bfa792c-b16a-40d1-871f-c1eebd20d975
overture_version: 1
status: finished
lon: -75.06698772
lat: 38.633798739999996
eave_height_m: 3.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000582
anchor:
  lon: -75.06698772
  lat: 38.633798739999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000c8467b174ac452c0424c78f8215143408ce3761e4bc452c078d503e621514340279133034bc452c08b660a421e51434093020b604ac452c0afe0c84d1e51434021a6e9584ac452c015da835a1d514340e074dc3a49c452c009d0a56e1d5143401c7920b248c452c003cbb6781d514340dbceadc648c452c037ecad37205143406aff5e6548c452c072a83a3f205143402e5adb6f48c452c0b3356ca52151434076aa7ccf48c452c00d39b69e21514340fe486cd248c452c0a787b20122514340c949175149c452c0d70b4ff92151434040c2306049c452c0896e0734225143402766bd184ac452c0d134722722514340c8467b174ac452c0424c78f821514340
  bbox:
  - -75.0670849
  - 38.6337083
  - -75.0669187
  - 38.6338563
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: dedf70cf-7812-4779-938c-641418cf9a50
  judge_agent: 0dbc3e2c-25a4-4f63-a2ee-4541524a8433
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000582 — Indian River Life Saving Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7: "board-and-batten frame structure, one-and-a-half-stories high with wide overhanging eaves. A shed-roofed wing on the back and a porch on the front have obscured much of the original ornate bracketing of the roof... The lookout cupola on the roof... The station stands on pilings." Photos pp.1-4 viewed: p.1 gable end with boat door, two tall windows, brackets, cupola; p.3 west elevation with low eave, hip dormers, X-brace door, chimney. No Mapillary used.

## Match decision

Chosen top candidate 6bfa792c-b16a-40d1-871f-c1eebd20d975: score 55.3, dist 6.9 m, area 188.4 m2, named "Indian River Life Saving Station" (name-sim 0.89). Identity **confident**. Footprint decomposes as main block + west shed wing + east porch strip. Rejected 92f9fc3e (10.0 m2, cupola footprint) and faaabdbf ("Surfboat") as the main building.
Anchor = footprint ring vertex-mean (-75.06698772, 38.633798739999996), never the NRHP point [-75.06712359999995, 38.63368437400004].

## Model / stages / heights

Form: 1.5-story white board-and-batten station on pilings, steep gable roof with wide overhangs, boat door in south gable, west shed wing, east porch, small dormers, pyramidal lookout cupola, brick chimney/stovepipe.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/dormers/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board), trim bands, shutters/brackets/chimneys as documented.

Heights: eave 3.4 m, total 10.2 m. Eave 3.4/ridge 8.0/cupola top 10.2 m from Photos pp.1,3 proportions (1.5-story, steep roof, lookout cupola); no Overture height.
Uncertainties are labelled in the match decision and sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge — 76000582 Indian River Life Saving Service Station (independent, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Boat door is a plain dark slab — photo p.1 shows a white panelled door with two small window strips, under ornate gable brackets the model only hints at with vertical trim boxes.
footprintProblem: none

Identity: CONFIDENT — footprint is named "Indian River Life Saving Station" (name-sim 0.89), 188.4 m2, decomposing as main block + west shed wing + east porch strip; cupola/surfboat candidates correctly rejected as the main building.

- Massing/roof 3.5: 1.5-story block, steep gable with wide overhangs, west shed wing, east porch and lookout cupola toward the boat-door gable all present; east porch is small vs the text's front porch, cupola base lacks the flared shingled skirt in pp.1,3.
- Openings/bays 3.5: Boat door with two tall windows above (p.1), west elevation door + five windows and two hip dormers (p.3) — counts and rhythm broadly right; X-brace side door not rendered as such.
- Features 3.5: Pyramidal cupola with window band, dormers, stovepipe, chimney and token pilings present; ornate bracketing and scalloped gable trim are only token boxes.
- Materials/color 3.5: White board texture and dark shingle roof match photos; chimney is black accent rather than brick, boat door dark rather than white.
- Footprint fit 4.0: Model volumes follow the named footprint decomposition; anchor unverified but placement is well supported.
