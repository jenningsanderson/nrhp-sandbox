---
nrhp_ref: '100005260'
name: Ben Franklin Elementary School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1016 South 20th St.
gers_id: 76d91fd0-05a2-477a-9b26-fc75863d188d
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Classroom ribbon/entrance
  added but 5086m2 pancake mass and unverified rematch identity remain; placeholder nomination.
lon: -97.0566619316
lat: 47.9120111368
eave_height_m: 4.5
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005260
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Classroom ribbon/entrance
    added but 5086m2 pancake mass and unverified rematch identity remain; placeholder nomination.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.0566619316
  lat: 47.9120111368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000e8fdda55a34358c07743bf5bc5f44740783d3d5bac4358c012088552c5f4474007e11b54ac4358c04e93beb5b8f4474059880e81a34358c0b3cef8beb8f4474018c79283a34358c0c36ff9febcf44740609335eaa14358c0edeea600bdf44740ef3614e3a14358c0ac860ecbb0f44740de33b7e79e4358c06ac592cdb0f4474008b364e99e4358c06eec2301b4f44740636996ba9a4358c0eb692c06b4f447406f8a7db89a4358c0fffa3262b0f447408ec30545984358c0be39b764b0f4474094dffd4c984358c02777e970bef44740a61cdd52984358c0b197b734c8f44740d8e9acbb9e4358c00b9b012ec8f44740a34918bc9e4358c03abd416ac9f4474054d10e6ea14358c0e6bee666c9f44740d7530669a14358c09e45ef54c0f447405f5feb52a34358c074c64153c0f44740e8fdda55a34358c07743bf5bc5f44740
  bbox:
  - -97.0573948
  - 47.9116328
  - -97.0561688
  - 47.9123967
publishable: false
---

# 100005260 — Ben Franklin Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mid-Century Schools MPS 1949-1965: one-story brick flat-roof school (SHSND summary of the six schools); opened 1961, addition 1963 (district facility assessment via search). Nomination Text/Photos PDFs are placeholders (not digitized) - substitute evidence labelled.

Chosen GERS `76d91fd0-05a2-477a-9b26-fc75863d188d` v2, area 5086.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: reassigned rematch: large school footprint 76d91fd0 south of NRHP point, only school-scale footprint at 1016 S. 20th St.; houses in candidate list rejected. Status: held pending judge — rematch in full Overture extract; candidate list omitted large school footprint, NRHP point ~57m from footprint edge.
Anchor = footprint ring vertex-mean (-97.0566619316, 47.9120111368), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.5m, total 5.0m. Principal footprint frame -89.83 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.4: "5086m2 one-story pancake with no legible entrance/classroom rhythm; placeholder nomination, substitute evidence only." Stage-5 fix in `sculpt.py` `refine()`: continuous classroom ribbon glazing with brick/trim piers on S (repeated N), projecting glazed entrance with canopy (placeholder-nomination evidence unchanged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
