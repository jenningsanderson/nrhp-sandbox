---
nrhp_ref: '93001550'
name: Rehm, Louis, Barn
state: north-dakota
county: Morton
city: Hebron
address: 2.5 mi. N of Hebron
gers_id: 6268a437-5bda-43ab-b7a3-76f63b12be8b
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gothic-arch profile
  still reads faceted gable with strip overlays; X-braced doors/small windows present but coarse; identity
  assumptive.
lon: -102.0639114077
lat: 46.927021
eave_height_m: 4.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001550
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gothic-arch profile
    still reads faceted gable with strip overlays; X-braced doors/small windows present but coarse; identity
    assumptive.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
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
  lon: -102.0639114077
  lat: 46.927021
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001366dafe158459c014c6bbc8a9764740b35da10f168459c043160e29ab76474028ad09b31a8459c02c4a09c1aa7647404ce2ac881a8459c0990c6c3aa7764740f9e6edbe198459c0cec3094ca7764740b1097ab9198459c0ec8090d1a67647409b2f40ec168459c0f2e1a30fa7764740952a51f6168459c0c87663e6a7764740cb2c42b1158459c08ce8e802a8764740f5abefb2158459c07ad91b21a876474090a4ff40148459c02709d341a8764740849a2155148459c0a9b3a4eda97647401366dafe158459c014c6bbc8a9764740
  bbox:
  - -102.0641296
  - 46.9269659
  - -102.0637362
  - 46.9270984
publishable: false
---

# 93001550 — Rehm, Louis, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Gothic-arch (arched-roof) dairy barn on concrete foundation, long rectangular plan, side lean-to addition with own gable, large X-braced doors in gable ends, small square windows in rows along sides and ends, two cupolas on ridge, windmill excluded. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `6268a437-5bda-43ab-b7a3-76f63b12be8b` v4, score 23.4, dist 16.6m,
area 319.0m2, sources ['Microsoft ML Buildings']. Identity: held assumptive nearest: 319.0m2 29.3x13.5m footprint 16.6m from point; barn scale/plan converges.
Status: held pending judge. Held: assumptive nearest <=25m (16.6m, score 23.4 <34).
Anchor = footprint ring vertex-mean (-102.0639114077, 46.927021), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.0m, total 9.2m. Eave 4.0m; arched/gable ridge total 9.2m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Gothic-arch roof profile overlaid as four shed strips (steep eaves to curved peak) over the gable, X-braced end doors as stepped diagonal battens, upper small-square window rows both sides plus end windows, lean-to windows and trim band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
