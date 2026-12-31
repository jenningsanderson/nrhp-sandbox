---
nrhp_ref: '80002914'
name: Linwell, Martin V., House
state: north-dakota
county: Grand Forks
city: Northwood
address: 316 S. Raymond St.
gers_id: b6f3eeaa-e0fe-4855-8692-dcad036164f8
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Turret/bay/porch
  enlarged; Queen Anne gable front, varied siding and bellcast turret roof still simplified, porch is
  flat canopy.
lon: -97.5685658
lat: 47.73241675
eave_height_m: 8.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002914.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002914.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002914
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Turret/bay/porch
    enlarged; Queen Anne gable front, varied siding and bellcast turret roof still simplified, porch is
    flat canopy.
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
  lon: -97.5685658
  lat: 47.73241675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c71b4fba636458c0c1b975edc1dd4740ba980b01656458c0a977a7f1c1dd47406195c107656458c010c58954bddd474069d43208626458c04049264cbddd4740aa95ae05626458c0da63d817bfdd47407af76cc2626458c003e38519bfdd4740f1587dbf626458c026b330fac0dd4740263b91bb636458c0e5f1b4fcc0dd4740c71b4fba636458c0c1b975edc1dd4740
  bbox:
  - -97.5686664
  - 47.7323394
  - -97.5684828
  - 47.7324812
publishable: false
---

# 80002914 — Linwell, Martin V., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Martin V. Linwell House, late Queen Anne 3-story wood frame, square plan, fieldstone foundation, octagonal corner turret with bellcast shingled roof, semicircular bay tower, wide 1-story porch with Tuscan columns, steep gables, varied siding; text + photos viewed.

Chosen GERS `b6f3eeaa-e0fe-4855-8692-dcad036164f8` v1, area 168.1m2, sources ['OpenStreetMap'].
Identity: assumptive: 168.1m2 at 8.3m in Northwood; no rival house of scale. Status: held pending judge — assumptive nearest 8.3m, score 31.7.
Anchor = footprint ring vertex-mean (-97.5685658000, 47.7324167500), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 12.2m. Principal footprint frame 89.56 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 3.1: "Octagonal turret/bellcast roof and semicircular bay weak; varied Queen Anne siding/gables simplified." Stage-5 fix in `sculpt.py` `refine()`: enlarged octagonal turret with two-tier bellcast roof, semicircular bay with conical cap, wrap porch with Tuscan columns/rail and regular upper sash. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
