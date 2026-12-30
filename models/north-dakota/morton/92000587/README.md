---
nrhp_ref: '92000587'
name: Dunlap, Stuart, House
state: north-dakota
county: Morton
city: Mandan
address: 201 7th Ave.
gers_id: 43ec4dde-79db-45f5-a3cf-314f0f688e64
status: finished
held_reason: null
lon: -100.90082742
lat: 46.8262174667
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000587
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.90082742
  lat: 46.8262174667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000f948efc0a53959c0c18b63c9c169474040b09932a63959c060ed8387c46947400e93baaea93959c096349078c3694740d34cf73aa93959c0681888afc0694740ce058948a83959c091f359f9c06947402709d341a83959c0808868cfc06947403fef7cf5a73959c07422669bc0694740bc9d3358a73959c0df90a1bec0694740e0d2d62da73959c0e51fc720c1694740878a71fea63959c0b59b2a29c1694740754d92f8a63959c0f1fb92e8c0694740c9207711a63959c0af68290fc16947400498e8e2a53959c03e51233ec1694740c9c452c9a53959c07f6ec383c1694740f948efc0a53959c0c18b63c9c1694740
  bbox:
  - -100.9009816
  - 46.8261904
  - -100.9007418
  - 46.8263101
publishable: true
---

# 92000587 — Dunlap, Stuart, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

26x44ft house on granite fieldstone foundation, 2.5-story hipped-roof cube, late Queen Anne, front gable with decorative shingle cladding, balustraded porch of Doric columns on square paneled bases, lattice porch skirt, balcony above front entry capped by projecting gable with semicircular Colonial window and rounded shingle butts, deep south bay/oriel with 1/1 sash each side both stories. Section 7 read 2026-12-30; Photos first pages interior, exterior form from text.

Chosen GERS `43ec4dde-79db-45f5-a3cf-314f0f688e64` v2, score 39.6, dist 0.4m,
area 178.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: score 39.6 >=34, 0.4m from NRHP point, 178.3m2, Overture height 6.33m.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.90082742, 46.8262174667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.2m. Eave 7.0m 2.5 stories; hipped ridge/front gable total 10.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Decorative-shingle courses on the front gable/dormer, semicircular disc window over the balcony door, balcony balustrade, lattice porch-skirt slats, paneled column bases, oriel side sash with muntins and brackets. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
