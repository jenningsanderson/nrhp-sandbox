---
nrhp_ref: '100004715'
name: Forest River State Bank
state: north-dakota
county: Walsh
city: Forest River
address: 110 Front St.
gers_id: b50823c4-3922-4c77-8a1f-41398d22b484
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Red scratch brick
  present but terra-cotta pilasters render detached/floating beside the block; glass-block transom/bands
  weak.
lon: -97.46873802500001
lat: 48.213777975
eave_height_m: 5.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004715
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Red scratch brick
    present but terra-cotta pilasters render detached/floating beside the block; glass-block transom/bands
    weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.46873802500001
  lat: 48.213777975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c43d3b85015e58c01fb127cb5a1b4840b4b0a71dfe5d58c0ba75edc15a1b484078f41a16fe5d58c0ff29b05b5f1b484053e1197e015e58c0f924c1655f1b4840c43d3b85015e58c01fb127cb5a1b4840
  bbox:
  - -97.4688428
  - 48.2137072
  - -97.4686332
  - 48.2138488
publishable: false
---

# 100004715 — Forest River State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Prairie School tall 1-story rectangular brick bank 1919, 25x50ft, flat/low-slope roof with parapet, board-formed concrete basement, vertical scratch red brick, pilasters with white terra-cotta foliate capitals, corner cantons with escutcheons, symmetrical west facade paired windows flanking entrance, glass-block transom, BANK lettering (sign board only), terra-cotta entablature/cornice/string courses. Photos placeholder; figures in Text PDF. Section 7 read.

Chosen GERS `b50823c4-3922-4c77-8a1f-41398d22b484` v4, score 90.0, dist 0.0m,
area 241.1m2, sources ['Microsoft ML Buildings']. Identity: point-in score 90 but outline 241m2 is about double the 25x50ft bank; principal bank volume modeled in west portion, held.
Status: held pending judge. Held: point-in but footprint merged with neighbor (241m2 vs 25x50ft bank), held.
Anchor = footprint ring vertex-mean (-97.46873802500001, 48.213777975), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.6m, total 6.3m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Glass-block transom/bands, terra-cotta pilaster capitals/entablature and red scratch brick absent; beige box. Photos placeholder, figures in Text PDF. Stage-5 fix: red scratch brick via baseColorFactor, terra-cotta pilasters with foliate capitals, entablature, glass-block transom and bands, corner escutcheon discs and string course. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
