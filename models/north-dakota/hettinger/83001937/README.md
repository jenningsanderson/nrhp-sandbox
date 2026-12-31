---
nrhp_ref: '83001937'
name: Riverside
state: north-dakota
county: Hettinger
city: New England
address: 418 Main St.
gers_id: 52fba3b8-85f6-4c73-8d31-69af5ad034b9
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Dark clapboards,
  three-story porch and regular grid now read, but merged 1862 m2 footprint with assumptive placement
  fails fit.
lon: -102.8672657
lat: 46.535051768
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001937.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001937.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001937
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Dark clapboards,
    three-story porch and regular grid now read, but merged 1862 m2 footprint with assumptive placement
    fails fit.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.8672657
  lat: 46.535051768
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000b320393e7fb759c02d6f586485444740d10836ae7fb759c02d6f586485444740a4a5f27684b759c01b32795e854447403d16911788b759c0c8331e5b854447404937781588b759c07cbcebc78144474014b1886187b759c0117cc2c881444740f652c25d87b759c04a93f7167b4447409fbaa8cc83b759c03251291b7b444740abdb8fca83b759c0ec3a0ac67744474076cb69aa82b759c081fae0c67744474082d8e3cf81b759c016bab7c777444740ed180dcf81b759c0644392b4764447407644cf7781b759c0f90269b576444740d6d9da0c81b759c0f90269b576444740d60a896a80b759c08ec23fb676444740a16af46a80b759c0a5468dae774447405c2f979e7ab759c04c4343b577444740500eb0a07ab759c0e5b3e1557b444740cbc463f57db759c0fcf5af517b4447407e271c307eb759c0fcf5af517b44474054a86e2e7eb759c04580d3bb784447407764ac367fb759c0b0c0fcba78444740d783ee377fb759c0dea8baec7c4447401e61623d7fb759c0da7635d483444740b320393e7fb759c02d6f586485444740
  bbox:
  - -102.8676814
  - 46.5348726
  - -102.8668591
  - 46.5353208
publishable: false
---

# 83001937 — Riverside

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Riverside / McKenzie Hotel (1887, additions pre-1923), 418 Main St, New England. Section 7 + historic photo viewed: 2.5-story wood-frame facing east Main St, fieldstone foundation, narrow clapboards, centre original square section N-S gable roof diagonal shingles in gable ends + paired windows, west hip-roof addition slightly wider (basement exposed west), east gambrel-roof addition with 3 hip dormers N+S, 3 windows gambrel east end, 3-story east porch (2nd story carved columns/brackets, spindle railings 2nd/3rd, lower enclosed plate glass). Livery barn south not modelled.
Match: assumptive+merged: nearest 22.7m score 17.3, 1862m2 merged block (hotel+livery+later); hotel modelled at east/Main St portion, held.
Chosen GERS `52fba3b8-85f6-4c73-8d31-69af5ad034b9` v2, score 17.3, 22.7m from
NRHP point, 1861.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.8672657, 46.535051768), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.4m, total 10.6m. Eave 7.4m/gambrel top 10.6m from 2.5-story form+photo.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Dark narrow clapboards made explicit; east three-story porch given columns at every level, spindle railings, enclosed lower glass and sign board; paired centre-gable windows and regular N/S window grid completed; fieldstone foundation darkened. Merged/assumptive footprint trap remains as judged. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
