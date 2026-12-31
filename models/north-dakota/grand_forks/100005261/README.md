---
nrhp_ref: '100005261'
name: Lewis and Clark Elementary School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1100 13th Ave. South
gers_id: c6d31184-af49-4618-8399-cd80196347ef
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Ribbon/entrance
  and N garden-level bands added; generic pancake and rematch identity/placeholder evidence remain.
lon: -97.0425788625
lat: 47.9092410312
eave_height_m: 4.8
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005261
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Ribbon/entrance
    and N garden-level bands added; generic pancake and rematch identity/placeholder evidence remain.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.0425788625
  lat: 47.9092410312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000006b4a0dc8b94258c00a1ae9fb5ff4474061f65734c24258c00a1ae9fb5ff4474061f65734c24258c0a65ab0f95df44740f6b52e35c24258c0ca4a38995df44740d252793bc24258c0a2331fc65af44740c174b570b44258c0c6adddd15af44740ebf36272b44258c059198d7c5ef44740638c5940b24258c01758117f5ef447408d0b0742b24258c06e35464662f44740afd579afb54258c01b37eb4262f4474020329bb6b54258c085888a2771f44740a1eaa1c7b94258c0318a2f2471f447406b4a0dc8b94258c030d7a20568f44740652e15c0b94258c01b51908e61f44740546a9b87b84258c045d03d9061f44740bfaac486b84258c0288fb81160f447406b4a0dc8b94258c00a1ae9fb5ff44740
  bbox:
  - -97.043105
  - 47.9090202
  - -97.0421296
  - 47.9097032
publishable: false
---

# 100005261 — Lewis and Clark Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mid-Century Schools MPS: one-story brick flat-roof school; opened 1953, north wing 1955, garden-view lower level (school history via search). Nomination PDFs placeholders - substitute evidence labelled.

Chosen GERS `c6d31184-af49-4618-8399-cd80196347ef` v3, area 2325.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: reassigned rematch: large school footprint c6d31184 at 1100 13th Ave. S.; house-scale candidates rejected. Status: held pending judge — rematch in full Overture extract; candidate list omitted large school footprint.
Anchor = footprint ring vertex-mean (-97.0425788625, 47.9092410312), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.8m, total 5.3m. Principal footprint frame 0.14 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.4: "Generic flat pancake; north wing/garden-level identity and entrance absent; placeholder nomination." Stage-5 fix in `sculpt.py` `refine()`: S classroom ribbon with piers and projecting glazed entrance; N garden-level + upper ribbon bands marking the north wing. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
