---
nrhp_ref: 06000249
name: St. Catherine's Church of Lomice, North Dakota
state: north-dakota
county: Walsh
city: Whitman
address: 4 mi. W and 2 mi. S of jct. ND 35 and Cty Rte 15
gers_id: e3de0a03-5a1b-4761-9cb4-b13f3d89f07b
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Granite now grey
  and false dormers/buttresses present, but coursed stone texture, bell gable and symmetrical fenestration
  remain weak.
lon: -98.21062716666667
lat: 48.28122533333334
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000249
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Granite now grey
    and false dormers/buttresses present, but coursed stone texture, bell gable and symmetrical fenestration
    remain weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.21062716666667
  lat: 48.28122533333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f1ee6d9f7a8d58c034f3e49a022448404f92ae997c8d58c034f3e49a022448404f92ae997c8d58c0a34bee66fc23484063dbfd85798d58c0a34bee66fc23484063dbfd85798d58c0eff66a91fe234840f1ee6d9f7a8d58c0eff66a91fe234840f1ee6d9f7a8d58c034f3e49a02244840
  bbox:
  - -98.21073
  - 48.2811402
  - -98.2105422
  - 48.2813295
publishable: false
---

# 06000249 — St. Catherine's Church of Lomice, North Dakota

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Late Gothic Revival 1.5-story randomly-coursed granite fieldstone church 1936-38, irregular L plan vestibule/nave north, sanctuary south, sacristy east; stone buttresses, cross-gabled roof with false dormers, bell gable, symmetrical fenestration, granite foundation. Grottos/cemetery excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `e3de0a03-5a1b-4761-9cb4-b13f3d89f07b` v4, score 9.4, dist 30.6m,
area 225.0m2, sources ['Microsoft ML Buildings']. Identity: reassigned: 225m2 L-plan footprint dist 31m; top 44m2 outline is grotto/fragment, too small for church; held.
Status: held pending judge. Held: reassignment by size/plan (tiny top candidate rejected), held.
Anchor = footprint ring vertex-mean (-98.21062716666667, 48.28122533333334), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.8m, total 8.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Randomly-coursed granite renders plain beige; bell gable, buttresses and false dormers weak/absent. Stage-5 fix: granite wall colour via baseColorFactor, bell-gable arched opening, stone-capped buttresses, false dormers on both roof slopes and granite foundation band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
