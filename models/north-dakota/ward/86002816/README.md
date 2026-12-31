---
nrhp_ref: '86002816'
name: Westland Oil Filling Station
state: north-dakota
county: Ward
city: Minot
address: 510 E. Central Ave.
gers_id: 29a936f6-775e-4f48-a8df-78946dc4fa2d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Half-timber/fieldstone
  band present but tree motifs, rounded-arch entry, false shutters and garage entries barely legible.
lon: -101.285459575
lat: 48.236169125
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002816.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002816.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002816
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Half-timber/fieldstone
    band present but tree motifs, rounded-arch entry, false shutters and garage entries barely legible.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -101.285459575
  lat: 48.236169125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0e14f9e435259c03a47d38f3c1e4840ac25d357465259c0705a95e93c1e4840ac25d357465259c01e262bd0381e484066c7fc92435259c0969e44df381e4840c0e14f9e435259c03a47d38f3c1e4840
  bbox:
  - -101.2855434
  - 48.2361088
  - -101.2853744
  - 48.2362339
publishable: false
---

# 86002816 — Westland Oil Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Westland Oil Filling Station 1929 domestic English-cottage gas station, steeply pitched flared side-gable wood-shingle roof, decorative timbers in stucco, fieldstone base and rounded-arch entry surround, flared facade walls, tree-motif timbers east gable squirrel west gable, false window shutters timber spandrels, main entry chimney-like projection rounded-arch wood door, rear auto service area flat roof stepped parapet garage entries north/south industrial sash. Section 7 read; Photos PDF fetched.

Chosen GERS `29a936f6-775e-4f48-a8df-78946dc4fa2d` v1, score 19.0, dist 21.0m,
area 164.5m2, sources ['OpenStreetMap']. Identity: reassigned: named Atypical Brewery footprint 164m2 is former Westland station at 510 E Central; larger top outline rejected; held.
Status: held pending judge. Held: named reassignment Atypical Brewery = former station, held.
Anchor = footprint ring vertex-mean (-101.285459575, 48.236169125), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 7.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Decorative timbers/tree motifs, fieldstone base, rounded-arch entry, false shutters and garage entries missing; plain stucco gable block. Stage-5 fix: stucco colour via baseColorFactor, decorative half-timbering and gable tree motifs, fieldstone base band, rounded-arch entry projection, false shutters and rear garage entries with stepped parapet. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
