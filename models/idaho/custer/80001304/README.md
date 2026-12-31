---
nrhp_ref: '80001304'
name: Challis Cold Storage
state: idaho
county: custer
city: Challis
address: Main Ave.
gers_id: de244e3a-1b00-424f-9051-f8634bd94b30
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2360128
lat: 44.505205000000004
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001304
sculpt: sculpt.py
anchor:
  lon: -114.2360128
  lat: 44.505205000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000fd8348861c8f5cc0dfe00b93a9404640c828cfbc1c8f5cc0adc090d5ad4046401a355f251f8f5cc02ae27492ad404640cdb1bcab1e8f5cc04776a565a4404640be4a3e76178f5cc0ff959526a5404640fa62efc5178f5cc0209c4f1dab404640c4edd0b0188f5cc0ae282504ab40464005dd5ed2188f5cc0cbd93ba3ad4046405eda70581a8f5cc0b96e4a79ad40464064b14d2a1a8f5cc09143c4cda9404640fd8348861c8f5cc0dfe00b93a9404640
  bbox:
  - -114.236276
  - 44.505017
  - -114.235807
  - 44.505305
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001304 — Challis Cold Storage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/2/3/4/2 = 2.80 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story dressed/rubble rock cold storage, stepped parapet facade with outset cornice remnant, centered double panel door with transom, deep-set six-over-six sash either side, gable roof corrugated metal, cinder-block rear extension/right wall, rusticated tuff front + quoins, tuff lintels, water table west. Photo from southwest: pale tuff front, long rubble west side.

## Match decision

Chosen de244e3a v4 score90 point-in area859m2 merged U footprint 37.2x31.8m. Modelled only west leg (12.4m wide, ~29m deep, front south) as the cold-storage building; east leg/south connector demoted as merged neighbours/additions, not overscaled. Rejected 7a857470 (Stone Building, separate ref).
Anchor = footprint ring vertex-mean (-114.2360128, 44.505205000000004), never the NRHP point (-114.23620413199995, 44.50522693200003).
Overture 2026-12-16.0, GERS de244e3a-1b00-424f-9051-f8634bd94b30 v4, score 90.0, dist 0.0m, area 858.7m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 12.4x29.0m at offset (-14.6,-5.5) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 4.6m / total 6.8m from nomination form and photo proportion.
Wall [0.8, 0.72, 0.58, 1] (baseColorFactor set), roof [0.55, 0.53, 0.5, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: Merged footprint: west-leg extent from outline geometry; rear cinder extension included as low rear mass only. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

West leg shortened to 11.6x22 m (merged U east leg/connector demoted); stepped parapet raised in three tiers with cornice, centered double door + transom flanked by deep-framed six-over-six sash, quoins and water table strengthened.
footprintProblem: too-big.

## Judge reviews

# Judge review — 80001304 Challis Cold Storage

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Only the west leg of an 859 m2 merged U footprint is modelled, yet it still reads as an over-long shed; stepped parapet is token-sized and centered double door with flanking six-over-six sash is not legible on the front.
footprintProblem: too-big

## Assessment
Pale tuff colour, long rubble side, corrugated gable and rear low extension are present; quoins/lintels/water table weak.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Raise stepped parapet/cornice, centre double door+transom with deep-set sash either side, shorten/verify west-leg extent.

Final scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Stepped parapet and centred door flanked by sash now read, but the 22 m west-leg inset in the 859 m2 merged U footprint remains estimated and over-long.
footprintProblem: too-big
