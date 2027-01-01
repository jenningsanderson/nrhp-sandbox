---
nrhp_ref: '14000864'
name: Shomaker, Ezra and Abigail, House
state: utah
county: sanpete
city: Manti
address: 194 W. 400 North
gers_id: f95eeed4-fa89-4bb7-b643-2b2d6f109638
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.63961193333334
lat: 39.26938403333333
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000864
anchor:
  lon: -111.63961193333334
  lat: 39.26938403333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002edc03beece85bc003e7316f7aa24340c1d72148efe85bc0e38dcc237fa243400179c086f1e85bc05b40683d7ca243403ec5bb6df0e85bc00fc3fd367aa243400884e7efefe85bc06eb191da7aa24340393cce7eeee85bc0da87612c78a243402edc03beece85bc003e7316f7aa24340
  bbox:
  - -111.6397416
  - 39.2692924
  - -111.6394496
  - 39.269505
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000864 — Shomaker, Ezra and Abigail, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story stone+brick H/double-cross-wing house, west hall-parlor wing cream limestone 36x19 ft, ridge parallel 200 West, symmetrical west facade full-width hipped porch on square columns, c.1880 stone rear ell, c.1895 brick wing, grey shingles. Photos PDF placeholder not digitized; Text Section 7 read.

## Match decision

Assumptive identity held: nearest 41 m2 diamond is outbuilding fragment rejected; chosen 278 m2 irregular H-plan trace 20.4 m, score 19.6, convergent with H plan+porches; west complex 248 m2 rejected as garage/workshop cluster. Trace oversize, house modelled inset.
Anchor = footprint ring vertex-mean (-111.63961193333334, 39.26938403333333),
never the NRHP point [-111.63973318999996, 39.269641214000046]. Footprint 278.1 m2,
dist 20.4 m, score 19.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.0 m. Eave 4.4 m, ridge 7.0 m 1.5-story west wing 19 ft depth.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: cream limestone west wing (trim) vs desaturated brick east wing (WALL) differentiated, west porch enlarged full-width with hipped roof and square columns, wing cornice bands; house inset in oversize trace, identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 14000864 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held: chosen 278 m2 irregular H trace at 20.4 m, score 19.6, oversize; no digitized photos, cache does not prove identity. H/double-cross-wing present but west full-width hipped porch on square columns and stone/brick wing distinction are weak (single ashlar palette).
footprintProblem: too-big
Fix instructions: Verify identity; differentiate cream limestone west wing vs brick wing, enlarge west porch, keep house inset in oversize trace.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held (278 m2 irregular H trace at 20.4 m, no photos) not proven, stays HELD; cream limestone west wing vs brick wing and full-width west porch now differentiated, house still fills oversize trace.
footprintProblem: too-big
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (278 m2 irregular H trace at 20.4 m, no photos) not proven, stays HELD; cream limestone west wing vs brick wing and full-width west porch now differentiated, house still fills oversize trace. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
