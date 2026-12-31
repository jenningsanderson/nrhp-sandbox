---
nrhp_ref: 100006656
name: Joslin-Faulkner-Putnam House
state: new-hampshire
county: cheshire
city: Keene
address: 150 Court St.
gers_id: 4dcb03d2-901d-4e4c-b018-ea7580ad9d7b
overture_version: 2
status: held
lon: -72.2824396857143
lat: 42.93551284285714
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006656
sculpt: sculpt.py
anchor:
  lon: -72.2824396857143
  lat: 42.93551284285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000007377e79a131252c09b61591fc57745401fa16648151252c0d1bcd2e8c4774540aeff290b151252c0dfbeb3e2c077454002012148141252c05032defbc077454055ba6015141252c0631f09a0bd774540d8f4a0a0141252c02e686b8ebd774540d2938d62141252c030325c78b97745404a719f66121252c0f4d1f3b8b97745407a234e82121252c035e95b8bbb774540e5ab2ef1111252c0ff5fd09dbb774540f1fa2713121252c081c2ead9bd7745404483b982121252c034c97eccbd774540c145ddbd121252c0e4d70fb1c177454008f2a265131252c05b22179cc17745407377e79a131252c09b61591fc5774540
  bbox:
  - -72.282549
  - 42.9353476
  - -72.2823451
  - 42.9357032
publishable: false
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-0): Chosen top 4dcb03d2 score32.4 dist7.6m
  area363m2 bbox16.7x39.5m east of point; 86744d56 score31.4 dist8.6m west rejected
  as likely carriage house/neighbour (carriage house documented west of main). Margin
  tiny - identity_held. Identity: assumptive... footprint fit 2 (JUDGE, mean 2.80
  HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-0): Chosen top 4dcb03d2 score32.4
    dist7.6m area363m2 bbox16.7x39.5m east of point; 86744d56 score31.4 dist8.6m west
    rejected as likely carriage house/neighbour (carriage house documented west of
    main). Margin tiny - identity_held. Identity: assumptive... footprint fit 2 (JUDGE,
    mean 2.80 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006656 — Joslin-Faulkner-Putnam House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text+Photos NOT digitized (placeholder PNG). Web evidence read: 1889-90 Queen Anne by Frank Leslie Smith, 14 rooms, three-story corner tower, bay windows, wrap-around porch spanning much of first story, turreted/gabled roofline, carriage house west with cupola (separate, not modelled), essentially unaltered since 1913. Wall colour not verified - muted warm gray inferred, flagged.

## Match decision

Chosen top 4dcb03d2 score32.4 dist7.6m area363m2 bbox16.7x39.5m east of point; 86744d56 score31.4 dist8.6m west rejected as likely carriage house/neighbour (carriage house documented west of main). Margin tiny - identity_held. Identity: assumptive identity_held (nearest, tiny margin, carriage-house reasoning). Chosen GERS `4dcb03d2-901d-4e4c-b018-ea7580ad9d7b` v2,
score 32.4, dist 7.6 m, area 362.9 m², sources
OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.2824397, 42.9355128), never the NRHP point
(-72.28263743299993, 42.93564239700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 7.6 m / total 11.2 m. Eave 7.6m/total 11.2m roof, tower to 13.5m, from 3-story Queen Anne form; no Overture height used.

Stage 5 (fix, = candidate): refit full 39.3m N-S footprint (rear wing to south end, north 1-story lobe; was ~27m span), cross-gabled roof replacing plain hip, east/south bay windows, rear-wing gable windows. Identity margin still tiny (32.4 vs 31.4) and wall colour still inferred/unverified -- both held.

## Judge reviews

# Judge review — 100006656 Joslin-Faulkner-Putnam House
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity unproven (score 32.4 vs 31.4 for the rejected west candidate) and model spans ~27m of a 39.3m-long footprint — verify main house vs carriage house and refit.
footprintProblem: unsure-match
Corner tower with conical cap, wrap porch and dormers gesture at the documented Queen Anne form, but the roof is a simplified hip, not turreted/gabled.
Bay windows are absent (flat walls), openings are generic regular sash, and the rear wing gable is blank.
Wall color is admittedly inferred muted gray with no nomination/photo evidence in cache, so materials cannot pass.
Footprint fit fails: tiny match margin plus large underfill leave wrong-building risk open.

## Re-judge after stage 5
Re-judge scores: 3/4/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity still unproven (score 32.4 vs 31.4 for the rejected west candidate) and wall colour still inferred — verify main house vs carriage house and colour before trusting the model.
footprintProblem: unsure-match
Improvement vs prior 2.60: full ~37.5m N-S refit, cross-gabled roof replacing the plain hip, east/south bay windows and rear-wing gable windows; openings remain regular.
North 1-story lobe and east-only wrap porch (bay breaking through its roof) are unverified complexity, and the nomination remains not digitized.
