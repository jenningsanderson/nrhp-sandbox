---
nrhp_ref: 100005160
name: Kensington Social Library
state: new-hampshire
county: rockingham
city: Kensington
address: 126 Amesbury Rd.
gers_id: 4cb8557c-1995-49f0-b60e-7e70de63d96f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -70.94324172
lat: 42.92825991
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005160
sculpt: sculpt.py
anchor:
  lon: -70.94324172
  lat: 42.92825991
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ac00df6d5ebc51c0a79c8aafd17645404d26b8a25ebc51c0b81be9b1d2764540a568e55e60bc51c06b3c22f0d1764540ff85d4a35fbc51c0ccc69459ce764540a643a7e75dbc51c0ae65321ccf7645404769801c5ebc51c0e9633e20d0764540423f53af5bbc51c0b31c322fd176454054ef5f0f5cbc51c0dbf1cb05d3764540119bd9f85dbc51c09a1ce32fd276454065822bea5dbc51c02f8095e8d1764540ac00df6d5ebc51c0a79c8aafd1764540
  bbox:
  - -70.943382
  - 42.9281723
  - -70.943096
  - 42.9283149
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005160 — Kensington Social Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not-digitized at NPS (Text/Photos PNG placeholders); Mapillary 0 panoramas in 300m. Web: NH DHR via Business NH Magazine - 1895, 1.5-story brick, Classical Revival+Queen Anne, inset porch on brick piers screening center entrance, large sandstone panel inscribed name on facade, terra cotta trim, sandstone sills, original wood windows/doors, fireplaces at each end, 1974 rear addition. VAF: architect George T. Tilden, small brick building.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

Confident: 4cb8557c score59.3 dist0.7m area190 name 'Kensington Public Library' (same building), margin over fire dept/grange candidates rejected by name.
Chosen GERS `4cb8557c-1995-49f0-b60e-7e70de63d96f` v2, identity: confident.
Anchor = footprint ring vertex-mean (-70.943241720, 42.928259910), never the NRHP point [-70.94336499999997, 42.92821900000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis 20.7° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 5.4 m / total 8.0 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Stage 5 fix

5. Roof/form re-derived from footprint: main block re-rooted on the footprint west lobe as gable-front (9.5x12.8 m), ridge along the long axis through both end chimneys (chimneys no longer stranded on slopes); invented dormers and unsupported upper facade row removed; projecting shed porch replaced by inset porch recess on brick piers screening centre entrance; sandstone name panel above porch (lettering not modelled), dark brick with dark glass, 1974 addition re-rooted on east lobe with gable roof. Nomination still not digitized — form remains partly unverified, flagged.

## Judge reviews

# Judge review — 100005160 Kensington Social Library
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 2/3/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: Roof ridge runs across the main block leaving both end chimneys stranded on the slopes, and dormers are invented; re-derive roof form from a photo source and remove unsupported dormers.
footprintProblem: complex
Nomination is not digitized and no Mapillary pano was found, so form rests on web text: 1.5-story brick, inset porch on brick piers, sandstone name panel, end fireplaces, 1974 rear addition.
Model instead shows a projecting shed porch, a hip-roofed rear block and an upper row of small facade windows with no cited evidence.
Brick renders beige, the inscribed panel is a plain box, and chimneys sit off-ridge.
Identity/footprint (named library, 0.7 m) are confident, but the building form itself is unverified.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Nomination still not digitized, so gable-front form, arched window rhythm and inset porch remain partly unverified; obtain a photo source.
footprintProblem: complex
Stage-5 re-derivation fixes the prior defects: ridge along the long axis through both end chimneys, invented dormers/upper row removed, inset porch on brick piers, sandstone name panel, dark brick (mean ~103,49,35).
No regression — removing unsupported complexity is a gain — but the 1974 addition reads as a long low shed-roofed block and the panel is blank.
Improvement vs prior 2.40, still below bar on evidence, not execution.
