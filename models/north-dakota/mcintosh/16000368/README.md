---
nrhp_ref: '16000368'
name: Zeeland Hall
state: north-dakota
county: McIntosh
city: Zeeland
address: 211 S. Main Ave.
gers_id: 93fc2f5b-3aa5-4186-8e50-1637ee3995c9
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Yellow stucco and
  side windows improved, but bell tower remains small and front fanlight/bullet symmetry/13-window N/S
  rhythm do not fully read.
lon: -99.82997505
lat: 45.9715123125
eave_height_m: 6.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000368
  photos_digitized: false
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Yellow stucco
    and side windows improved, but bell tower remains small and front fanlight/bullet symmetry/13-window
    N/S rhythm do not fully read.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 2.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.82997505
  lat: 45.9715123125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000da82ef471bf558c0ba6180e959fc46407b63ad461bf558c0e9691bda5bfc4640628ed4311df558c03c6876dd5bfc4640cdcefd301df558c03cd807fe5cfc46403b41518f23f558c0a11342075dfc464023ff829323f558c03370404b57fc464080ec9a351df558c039752f4157fc46408c0d82331df558c00e60dbec59fc4640da82ef471bf558c0ba6180e959fc4640
  bbox:
  - -99.8302964
  - 45.9714128
  - -99.8297898
  - 45.971589
publishable: false
---

# 16000368 — Zeeland Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized (Photos PDF not digitized; Text PDF figures used).

## Evidence + match decision

Zeeland Hall (1936 WPA Colonial Revival), 211 S Main Ave, Zeeland. Section 7 +
Text-PDF photos viewed: one-story modified rectangle 58ft E/W sides x 98ft N/S
elevations, poured concrete yellow stucco, front-gable asphalt roof facing Main
west, wooden bell tower rounded arches four sides pyramidal roof on centre front
entry, central section higher wood-frame medium-pitch gable, N/S wings half-hip
roofs; symmetrical facade recessed double doors fanlight sunburst above, bullet
windows flanking 4/4 sash above entry, 4-light windows flanking entry, ZEELAND
HALL 1936 lettering (board only); N/S elevations thirteen 4-light windows each,
bullet window W covered, door E; 1946 E addition concrete block clipped gable,
jail cells barred windows, fire-truck overhead door east.

Chosen GERS `93fc2f5b-3aa5-4186-8e50-1637ee3995c9` v2, score 90.0, 0.0m from
NRHP point, 645.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint 645m2, main block 30.1x19.4m vs nomination 98x58ft + E 1946 addition, front W Main Ave.
Anchor = footprint ring vertex-mean (-99.82997505, 45.9715123125), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 11.8m. One story central eave 6.8m/gable 9.4m/bell tower 11.8m from Text-PDF photos; Overture height 6.21m. Photos PDF not digitized.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

yellow-stucco wall factor, full thirteen 4-light windows each N/S at regular spacing, enlarged bell tower (rounded arches 4 sides, cornice, pyramidal roof), larger fanlight + lettering board, symmetric bullet windows kept.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
