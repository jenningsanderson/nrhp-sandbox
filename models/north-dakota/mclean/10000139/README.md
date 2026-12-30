---
nrhp_ref: '10000139'
name: Ingersoll School
state: north-dakota
county: McLean
city: Washburn
address: 11 mi N on Alt 200, R. 2 mi on Hwy 200, turn R for .4 mi on gravel
gers_id: ae977a77-001b-4d20-8796-d30bbcfcd1a3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Identity still held
  on UTM reassignment with text-only evidence; shuttered rhythm now present but only partly legible and
  west porch/entry is on the unseen face.
lon: -100.9922115
lat: 47.451512
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000139
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Identity still
    held on UTM reassignment with text-only evidence; shuttered rhythm now present but only partly legible
    and west porch/entry is on the unseen face.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.9922115
  lat: 47.451512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2a19bfd813f59c0cde67118ccb94740b2a19bfd813f59c099d9e731cab94740d7f9b7cb7e3f59c099d9e731cab94740d7f9b7cb7e3f59c0cde67118ccb94740b2a19bfd813f59c0cde67118ccb94740
  bbox:
  - -100.992309
  - 47.451483
  - -100.992114
  - 47.451541
publishable: false
---

# 10000139 — Ingersoll School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1885 one-room school 20x30ft, 10x12ft west entry addition 1903, wood siding, stone foundation, gable roof wood shingles, door west, windows north/south, shuttered. Photos not digitized; Text Section 7 read.

Chosen GERS `ae977a77-001b-4d20-8796-d30bbcfcd1a3` v4, score 0.0, dist 215.2m,
area 94.8m2, sources ['Microsoft ML Buildings']. Identity: reassigned: nomination UTM 14/349832/5257264 converts to candidate centroid; GIS point 215m north rejected; held.
Status: held pending judge. Held: reassigned by nomination UTM to sole footprint 215m S of NRHP GIS point; identity held.
Anchor = footprint ring vertex-mean (-100.9922115, 47.451512), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.4m, total 5.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Massing shrunk inside the oversize footprint to the documented 20x30ft school + 10x12ft west entry; shutter pairs added to the regular 3-window north/south rhythm and a post-supported west porch over the entry/steps (text-only, photos not digitized). Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
