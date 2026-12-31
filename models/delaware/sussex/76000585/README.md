---
nrhp_ref: '76000585'
name: Hall, Col. David, House
state: delaware
county: sussex
city: Lewes
address: 107 King's Hwy.
gers_id: 83a403ee-e3fe-4b93-bde8-2a844a5b2442
overture_version: 4
status: held
lon: -75.1385587
lat: 38.77382327
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000585
anchor:
  lon: -75.1385587
  lat: 38.77382327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000898c58d5dcc852c0f3aa73b10e634340e877503fdec852c009432e82106343405e32e94adfc852c076ff58880e6343404db38a48dec852c03ba5283c0d634340a6ca411adfc852c03cab60af0b634340470ac09adec852c0ddbccc0b0b63434023484a1fdfc852c007fafa100a634340f4812e2bdec852c096163fd708634340b986be60dcc852c0bee5a03a0c634340faa0c26cddc852c01dba8f920d634340898c58d5dcc852c0f3aa73b10e634340
  bbox:
  - -75.1386287
  - 38.7737073
  - -75.1384508
  - 38.7739413
publishable: false
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity provisional: merged footprint, placement unverified'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity provisional: merged footprint, placement
    unverified'
  sculptor_agent: dedf70cf-7812-4779-938c-641418cf9a50
  judge_agent: 0dbc3e2c-25a4-4f63-a2ee-4541524a8433
  fix_agent: 1ee56f44-cd07-492d-a8b8-4b7bc39359dd
  rejudge_agent: 0e5a946a-9238-49fc-b99a-e350cde20d4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000585 — Hall, Col. David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7: "three-bay, two-and-one-half-story house... sheathed in its original cypress shingles. The wing has later, cedar shakes... The front entrance has a fine pediment and the window architraves are crossetted on the facade"; lower wing added early 19th c. Photos pp.1-8 viewed: p.1 exterior (shingle siding, dark shutters, steep gable, end chimney, lower wing set back), pp.3/5 interiors. Mapillary: no panoramas within 250 m, not used.

## Match decision

Chosen top candidate 83a403ee-e3fe-4b93-bde8-2a844a5b2442: score 37.1, dist 2.9 m, area 205.9 m2, height 5.34 m. Identity **provisional**: footprint is a merged/stepped polygon spanning ~17x20 m, too big for main+wing alone (footprint_problem=merged/too-big; rear additions or neighbour merged in). Model places the main block on the NE portion and lower wing on the SW portion inside the footprint; the rear strip is not modelled as house volume. Rejected d849398f (193.3 m2, 14.7 m S, score 25.3) as a neighbouring house.
Anchor = footprint ring vertex-mean (-75.1385587, 38.77382327), never the NRHP point [-75.13862978199995, 38.77384795200004].

## Model / stages / heights

Form: Three-bay 2.5-story cypress-shingle main block, steep gable, pedimented entrance, dark shutters, end chimney, plus lower set-back wing with its own gable/chimney.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/dormers/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands, shutters/brackets/chimneys as documented.

Heights: eave 6.2 m, total 8.6 m. Eave 6.2/ridge 8.6 m from 2.5-story main block in Photo p.1; Overture height 5.34 m below eave, not used as total. Wing eave 5.4/ridge 7.4 m.
Uncertainties are labelled in the match decision and sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Stage 5 fix round (judge HELD 3.10)
Largest discrepancy addressed: main-block depth slimmed 9.7 m -> 7.0 m
(rear wall moved to v=1.8, aligning with the footprint step and the wing
front; the strip behind is the merged rear addition, not house volume),
and the wing refit inside the footprint polygon (u-5.5..1.0, v-4.9..1.7)
instead of protruding past its NW notch. The wing's ~7 m setback is
footprint-encoded (step at v=1.8 vs main front v=8.8), verified in UV
coordinates, not an invented exaggeration. Entrance porch box replaced
with a shallow fine pediment + pilasters on the facade; crossetted
architrave ears added at facade window heads; centre-bay upper and wing
shutters added; chimneys changed from shingle-textured wall to dark
accent (brick). Render checked vs Photo p.1 (render tool views the rear;
front details verified in script). Merged-footprint identity remains
provisional — footprint fit cannot reach >=3 until the merge resolves.

## Judge reviews

# Judge — 76000585 Hall, Col. David, House (independent, did not sculpt)

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged/stepped 205.9 m2 footprint — main-block depth (9.7 m, deeper than its 8.5 m facade) and wing placement inside the merged polygon are unverified; verify the split/rear strip and slim the main block.
footprintProblem: merged

Identity: PROVISIONAL — 2.9 m from NRHP point and the stepped polygon plausibly contains main + lower wing, but it is too big for main+wing alone (rear additions/neighbour merged in) and the rear strip is unmodelled, so exact placement is not demonstrated.

- Massing/roof 3.0: Three-bay 2.5-story main block with steep gable and lower set-back wing reads correctly in silhouette, but the main block is near-square/deep and the wing setback (~7 m) is exaggerated vs Photos p.1.
- Openings/bays 3.5: Regular three-bay facade with dark shutters matches p.1; wing bay rhythm is invented for unseen elevations.
- Features 3.0: End chimneys and shutters present; the "fine pediment" entrance is modelled as a protruding porch box, crossetted architraves absent, chimneys shingle-textured (mat='wall') instead of brick.
- Materials/color 3.5: Cypress-shingle texture in pale grey-cream with dark roof/shutters matches p.1; chimney material wrong.
- Footprint fit 2.5: Model sits inside the merged polygon but does not account for all of it; footprint fit cannot score >=3 until the merge is resolved.

## Re-Judge (independent, stage-5, did not sculpt or fix)
Re-Judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Merged/stepped 205.9 m2 footprint remains unresolved — model occupies only part of the polygon and the rear strip/wing placement inside the merge is still unverified.
footprintProblem: merged

Stage-5 fix assessment: partly fixed the initial largest discrepancy. Main-block depth slimmed 9.7->7.0 m so the 8.5 m three-bay facade no longer reads near-square in the fresh render, wing refit inside the polygon, porch box replaced by shallow fine pediment + pilasters, crossetted architrave ears and centre/wing shutters added, chimneys now dark accent (brick) not shingle-textured wall. Massing/openings/features/materials each 3.5: steep-gabled 2.5-storey main + lower set-back wing, regular three-bay shuttered facade per Photo p.1, pale cypress-shingle palette with dark roof/shutters; wing bay rhythm on unseen elevations remains invented and the ~7 m wing setback, though footprint-step-encoded, still reads deep against Photo p.1. No regression/complexity without evidence; window regularity and chimney/dormer silhouette checked. Footprint fit stays 2.5 (<3 pass gate) because the merged rear strip is unmodelled and identity/placement inside the merge is provisional, so HELD despite the geometry improvements.
