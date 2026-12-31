---
nrhp_ref: '86003741'
name: Fargo City Detention Hospital
state: north-dakota
county: Cass
city: Fargo
address: 57 Eleventh Ave. N
gers_id: 15bb5b1a-eeb2-45bd-881d-b6cffbd09ce0
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick palette and
  Corinthian porch platform improved; side blank, windows sparse, assumptive footprint.
lon: -96.77754261666666
lat: 46.88916386666667
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003741
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick palette
    and Corinthian porch platform improved; side blank, windows sparse, assumptive footprint.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -96.77754261666666
  lat: 46.88916386666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006d73637ac23158c0ebff1ce6cb71474037d3ce7ac23158c0141d6e2ccd714740266b798ac13158c0a9dc442dcd7147401a4a928cc13158c0ff3d78edd27147402bc9f08ec23158c0ff3d78edd2714740c088c78fc23158c010a331a4d4714740601e32e5c33158c07be35aa3d471474096bec6e4c33158c06a7ea1ecd27147403c2b0e0cc53158c0d6becaebd2714740484cf509c53158c0ea9dc02acd71474036cd9607c43158c07f5d972bcd714740a20dc006c43158c0c1806fe4cb7147406d73637ac23158c0ebff1ce6cb714740
  bbox:
  - -96.7776518
  - 46.8890348
  - -96.7774378
  - 46.8893018
publishable: false
---

# 86003741 — Fargo City Detention Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Fargo City Detention Hospital: 2-story brick/concrete, functional plan, little ornament except Corinthian porch columns, raised entry porch with steps, tall rectangular windows, plain parapet/hipped roof; photo viewed.

Chosen GERS `15bb5b1a-eeb2-45bd-881d-b6cffbd09ce0` v2, area 384.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: assumptive nearest footprint 9.9m, score 30.1 (below 34). Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.77754261666666, 46.88916386666667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 9.0m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.6: "Corinthian porch columns and raised entry weak; palette tan vs brick/concrete." Stage-5 fix in `sculpt.py` `refine()`: brick-red wall palette (was tan), four Corinthian porch columns with capitals/entablature on a raised platform with rails, and regular tall S windows. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
