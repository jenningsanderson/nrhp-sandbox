---
nrhp_ref: '78001082'
name: State Bank of Kamiah
state: idaho
county: lewis
city: Kamiah
address: ID 64
gers_id: 05e975e3-ed29-4168-a23b-a9e28cf4a06b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.02758655
lat: 46.2270905
eave_height_m: 5.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001082
sculpt: sculpt.py
anchor:
  lon: -116.02758655
  lat: 46.2270905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009e45ef54c0015dc0a38bf271121d4740f3a0eaa1c7015dc0eb515d65121d4740ffc1d19fc7015dc0d42f6c28101d4740aa66d652c0015dc08d690135101d47409e45ef54c0015dc0a38bf271121d4740
  bbox:
  - -116.0278096
  - 46.2270556
  - -116.0273635
  - 46.2271254
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 78001082 — State Bank of Kamiah

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; merged row footprint, bank segment placement around NRHP point inferred, corner end uncertain. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1909-10 one-story brick commercial bank inset corner entry, stone column supports round-arched corner porch stepped terra-cotta arches keystones, three side windows + front window flat arches keystone, band below window level brick cornice parapet brick frieze modified quatrefoil. Photo 1 viewed: corner entry left, large front window right, stepped parapet.

## Match decision

Corrected rematch score90 point-in-footprint area259.1m2 but 34.4x7.7m merged commercial row, not bank alone; modelled bank segment around NRHP point (u-11..-1) only, remainder flagged merged. Original candidates ~112m east (matcher bug) rejected.
Chosen GERS `05e975e3-ed29-4168-a23b-a9e28cf4a06b` v2, corrected score 90.0, dist 0.0 m,
area 259.1 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.027586550, 46.227090500), never the NRHP point
(-116.02764679099994, 46.227107336000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.4×7.7 m frame at 0°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.0 m / total 6.0 m from nomination form, stories and
photo proportion (Overture height 4.767472267150879). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Bank segment narrowed/inset within merged commercial-row footprint (placement inferred, flagged); side windows flat-arched with keystones; modified-quatrefoil frieze discs, sign panel (lettering not modelled), stepped parapet aligned to segment, flush roof without slab overhang.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Accent palette changed from pale terra-cotta to dark glass so large front/side windows read as glass, not trim panels; frieze/arch bands moved to brick wall tone. Cap: bank segment placement inside merged commercial-row footprint inferred. `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 78001082 State Bank of Kamiah

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Bank segment placement inside merged row footprint (259.1 m2) is inferred and corner end is uncertain; stepped parapet/frieze quatrefoil detail fragments
footprintProblem: merged

Point-in-footprint dist 0.0 m. Inset corner entry with round arch/column, large front window, side windows, band and brick parapet match photo; side windows read round-arched vs flat arches with keystones, roof slab overhangs, signage absent.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Flat-arched keystone windows, quatrefoil frieze discs, sign panel and stepped parapet align to segment; corner arch/column identity retained.
Final scores: 3/3/4/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Bank segment placement inside merged commercial-row footprint (259.1 m2) is inferred; large front/side windows read pale trim panels rather than glass
footprintProblem: merged

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3.5/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Dark glass and arched entry now read, but bank segment placement inside merged commercial-row footprint inferred and block reads squat cube vs narrow ornate front
footprintProblem: merged
