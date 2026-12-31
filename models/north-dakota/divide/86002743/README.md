---
nrhp_ref: '86002743'
name: Nielsen, Niels, Fourteen-Side Barn Farm
state: north-dakota
county: Divide
city: Noonan
address: ND 38
gers_id: a10e4da5-0766-4a12-ab4e-5a86f002a093
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Continuous 14-section
  roof and panel doors/windows fixed the split tier, but roof reads as a tall smooth dome vs the lower
  gambrel profile in Photo 10.
lon: -102.959732
lat: 48.8317956
eave_height_m: 4.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002743
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Continuous 14-section
    roof and panel doors/windows fixed the split tier, but roof reads as a tall smooth dome vs the lower
    gambrel profile in Photo 10.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -102.959732
  lat: 48.8317956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075cde49b6dbd59c0d9af3bdd796a4840454948a46dbd59c02fa699ee756a4840d0807a336abd59c05e2a36e6756a4840e7c2482f6abd59c00934d8d4796a484075cde49b6dbd59c0d9af3bdd796a4840
  bbox:
  - -102.959817
  - 48.831723
  - -102.959606
  - 48.831844
publishable: false
---

# 86002743 — Nielsen, Niels, Fourteen-Side Barn Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Niels Nielsen Fourteen-Side Barn (1914), Noonan vicinity. Section 7 + Photo 10 viewed: round barn kit, identical wall panels each with pedestrian door + window left, fixed 4-light 2/2 windows, large door north side (photo: large overhead door south-facing view), gambrel-profile roof in 14 sections rising from wall corners to low cupola, rock+concrete foundation, white horizontal siding, shingled roof.
Match: certain: point-in-footprint score 90; footprint square 15.5x13.4m is ML simplification of 14-sided round barn, modelled round within it.
Chosen GERS `a10e4da5-0766-4a12-ab4e-5a86f002a093` v4, score 90.0, 0.0m from
NRHP point, 205.5m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.959732, 48.8317956), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 10.5m. Eave 4.2m/cupola 10.5m from photo proportions (diameter ~15m).
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stepped double-tier roof replaced with a continuous 14-section gambrel-profile roof (two sloped tiers, no gap/band) to a low cupola; panel pedestrian doors/windows and large door resized to panel width with corner panel seams; centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
