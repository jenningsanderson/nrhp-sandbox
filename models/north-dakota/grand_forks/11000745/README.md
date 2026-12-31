---
nrhp_ref: '11000745'
name: B'nai Israel Synagogue and Montefiore Cemetery
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 601 Cottonwood St. & 1450 N. Columbia Rd.
gers_id: cfd27ad2-a212-48e6-a136-9f5ee0bcc3dc
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Deco glazing/fins
  added; four-volume composition and apse still weak, cemetery excluded, close rival footprint.
lon: -97.0313737
lat: 47.916663375
eave_height_m: 6.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000745
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Deco glazing/fins
    added; four-volume composition and apse still weak, cemetery excluded, close rival footprint.
  sculptor_agent: tranche-m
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
  lon: -97.0313737
  lat: 47.916663375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000635a400d044258c0b6deca6d56f54740c8957a16044258c0bd03972254f54740ca5f6b00004258c064d23a0554f54740652431f7ff4158c0f26c455156f54740635a400d044258c0b6deca6d56f54740
  bbox:
  - -97.0314995
  - 47.9166266
  - -97.0312479
  - 47.9167001
publishable: false
---

# 11000745 — B'nai Israel Synagogue and Montefiore Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

B'nai Israel Synagogue (1938) Art Deco, cream stucco over light wood framing, flat/low-slope roofs, four volumetric elements (vestibule, sanctuary, classrooms, semicircular apse), symmetrical linear plan; Section 7 read, Photos placeholder. Montefiore Cemetery excluded.

Chosen GERS `cfd27ad2-a212-48e6-a136-9f5ee0bcc3dc` v4, area 145.2m2, sources ['Microsoft ML Buildings'].
Identity: held: 145.2m2 at 5.9m chosen; 130.5m2 rival at 11.6m flagged. Status: held pending judge — score 34.1 with close rival 28.4 at 11.6m; cemetery excluded.
Anchor = footprint ring vertex-mean (-97.0313737000, 47.9166633750), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.0m, total 7.0m. Principal footprint frame -1.18 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "Art Deco detailing and four-volume composition weak; semicircular apse only legible from opposite; cemetery excluded." Stage-5 fix in `sculpt.py` `refine()`: stepped Deco parapet, vertical fins, grouped tall S glazing with chevron bands and arched entry; apse windows on N (cemetery still excluded). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
