---
nrhp_ref: 85001194
name: Birchwood Inn
state: new-hampshire
county: hillsborough
city: Temple
address: NH 45
gers_id: 613a5f1c-c003-4bd4-9425-270f49e1c04c
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-5): assumptive merged main+ell+barn
  footprint 488m2 score 34.9 dist 5.1m, no name/address convergence; mean 3.6 meets
  numeric bar but identity unverified, footprint fit 3 (JUDGE stage-5 re-judge)'
lon: -71.850800247
lat: 42.820189267
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001194
sculpt: sculpt.py
anchor:
  lon: -71.850800247
  lat: 42.820189267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001000000023fb7b8475f651c08dc2e4fc03694540227f7a7d77f651c00b4625750269454000e07dfa74f651c02cbf677ffb684540bf38a74874f651c07471659afa684540dcd8ec4875f651c05d07bdedf8684540e3fdb8fd72f651c01d80c3faf56845401fa9746671f651c05dab98a5f8684540d2c9ada470f651c046274badf76845409d71d01470f651c022ef0b9ef8684540d86fdc1871f651c086c8e9ebf9684540a847646971f651c0800bb265f9684540b3d2a41474f651c00e164ed2fc684540608f2edb73f651c07ee59c33fd6845406532c11575f651c08f72309b006945404d21a17774f651c071b5a9150169454023fb7b8475f651c08dc2e4fc03694540
  bbox:
  - -71.8510431
  - 42.8200067
  - -71.8505909
  - 42.8204342
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-5): assumptive merged
    main+ell+barn footprint 488m2 score 34.9 dist 5.1m, no name/address convergence;
    mean 3.6 meets numeric bar but identity unverified, footprint fit 3 (JUDGE stage-5
    re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001194 — Birchwood Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

2.5-story gable-roofed inn facing west, brick front half + framed/clapboard rear section, fieldstone/granite foundation, broad moderate asphalt roof; five-bay brick facade, broad porch across facade and ends on square chamfered columns with paired sawn brackets, central door sidelights/semielliptical fan, 2/2 sash, ogee cornice; side gables clapboarded with attic 6/6, two ridge stove chimneys; attached ells/sheds/barns north. Photo 1 (west front, main right, white barn left) viewed.

## Match decision

Chosen 613a5f1c v2 score34.9 dist5.1 area488.4 merged complex outline; next candidates >217m. Assumptive flagged.
Identity: assumptive identity_held: score34.9 dist5.1m nearest, merged main+ell+barn footprint 488m2; no name/address convergence in candidate data, form/size/Temple common corner convergence only.
Anchor = primary footprint ring vertex-mean (-71.850800247, 42.820189267), never the NRHP point [-71.85056189099998, 42.820041306000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at -50.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

5. Stage-5 fix (judge 3.2, largest: porch wrap + white barn/ell + gap): porch roof/columns/brackets wrap facade and both ends, barn and framed ell all-face white clapboard (front-face hack removed), white connector closes ell-barn gap with sash, barn end windows.

Heights eave 6.6 m / total 9.6 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85001194 Birchwood Inn
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Wrap the porch across both ends as documented and make barn/rear section white clapboard, closing the unmodelled gap between ell and barn.
footprintProblem: merged

Five-bay brick facade, central door, attic gable windows and two ridge chimneys match Section 7 and the west-front photo, with regular sash rhythm.
But the broad porch is a front-only slab on columns, not the documented porch across facade and ends with paired sawn brackets.
The white barn is brick-textured except one front face and sits disconnected from the ell inside the merged 488 m2 footprint; the framed rear section is also brick.
Identity is assumptive (score 34.9, 5.1 m, no name/address convergence), though inn-plus-barn form at Temple common converges; footprint fit capped at 3.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.6
Verdict: HELD
Largest discrepancy: Verify assumptive merged-footprint identity; porch wrap and white barn/ell are fixed but the match is still identity_held.
footprintProblem: merged
Improvement vs prior 3.2: porch roof/columns/brackets wrap facade and both ends, barn and framed ell are white clapboard on all faces, white connector with sash closes the ell-barn gap, barn end windows added.
Regression check vs stage 3: five-bay sash regularity preserved, brackets documented; porch end roofs overlap slightly at corners, minor.
Mean meets the numeric bar, but score-34.9 assumptive identity in the merged 488 m2 footprint remains unverified, so HELD.
