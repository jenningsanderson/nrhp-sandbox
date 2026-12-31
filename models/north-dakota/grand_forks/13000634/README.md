---
nrhp_ref: '13000634'
name: Skarsbo Apartments
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 204 & 210 N. 6th St.
gers_id: 416d6617-8152-46e9-8dc2-f8e91f7a2410
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Triple-window projecting
  bays now read; only principal building of twin pair + cottage, diapered brick/label molds thin.
lon: -97.0358774
lat: 47.9245672
eave_height_m: 11.0
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000634
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Triple-window
    projecting bays now read; only principal building of twin pair + cottage, diapered brick/label molds
    thin.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.0358774
  lat: 47.9245672
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000376046674f4258c00981012956f64740974341df4c4258c08e3d7b2e53f64740f9742b3a484258c043739d465af64740989130c24a4258c0beb623415df64740376046674f4258c00981012956f64740
  bbox:
  - -97.0360964
  - 47.9244135
  - -97.0356584
  - 47.9247209
publishable: false
---

# 13000634 — Skarsbo Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Skarsbo Apartments: two nearly identical 3-story Period Revival brick apartment buildings (Ambassador/President) on raised basements + caretaker cottage, diapered contrasting brick, label molds, projecting bays, windows grouped in threes; Section 7 read, Photos placeholder.

Chosen GERS `416d6617-8152-46e9-8dc2-f8e91f7a2410` v2, area 492.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain footprint (point-in, 492.0m2) but complex partial - held. Status: held pending judge — complex: principal apartment building only; twin building + caretaker cottage excluded.
Anchor = footprint ring vertex-mean (-97.0358774000, 47.9245672000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.0m, total 11.7m. Principal footprint frame 48.38 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.7: "Only principal building of twin Period Revival pair + cottage; diapered brick, label molds, projecting bays, triple windows absent." Stage-5 fix in `sculpt.py` `refine()`: three projecting S bays with triple windows and label molds per floor, diapered-brick trim blocks, arched entry (twin/cottage still unmodelled, flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
