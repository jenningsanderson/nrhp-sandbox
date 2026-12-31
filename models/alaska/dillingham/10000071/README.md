---
nrhp_ref: '10000071'
name: Brooks Camp Boat House
state: alaska
county: Dillingham
city: King Salmon
address: Shore of Naknek Lake, just N. of the Brooks River Mouth in Katmai National Park and Preserve
gers_id: a0f7dca2-6f83-4620-85a6-8eb0c131e13e
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -155.7785749
lat: 58.556662975
eave_height_m: 2.6
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000071
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: 45fb3430-e3c4-4825-ac34-1f7614c354f3
  judge_agent: 021f2dc4-cd8c-4849-bda2-8242794bd063
  fix_agent: 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5
  rejudge_agent: 9133ed03-198e-4b91-81ac-8cbac86b4768
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.7785749
  lat: 58.556662975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c40a374e97863c079dc01e841474d40cf21bab1ea7863c09d56c0f341474d4017ff2db7ea7863c03308628f3f474d40531d177ae97863c07acecc823f474d400c40a374e97863c079dc01e841474d40
  bbox:
  - -155.77865600585938
  - 58.55662536621094
  - -155.77847290039062
  - 58.55670166015625
publishable: false
---

# 10000071 - Brooks Camp Boat House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photo. No generic generator, no photo textures.
Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Text PDF current photos 1-5 viewed (Photos PDF not digitized - placeholder); Section 7 read.)

- "rectangular shaped log cabin, measuring approximately 21'6\" x 16'6\""
- "The west has two six-light windows... and a non-historic, solid wood door"
- "The north and south walls each have three centrally located, adjacent six-light windows"
- "roof is shingled with natural wood shakes which cover the original green corrugated metal"

## Match decision

assumptive nearest 6.4m, OSM name Ranger Station = current use. Documented cabin 21.5x16.5ft (33m2) vs footprint 71.6m2; cabin modelled centred, footprint too-big.
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: footprint-rooted main mass(es) and roof form from Section 7/photo.
2. Openings/features: doors, windows, porch/tower/dormers as documented.
3. Materials/refinement: foundation band, chimneys/crosses/trim.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: east boat doors + log-course banding (see Judge reviews). Candidate = stage 5.

## Palette / heights

Dark-brown log walls with horizontal log-course banding, wood-shake roof, pale plywood east boat doors. Eave 2.6m, ridge 3.9m.

## Gaps

- Footprint twice documented area (too-big); anchor unverified; no ~33 m2 candidate in alaska-matches.json re-check.
- Unseen elevations inferred; heights from documented dimensions/photo proportion (no Overture height).

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 021f2dc4-cd8c-4849-bda2-8242794bd063): massing 4.0 / openings 3.0 / features 3.0 / materials 3.5 / footprint 2.0, mean 3.10, HELD.

Stage 5 fix 2026-12-30 (fix agent 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5, did not judge): east double plywood boat-storage doors added (paired plain-plywood leaves, centre seam, strap hinges, centred on east gable); horizontal log-course banding added over clapboard texture; cabin NOT enlarged to fill the 71.6 m2 footprint (candidates in alaska-matches.json, Overture 2026-12-16.0: nearest 71.6 m2 named Ranger Station, no ~33 m2 footprint listed), anchor stays unverified.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.0), footprintProblem `too-big`.
