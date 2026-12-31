---
nrhp_ref: '86002752'
name: Funseth, Carlott, Round Barn
state: north-dakota
county: Grand Forks
city: Kempton
address: ND 38
gers_id: 7a918716-26d1-435c-b52e-5fb417d54d64
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Rectangular assumptive
  footprint (29.6m) for a round barn; model diameter ~10.5m vs documented 46ft.
lon: -97.5992815
lat: 47.7798065
eave_height_m: 6.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002752
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Rectangular assumptive
    footprint (29.6m) for a round barn; model diameter ~10.5m vs documented 46ft.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 4
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.5992815
  lat: 47.7798065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000071a94a5b5c6658c0ae65321ccfe3474014234be6586658c0ae65321ccfe3474014234be6586658c0a04fe449d2e3474071a94a5b5c6658c0a04fe449d2e3474071a94a5b5c6658c0ae65321ccfe34740
  bbox:
  - -97.599387
  - 47.779758
  - -97.599176
  - 47.779855
publishable: false
---

# 86002752 — Funseth, Carlott, Round Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

1909 Funseth round barn 46ft diameter 2 stories conical wood-shingle roof hay dormers cream paint brown mow band; photo viewed. Overture footprint rectangular, round form rooted in its extents.

Chosen GERS `7a918716-26d1-435c-b52e-5fb417d54d64` v4, area 170.5m2, score 10.4, dist 29.6m, sources ['Microsoft ML Buildings'], evidence [].
Identity: held: assumptive 29.6m score10.4, rectangular footprint for round barn. Status: held.
Anchor = footprint ring vertex-mean (-97.5992815, 47.7798065), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.0m, total 11.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.2: "Round form, conical roof and hay dormer read well, but footprint is rectangular/assumptive (29.6m) and an invented base platform surrounds it." Stage-5 fix in `sculpt.py` `refine()`: invented square base platform removed and replaced by a brown mow band and foundation ring on the round wall itself, larger hay dormer, mow door and upper windows, and roof cap (rectangular/assumptive footprint unchanged, still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
