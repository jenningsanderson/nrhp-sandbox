---
nrhp_ref: '10000072'
name: Brooks River Historic Ranger Station
state: alaska
county: Dillingham
city: King Salmon
address: Shore of Naknek Lake, just N. of the Brooks River Mouth in Katmai National Park and Preserve
gers_id: 20349d1f-b164-41f8-87b6-d75124992186
status: finished
held_reason: null
lon: -155.77822228333335
lat: 58.55614166666666
eave_height_m: 2.7
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000072
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: 45fb3430-e3c4-4825-ac34-1f7614c354f3
  judge_agent: 021f2dc4-cd8c-4849-bda2-8242794bd063
  fix_agent: 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5
  rejudge_agent: 9133ed03-198e-4b91-81ac-8cbac86b4768
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.77822228333335
  lat: 58.55614166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000087b88322e77863c0b9c7d2872e474d4037e2c96ee67863c0599187742e474d40dbb97a5fe67863c02e200fd830474d400c74ed0be87863c02849320631474d40575f5d15e87863c02f826b932f474d4090cb6e1ce77863c0948f93782f474d4087b88322e77863c0b9c7d2872e474d40
  bbox:
  - -155.77833557128906
  - 58.55609893798828
  - -155.77810668945312
  - 58.556190490722656
publishable: true
---

# 10000072 - Brooks River Historic Ranger Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photo. No generic generator, no photo textures.
Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/4.0/4.0/3.5/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Text PDF photos viewed (Photos PDF placeholder); Section 7 read.)

- "originally measured 17'4\" x 21'6\"" single story log, dark brown, east-west gable
- "1998, rectangular-shaped addition, measures 12' x 26' and is oriented north to south"
- "giving the current building an \"L\" shape"

## Match decision

confident score 51.6, 2.1m, OSM name Brooks Camp Visitor Center = current use. L footprint matches historic cabin + 1998 addition L plan.
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: footprint-rooted main mass(es) and roof form from Section 7/photo.
2. Openings/features: doors, windows, porch/tower/dormers as documented.
3. Materials/refinement: foundation band, chimneys/crosses/trim.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: Section 7 openings, west hipped porch, narrowed addition (see Judge reviews). Candidate = stage 5.

## Palette / heights

Dark-brown historic log cabin (log-course banding) + split-log-veneer addition (sparser paler courses), brown/green metal-shingle roofs. Eave 2.7m, ridge 4.3m.

## Gaps

- Addition narrowed to documented width, so it no longer fills the L footprint's full width; enclosed-porch link is inferred massing between cabin and addition; NE roof is the addition N-S gable, not the documented E-W gable extension over the NE section.
- Log cache west not modelled (separate structure, flagged); addition south window inferred.
- Unseen elevations inferred; heights from documented dimensions/photo proportion (no Overture height).

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 021f2dc4-cd8c-4849-bda2-8242794bd063): massing 3.5 / openings 2.5 / features 2.5 / materials 3.5 / footprint 4.0, mean 3.20, HELD.

Stage 5 fix 2026-12-30 (fix agent 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5, did not judge): openings rebuilt per Section 7 current appearance: historic N and S nine-light windows (one each), west door; 1998 north small covered porch (posts, hipped roof, steps both sides) + six-light door + large window east of it; NE three-window group (tall centre pane flanked by two); invented east door/window and extra north cabin windows removed; east porch posts/deck removed; 1991 open west porch added (6' x 14'2" deck, four poles, modified hipped roof); addition narrowed to documented 12' x 26' (3.66 x 7.92 m) with east face on the L footprint edge and an enclosed-porch link filling the gap to the historic cabin; split-log veneer differentiated by sparser paler courses + plank-on-grade foundation band vs historic log banding/rock foundation. Log cache west remains unmodelled (separate structure, flagged).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.8 (massing/openings/features/materials/footprint 4.0/4.0/4.0/3.5/3.5), footprintProblem `none`.
