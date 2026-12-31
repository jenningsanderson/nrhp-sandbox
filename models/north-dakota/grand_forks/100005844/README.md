---
nrhp_ref: '100005844'
name: Administration Building for the City of Grand Forks at the Grand Forks Airport
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 802 North 43rd St.
gers_id: 0eef8f1a-b549-4ba5-bf96-efa25d3429a5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Streamline ribbon/corner
  glass/banding now present; long low mass still generic and evidence is substitute/placeholder.
lon: -97.09046252
lat: 47.9276625
eave_height_m: 5.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005844
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Streamline ribbon/corner
    glass/banding now present; long low mass still generic and evidence is substitute/placeholder.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.09046252
  lat: 47.9276625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000004beece8c94558c09b1029bcbaf647402e3d9aeac94558c096873bcdb8f64740b7859d18c84558c04289e0c9b8f64740524a630fc84558c03d1dd9a6c2f64740c82cd6cbca4558c0ba9ae1abc2f64740bc0befcdca4558c0c720c19ec0f647401bb5673bcb4558c05ce0979fc0f64740a453573ecb4558c004bbab68bdf64740c8fec3a7ca4558c06ffbd467bdf64740863d48aaca4558c0c48fd6bdbaf6474004beece8c94558c09b1029bcbaf64740
  bbox:
  - -97.09053
  - 47.9275143
  - -97.0903357
  - 47.9278159
publishable: false
---

# 100005844 — Administration Building for the City of Grand Forks at the Grand Forks Airport

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1941-43 WPA Modern/Streamline Moderne airport administration/terminal, expanded 1949 (search substitute; nomination PDFs placeholders, labelled).

Chosen GERS `0eef8f1a-b549-4ba5-bf96-efa25d3429a5` v2, area 404.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in-footprint, score 90, 404.9m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0904625200, 47.9276625000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.5m, total 6.4m. Principal footprint frame 89.72 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "Streamline Moderne curves/banding and terminal identity absent; placeholder nomination, substitute evidence." Stage-5 fix in `sculpt.py` `refine()`: Streamline ribbon and curved corner glass, horizontal speed banding, mullioned S front and projecting terminal entrance (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
