---
nrhp_ref: '75000623'
name: Coeur d'Alene Mission of the Sacred Heart
state: idaho
county: benewah
city: Desmet
address: Off U.S. 95
gers_id: e0f14e36-6d92-4577-ba93-077bd02a3172
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.91495885
lat: 47.145380025
eave_height_m: 10.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000623
sculpt: sculpt.py
anchor:
  lon: -116.91495885
  lat: 47.145380025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af95d05d923a5dc0929ca7959d924740ac8e1ce98c3a5dc018db5a1597924740186250018b3a5dc082e1010a9a9247401b690476903a5dc09062258ba0924740af95d05d923a5dc0929ca7959d924740
  bbox:
  - -116.9151840209961
  - 47.14522933959961
  - -116.91473388671875
  - 47.145530700683594
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000623 — Coeur d'Alene Mission of the Sacred Heart

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; name-identity match, point offset 54.9 m. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Mission schoolhouse complex: big three-story clapboard front section c.1900, truncated hip roof, three-story ell protruding from each corner, four hip-roofed dormers each side and one each roof end, wide siding bands at first/second floor window lines, flat-roofed open portico over entrance, smaller hip-roofed two-story brick structure connected at rear. Original chapel burned 1939, not modelled. Photos looking west/east viewed.

## Match decision

Chosen GERS `e0f14e36-6d92-4577-ba93-077bd02a3172` v2, true dist 54.9 m,
area 447.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Rejected nearer unnamed 136.5 m2 at 47.6 m. Chosen named 'Sacred Heart Mission' 447.7 m2, 33.3x13.5 m at 54.9 m; identity by exact name+schoolhouse scale, NRHP point offset. Assumptive flagged.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.914958850, 47.145380025), never the NRHP point
(-116.91461445299996, 47.145909578000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.5×13.5 m envelope on footprint axes
   (u at -41.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 10.4 m / total 13.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Main block inset so three-storey corner ells protrude at each corner with hip roofs; true hip-roofed dormers (4/side, 1/end) with bodies/windows; truncated hip with deck; open portico on four columns; two-storey brick annex moved behind main block (roof-colour walls, palette has no brick red). ASSUMPTIVE name-identity cap remains; annex/ells may exceed the named footprint.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

ACCENT repurposed as brick red so the rear annex reads as brick (was near-black roof-colour walls); all glazing moved to roof-dark so windows stay dark; annex shrunk in width/depth to reduce footprint overrun, with side windows, rear door and foundation added. ASSUMPTIVE name-identity cap remains; annex still extends behind the named footprint.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 75000623 Coeur d'Alene Mission of the Sacred Heart

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=2.5 openings=3.0 features=2.5 materials=3.0 footprint=2.5 mean=2.70
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Three-storey corner ells protruding from each corner are missing - model is a plain rectangle - and hip dormers read as flat skylights flush with the roof, not hip-roofed dormers.
footprintProblem: unsure-match

Identity: ASSUMPTIVE name-identity match: named 'Sacred Heart Mission' 447.7 m2 at 54.9 m, nearer unnamed 136.5 m2 at 47.6 m rejected; NRHP point offset. Identity by name+scale, flagged.

Notes: Truncated hip is not truncated, portico is token, rear two-storey brick annex is modelled inside the main footprint with roof-colour walls. Siding bands present; window regularity plausible but ell/portico silhouette in photos is absent.

Fixes for next round: Add corner ells, true hip dormers (4/side, 1/end), truncated hip, portico, brick annex behind - and verify footprint contains ells+annex.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.5/3.5/2.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Corner ells, true hip dormers, truncated hip and portico now present, but rear brick annex is a near-black block (roof-colour walls) and ell/annex may exceed the named footprint. ASSUMPTIVE name-identity cap applies.
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Rear annex now brick-red and shrunk with dormers/portico/regular sash, but assumptive name-identity cap and annex extending behind named footprint stand
footprintProblem: unsure-match
