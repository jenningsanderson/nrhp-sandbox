---
nrhp_ref: '78003452'
name: Ramsey County Sheriff's House
state: north-dakota
county: Ramsey
city: Devils Lake
address: 420 6th St.
gers_id: 525c2bfe-5e77-457b-a57b-686831c11ea3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Dark mottled brick/quoins/dentils
  now read; six-column portico on far facade and side elevation near-blank.
lon: -98.85943292500001
lat: 48.113564600000004
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003452
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Dark mottled brick/quoins/dentils
    now read; six-column portico on far facade and side elevation near-blank.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.85943292500001
  lat: 48.113564600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d7c8096effb658c0e839d8518b0e4840ede75e7102b758c0b9b53b5a8b0e484094e4147802b758c0d3c1fa3f870e4840b3655474ffb658c002469737870e4840d7c8096effb658c0e839d8518b0e4840
  bbox:
  - -98.8595257
  - 48.1135015
  - -98.8593402
  - 48.1136277
publishable: false
---

# 78003452 — Ramsey County Sheriff's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Ramsey County Sheriff Residence 2-story+attic+raised basement rock-faced ashlar limestone, dark brown mottled face brick, hipped roof tall stone-capped chimneys south/east/west, gabled dormers east/west, dentil/modillion cornice pediments front/rear, brick quoins, portico six Roman Doric columns entablature balustrade, stone porch full facade lattice, belt course jack arches keystones, varied single/double/triple/bow/oculus windows; demolished jail south excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `525c2bfe-5e77-457b-a57b-686831c11ea3` v2, score 0.0, dist 1089.8m,
area 189.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: named Sheriffs House Museum footprint at 420 6th St; GIS point ~1km south, top candidate rejected; held.
Status: held pending judge. Held: named reassignment at true address (GIS latitude wrong), held.
Anchor = footprint ring vertex-mean (-98.85943292500001, 48.113564600000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 10.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Dark mottled brick/limestone renders beige; six-column portico, quoins, dentil cornice and varied bow/oculus windows weak. Stage-5 fix: dark mottled brick via baseColorFactor, alternating quoins, dentil cornice brackets, six-column portico entablature with balustrade, bow window bay, oculus and belt course. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
