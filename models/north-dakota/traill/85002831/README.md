---
nrhp_ref: '85002831'
name: Delchar Theater
state: north-dakota
county: Traill
city: Mayville
address: 20 W. Main St.
gers_id: 868de78c-d79a-4c8a-957e-5cecc8456b44
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Marquee/ticket booth
  now legible, but flat-arch facade opening and 19/27 numerals remain weak and long walls are plain.
lon: -97.3269884
lat: 47.5003023
eave_height_m: 6.4
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002831
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Marquee/ticket
    booth now legible, but flat-arch facade opening and 19/27 numerals remain weak and long walls are
    plain.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.3269884
  lat: 47.5003023
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e05229d1ed5458c05e58ed5003c04740ac90f293ea5458c06f8f94e304c04740e09d7c7aec5458c01ec0c7050cc04740b6494563ed5458c0814bb6700fc0474020ac10a0f05458c070140fde0dc04740e05229d1ed5458c05e58ed5003c04740
  bbox:
  - -97.3271866
  - 47.5001012
  - -97.3268175
  - 47.5004712
publishable: false
---

# 85002831 — Delchar Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1.5-story tan raked-brick Art Deco theatre 1927, brown brick perimeter band, cubic form, large flat-arch facade opening (south) with recessed ticket booth + double doors, 1945 neon marquee, two 1/1 upper windows, 19/27 date numerals, simple brick cornice. Photo viewed (from south).

Chosen GERS `868de78c-d79a-4c8a-957e-5cecc8456b44` v1, score 39.3, dist 0.7m,
area 601.7m2, sources ['OpenStreetMap']. Identity: confident: score 39.3, dist 0.7m.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.3269884, 47.5003023), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 7.1m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): flat-arch facade opening, recessed ticket booth, 19/27 numeral plaques and a trimmed marquee made legible; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
