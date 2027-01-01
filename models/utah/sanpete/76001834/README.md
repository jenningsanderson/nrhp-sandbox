---
nrhp_ref: '76001834'
name: Olsen, Hans Peter, House
state: utah
county: sanpete
city: Fountain Green
address: UT 11
gers_id: 18bd93c0-05b7-45fc-a5fd-4d16cb60aead
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.63416752500001
lat: 39.6266374
eave_height_m: 6.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001834.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001834.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001834
anchor:
  lon: -111.63416752500001
  lat: 39.6266374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000187c9a9397e85bc01b7b9ba333d04340badbf5d294e85bc01b7b9ba333d04340843b61d394e85bc037f867ab37d04340187c9a9397e85bc037f867ab37d04340187c9a9397e85bc01b7b9ba333d04340
  bbox:
  - -111.6342515
  - 39.6265759
  - -111.6340835
  - 39.6266989
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 76001834 — Olsen, Hans Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story T-plan brick pioneer home 1877, symmetrical 3-bay front, Roman-arched upper bays over square lower bays, central Federal door with transom/sidelights, upper central door bay, 6/6 sash, triangular wall dormers flush with front wall, ornate moulded brick cornice, double end-wall chimneys, one-story rear addition+porch. Photos p.1 viewed (front with three dormer gables).

## Match decision

Assumptive identity held: nearest 7.3 m, score 32.7, 196 m2, 14.4x13.6 m convergent T-plan size; margin 9.9 over small outbuildings rejected.
Anchor = footprint ring vertex-mean (-111.63416752500001, 39.6266374),
never the NRHP point [-111.63401718699998, 39.626586125000074]. Footprint 195.8 m2,
dist 7.3 m, score 32.7, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 6.3 m, total 9.2 m. Eave 6.3 m two-story, ridge 9.2 m; wall dormers break eave full height per photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: brick lightened/desaturated toward photo tone, Federal sidelights, dentiled moulded cornice, arched dormer windows, rear porch rail, smaller banded double end chimneys; identity still held. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 76001834 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity held: assumptive 7.3 m, score 32.7; cache does not prove identity. Three triangular wall dormers and 3-bay front are good, but saturated red brick contradicts light tone in photo and rear addition/porch are generic.
footprintProblem: unsure-match
Fix instructions: Verify identity; lighten brick, add Roman-arched upper/square lower bays, Federal door sidelights, moulded cornice, double end chimneys.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: yes — stays HELD, cache does not prove identity.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held (assumptive 7.3 m) not proven in cache, stays HELD; three triangular wall dormers, arched upper bays, sidelit door and moulded cornice good, brick lightened but still pink vs light photo tone.
footprintProblem: unsure-match
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Identity-held (assumptive 7.3 m) not proven in cache, stays HELD; three triangular wall dormers, arched upper bays, sidelit door and moulded cornice good, brick lightened but still pink vs light photo tone. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
