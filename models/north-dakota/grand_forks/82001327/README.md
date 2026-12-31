---
nrhp_ref: '82001327'
name: Grand Forks Mercantile Co.
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 124 N. 3rd St.
gers_id: 759db213-3c3c-4516-b1fb-1b8ede212560
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Arched front added
  as 3 bays vs 6-bay arched front in NPS photo; merged-footprint strip shared with 04000700 unresolved.
lon: -97.032256575
lat: 47.926560775
eave_height_m: 10.5
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001327
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Arched front added
    as 3 bays vs 6-bay arched front in NPS photo; merged-footprint strip shared with 04000700 unresolved.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.032256575
  lat: 47.926560775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000083328d26174258c06338e85c9bf64740b7088cf50d4258c051d8ea1791f64740bfd76bd5094258c077c9eeb897f64740c1a10106134258c01ee9c2fea1f6474083328d26174258c06338e85c9bf64740
  bbox:
  - -97.032663
  - 47.9263029
  - -97.0318502
  - 47.9268187
publishable: false
---

# 82001327 — Grand Forks Mercantile Co.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Grand Forks Mercantile Co., 124 N. 3rd St.: 3-story rectangular flat-roofed brick Italianate commercial, ornamented brick detailing, 3 front bays/4 side; text + photos viewed (arched upper windows).

Chosen GERS `759db213-3c3c-4516-b1fb-1b8ede212560` v1, area 1598.7m2, sources ['OpenStreetMap'].
Identity: held merged: 1598.7m2 at 5.9m is merged Mercantile block shared with 04000700; western strip interpreted, shared GERS grouped. Status: held pending judge — merged footprint shared with 04000700 Mercantile; strip interpretation.
Anchor = footprint ring vertex-mean (-97.0322565750, 47.9265607750), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 11.3m. Principal footprint frame -39.48 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.3: "3-bay arched Italianate front and storefront absent; merged-footprint strip shared with 04000700." Stage-5 fix in `sculpt.py` `refine()`: 3-bay arched Italianate S front with storefront/awning/sign band, 4-bay arched W side and bracketed cornice (merged strip still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
