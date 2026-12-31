---
nrhp_ref: '79001771'
name: Masonic Block
state: north-dakota
county: Cass
city: Fargo
address: 11 S. 8th St.
gers_id: ba523466-ad44-408b-9f43-5460b6bc3e09
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gabled parapet and
  storefront bays added; recessed Gothic arch/name plate still weak, side elevation blank.
lon: -96.79146735
lat: 46.87417678333333
eave_height_m: 11.0
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001771
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gabled parapet
    and storefront bays added; recessed Gothic arch/name plate still weak, side elevation blank.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.79146735
  lat: 46.87417678333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009a18dc20a43258c0e0635529e26f4740be3676e4a33258c0c6cd5fd7e56f474074a61a07a83258c0258ee156e66f474098ef2ab5a83258c05a457f68e66f4740eb2f05b5a93258c09c340d8ae66f4740c7116bf1a93258c0b6ca02dce26f47409a18dc20a43258c0e0635529e26f4740
  bbox:
  - -96.7916225
  - 46.8740894
  - -96.7912532
  - 46.874223
publishable: false
---

# 79001771 — Masonic Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1884 Masonic Block, 3 stories, red brick, six ground bays (five storefront windows + door), tall 2nd/3rd windows with colored-glass transoms, recessed Gothic arch with tin name plate, gabled parapet/finial, 1916 Main Ave wing; photo viewed. Principal 8th St block modelled.

Chosen GERS `ba523466-ad44-408b-9f43-5460b6bc3e09` v3, area 338.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: reassigned to named Masonic Block footprint at 11 S 8th St; GIS point ~1km S in housing rejected. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.79146735, 46.87417678333333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 13.6m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.7: "Gabled parapet/finial, recessed Gothic arch/name plate and six storefront bays absent/weak." Stage-5 fix in `sculpt.py` `refine()`: gabled E parapet with finial, recessed Gothic arch with name plate, and six regular storefront bays with piers. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
