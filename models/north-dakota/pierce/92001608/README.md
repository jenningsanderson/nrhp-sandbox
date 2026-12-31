---
nrhp_ref: '92001608'
name: St. Paul's Episcopal Church
state: north-dakota
county: Pierce
city: Rugby
address: 404 DeSmet St.
gers_id: e060b32f-3f3b-4989-a1c0-518a4d192612
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Steep gable/apse/porches
  and stone basement improved, but five-bay nave/basement rhythm renders as sparse green triangles and
  green shingle accent spills onto the side wall; assumptive identity.
lon: -99.99849223333335
lat: 48.3659763
eave_height_m: 4.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001608
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Steep gable/apse/porches
    and stone basement improved, but five-bay nave/basement rhythm renders as sparse green triangles and
    green shingle accent spills onto the side wall; assumptive identity.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 2.5
  - 3.5
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.99849223333335
  lat: 48.3659763
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ead4f088e5ff58c0c1278c1cd82e4840ead4f088e5ff58c0d2cec4cfda2e4840fa47dfa4e9ff58c0d2cec4cfda2e4840fa47dfa4e9ff58c01574d602d62e4840a27e17b6e6ff58c01574d602d62e4840a27e17b6e6ff58c0c1278c1cd82e4840ead4f088e5ff58c0c1278c1cd82e4840
  bbox:
  - -99.9986355
  - 48.3659061
  - -99.9983847
  - 48.3660526
publishable: false
---

# 92001608 — St. Paul's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

St Paul's Episcopal Church Rugby (1903 Late Gothic Revival, DeRemer), 404
DeSmet St. Section 7 + Photos #1-4 viewed: essentially one story raised basement
uneven site, plan ~34x57ft asymmetric, E-W nave, apse west hipped+gabled, two
side porches (vestibule/vestry) gabled entrances at side, large front-facing
nave gable east, steep gabled roof asphalt, local split fieldstone coursed ashlar
pink/grey/tan, wood shingle gable ends stained green, buttress-extended corners,
pointed-arch stained glass apse/porches/front, rectangular recessed nave windows
five bays fitted to eaves, basement windows five sets S full height, small
hipped wood-shingle basement entrance south, cross on front gable.

Chosen GERS `e060b32f-3f3b-4989-a1c0-518a4d192612` v2, score 16.5, 23.5m from
NRHP point, 264.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive reassignment by plan size/address (312 2nd Ave SW coords at W edge); merged NW candidate rejected oversize.
Anchor = footprint ring vertex-mean (-99.99849223333335, 48.3659763), never the NRHP point.
Status: held pending judge; held: identity assumptive: reassigned to L-shaped 18.5x16.2m footprint E of point (23.5m edge, score 16.5) matching 34x57ft plan; merged 1126m2 NW footprint and SW square house rejected; porch side in footprint reads S vs nomination N, flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.8m, total 9.6m. Raised basement+one story eave 4.8m/steep gable 9.6m from photos; plan 34x57ft in 18.5x16.2m L footprint.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

split-fieldstone colour/stone texture + wall factor, green shingle gable ends (accent), regular five-bay nave+basement rhythm, stone (not blue) basement band.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
