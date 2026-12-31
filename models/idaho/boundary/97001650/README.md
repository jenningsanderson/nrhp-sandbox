---
nrhp_ref: '97001650'
name: Soderling, Russell and Pearl, House
state: idaho
county: boundary
city: Bonners Ferry
address: 217 W. Madison St.
gers_id: 44c41335-1d5a-4bc9-8c38-7ef0217cfdab
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.31884395
lat: 48.69113655
eave_height_m: 3.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001650
sculpt: sculpt.py
anchor:
  lon: -116.31884395
  lat: 48.69113655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f1329cd66145dc098c0adbb795848403b3a090069145dc07a79f0c97958484065d0bf1369145dc0659181977458484048a9dfe066145dc083d83e89745848401f1329cd66145dc098c0adbb79584840
  bbox:
  - -116.3189134
  - 48.6910564
  - -116.3187745
  - 48.6912167
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: wrong-shape
---

# 97001650 — Soderling, Russell and Pearl, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; T-plan internal divisions inferred within rectangular ML footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

One-story Minimal Traditional frame house south side W Madison, clapboard, steeply pitched cross-gabled asphalt roof, two full-height gabled ells + large front gable irregular T plan, smaller side-gable east garage wing, small front-gable entry vestibule, 3/1 sash singly/pairs, oriel east, bulls-eye window east of entry, gabled entry hood, large river-rock chimney center primary elevation, molded cornice gable returns. Photo 1 viewed from north.

## Match decision

Corrected rematch score34.3 dist5.7m area173.0m2 9.9x17.5m margin over 12.4m candidate. Original candidates ~112m east rejected (matcher bug).
Chosen GERS `44c41335-1d5a-4bc9-8c38-7ef0217cfdab` v2, corrected score 34.3, dist 5.7 m,
area 173.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.318843950, 48.691136550), never the NRHP point
(-116.31892859399994, 48.69100773900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9×17.5 m frame at 0°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.2 m / total 6.8 m from nomination form, stories and
photo proportion (Overture height 4.309689998626709). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Bull's-eye seated on vestibule front wall east of entry (was floating); river-rock chimney as light coursed stone mass; deeper bracketed oriel with triple sash; foundation bands per T-plan mass (no oversize slab); regular 3/1 sash. T-plan/footprint mismatch remains flagged.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Side 3/1 sash moved onto actual main-body/garage walls (some floated past the T-plan masses), overlapping wide front sash removed and paired sash cleared of river-rock chimney, front-gable and garage ridges lowered for calmer cross-gable intersections. Cap: irregular T-plan in rectangular 173 m2 ML footprint (wrong-shape). `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 97001650 Soderling, Russell and Pearl, House

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Irregular T-plan forced into rectangular ML footprint (173 m2); bull's-eye window floats detached and river-rock chimney renders dark, not rock
footprintProblem: wrong-shape

Rematch dist 5.7 m score 34.3. Cross-gabled steep roof, front gable, entry hood/vestibule, garage wing and center-front chimney position match Section 7/photo from north in intent; oriel weak, 3/1 sash sparse/irregular, roof intersections overcomplicated, foundation slab oversize.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Bull's-eye now seated on vestibule wall, river-rock chimney reads light coursed stone, oriel/3/1 sash regular; no floating-detail regression.
Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Irregular T-plan still forced into rectangular ML footprint (173 m2); cross-gable intersections remain overcomplicated vs photo
footprintProblem: wrong-shape

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Sash seated on walls and cross-gables calmer with river-rock chimney, but irregular T-plan still forced into rectangular 173 m2 ML footprint
footprintProblem: other
