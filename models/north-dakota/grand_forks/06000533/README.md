---
nrhp_ref: '06000533'
name: Grand Forks Near Southside Historic District (Boundary Increase)
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1216 Belmont Rd.
gers_id: 32ce379e-7cd3-45aa-a149-5670ef0ad804
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Enclosed sunroom
  now reads but as solid dark-blue glazed box vs light-framed sunroom in photo; upper sash are X-shards.
lon: -97.0296794
lat: 47.911170125
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000533
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Enclosed sunroom
    now reads but as solid dark-blue glazed box vs light-framed sunroom in photo; upper sash are X-shards.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.0296794
  lat: 47.911170125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000042453069e74158c02b9db415a0f4474061c3d32be54158c037a79201a0f4474073e9a91fe54158c0a7fadf5ba2f44740546b065de74158c030b0d870a2f4474042453069e74158c02b9db415a0f44740
  bbox:
  - -97.0297492
  - 47.911133
  - -97.0296096
  - 47.9112073
publishable: false
---

# 06000533 — Grand Forks Near Southside Historic District (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1913 Prairie School foursquare, wood walls, asphalt roof, concrete foundation; photos viewed (2-story boxy house, hipped roof, front porch, dormer).

Chosen GERS `32ce379e-7cd3-45aa-a149-5670ef0ad804` v4, area 81.7m2, sources ['Microsoft ML Buildings'].
Identity: reassigned: candidate 1, 81.7m2 at 4.5m, size/form fits foursquare; candidate 0 46.8m2 at 2.4m rejected. Status: held pending judge — reassigned to 81.7m2 foursquare footprint; nearest 46.8m2 rejected as too small/garage-scale.
Anchor = footprint ring vertex-mean (-97.0296794000, 47.9111701250), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.0m, total 8.6m. Principal footprint frame -1.54 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 3.2: "Enclosed front sunroom/porch of the Prairie foursquare reduced to an open stoop; bay rhythm sparse." Stage-5 fix in `sculpt.py` `refine()`: enclosed glazed S sunroom/porch with mullions, hipped cap and central door (accent now glass), and larger regular upper sash. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
