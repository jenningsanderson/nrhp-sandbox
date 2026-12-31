---
nrhp_ref: '89001753'
name: US Post Office--Oakes
state: north-dakota
county: Dickey
city: Oakes
address: 611 Main Ave.
gers_id: 68eb0b69-fafd-471e-a7b3-036023209611
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Bronze lamps/cheek
  blocks overscaled vs photo; limestone name/date block still not legible as such, rear volume plain.
lon: -98.0912846625
lat: 46.139143525
eave_height_m: 5.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001753
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Bronze lamps/cheek
    blocks overscaled vs photo; limestone name/date block still not legible as such, rear volume plain.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 4
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.0912846625
  lat: 46.139143525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d3a98658d88558c0651d8eaed211474091e80a5bd88558c084280417d0114740677dca31d98558c019e8da17d01147401a9b6736d98558c0b63412fcca114740c8ed974fd68558c0ce76e0f7ca11474015d0fa4ad68558c0302aa913d0114740744b6194d68558c0302aa913d0114740806c4892d68558c0111f33abd2114740d3a98658d88558c0651d8eaed2114740
  bbox:
  - -98.0913826
  - 46.1390066
  - -98.0912044
  - 46.139242
publishable: false
---

# 89001753 — US Post Office--Oakes

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

One-story red-brick post office facing south on Main Ave mid-block, American bond, 12/8 windows, concrete front steps/cheek blocks, bronze lamps, limestone date/name block, stone-coped parapet, flat rubber-membrane roof, central entry. Photo viewed.

Chosen GERS `68eb0b69-fafd-471e-a7b3-036023209611` v2, score 26.0, dist 31.5m,
area 310.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned by name-sim 0.70 'Oakes Post Office' 31.5m; nearest Starion bank footprint rejected; held.
Status: held pending judge. Held: reassigned to named Oakes Post Office footprint; nearer Starion bank rejected, held.
Anchor = footprint ring vertex-mean (-98.0912846625, 46.139143525), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 6.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Limestone name/date block enlarged with inset panel, bronze lamps and cheek blocks flanking the steps, stone-coped parapet bands on main and rear volumes, symmetric four-window front around the central entry, and a rear loading door differentiating the rear volume. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
