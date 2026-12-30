---
nrhp_ref: '14000896'
name: Depression Era Work Relief Construction Features at Double Ditch Indian Village Site State Historic
  Site
state: north-dakota
county: Burleigh
city: Bismarck
address: ND 1804
gers_id: 317ce6ea-277b-4ff8-8244-a1e37ae0676c
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Footprint reassigned
  232m and photos not digitized; battered base is a dark band and sign frame/log supports barely legible.
lon: -100.9009217
lat: 46.9364712
eave_height_m: 2.7
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000896
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Footprint reassigned
    232m and photos not digitized; battered base is a dark band and sign frame/log supports barely legible.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -100.9009217
  lat: 46.9364712
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002df7b825a83959c07c629d2adf77474038883144a93959c029644227df774740afe94141a93959c047832568dd774740a458c922a83959c09b81806bdd7747402df7b825a83959c07c629d2adf774740
  bbox:
  - -100.9009562
  - 46.9364443
  - -100.9008872
  - 46.936498
publishable: false
---

# 14000896 — Depression Era Work Relief Construction Features at Double Ditch Indian Village Site State Historic Site

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

WPA stone shelter: 21ft long, 18ft8 wide rectangular portion + half-circle low wall west, 7ft sidewalls sloping outward to base, full east wall with embedded sign frame, centred south opening 5ft, north opening, log-supported gable roof wood shingles, flagstone floor. Photos not digitized (text only). OSM footprint 6x7m at 232m matches shelter dims, reassigned.

Chosen GERS `317ce6ea-277b-4ff8-8244-a1e37ae0676c` v1, score 0.0, dist 229.1m,
area 30.8m2, sources ['OpenStreetMap']. Identity: reassigned dimension-matching footprint 232m; text-only; held.
Status: held pending judge. Held: reassigned footprint 232m from GIS point, photos not digitized; identity held.
Anchor = footprint ring vertex-mean (-100.9009217, 46.9364712), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 2.7m, total 4.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): battered stone wall base, embedded east sign frame and log roof supports made legible; reassigned footprint / text-only evidence unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
