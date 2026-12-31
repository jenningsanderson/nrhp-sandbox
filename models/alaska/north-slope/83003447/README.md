---
nrhp_ref: '83003447'
name: Utkeagvik Church Manse
state: alaska
county: North Slope
city: Barrow
address: Off Momegan St.
gers_id: 54ef1e74-9634-4b82-91ec-ab5407aa6635
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -156.78353936666667
lat: 71.29232940555556
eave_height_m: 5.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003447
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: 45fb3430-e3c4-4825-ac34-1f7614c354f3
  judge_agent: 021f2dc4-cd8c-4849-bda2-8242794bd063
  fix_agent: 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5
  rejudge_agent: 9133ed03-198e-4b91-81ac-8cbac86b4768
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.78353936666667
  lat: 71.29232940555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000c7bdf90d139963c0d7d2ed36b9d25140a73cba11169963c0b9a5d590b8d251401fecb9f1139963c0626c7c81b4d25140c392bc84149963c0155c0762b4d25140de9d6b4e149963c0c8ef6dfab3d25140e14ca7d0149963c0cedd53deb3d25140f0f15366149963c05163e712b3d251408807deda139963c03f541a31b3d251400837be9b139963c051f0b9b8b2d25140ada7b118109963c0d46f157ab3d25140920f30a9109963c0e5057d8eb4d251400dc7f319109963c09e561badb4d25140f2e95674109963c06280e959b5d25140b6132521119963c003339534b5d25140415eb46c129963c02bd780adb7d251406ec0e787119963c0ae9e93deb7d251406b3c22f0119963c078fb62a5b8d25140703e75ac129963c0c5afb37cb8d25140c7bdf90d139963c0d7d2ed36b9d25140
  bbox:
  - -156.78395080566406
  - 71.29215240478516
  - -156.783203125
  - 71.29255676269531
publishable: false
---

# 83003447 - Utkeagvik Church Manse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photo. No generic generator, no photo textures.
Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 4.0/3.0/3.5/3.5/2.0), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos 1,2,5 viewed; Section 7 read.)

- "two-story, gambrel-roofed, Dutch Colonial-style, rectangular in shape, with a gabled-dormer entry vestibule, a front porch, and side and rear additions"
- "exterior finish... wood shingles painted green, with white window frames"
- "north (front) facade... two first floor windows, the entrance vestibule and front porch"

## Match decision

score 39.6, 0.4m, but merged outline. 632.5m2 merged church/manse outline; manse modelled at north end at NRHP point.
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: footprint-rooted main mass(es) and roof form from Section 7/photo.
2. Openings/features: doors, windows, porch/tower/dormers as documented.
3. Materials/refinement: foundation band, chimneys/crosses/trim.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: true gambrel profile, east balcony/ladder, runged ladders (see Judge reviews). Candidate = stage 5.

## Palette / heights

Green shingle walls (clapboard texture approx.), white trim, dark gambrel roof. Eave 5.3m, gambrel break 7.05m, ridge 8.1m.

## Gaps

- Merged 632m2 church/manse footprint (one-of-several); manse placed at north end, church/manse split and placement unverified, anchor unverified.
- East first-floor window positions displaced around the east addition; six-over-six sash character not expressed; shingle texture approximated.
- Unseen elevations inferred; heights from photo proportion (no Overture height).

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 021f2dc4-cd8c-4849-bda2-8242794bd063): massing 2.5 / openings 3.0 / features 2.5 / materials 3.5 / footprint 2.0, mean 2.70, HELD.

Stage 5 fix 2026-12-30 (fix agent 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5, did not judge): true gambrel roof profile built (steep lower slopes from eave 5.3 m at the long walls to break at 7.05 m, shallow upper slopes to ridge 8.1 m, gambrel-profile gable ends west/east) and exterior shed-slope skirts removed; east elevation completed (two first-floor + two upper windows around/above the east addition, balcony with railing at the north upper window, runged fire ladder); west fire ladders rebuilt as open runged ladders below the upper windows with birdhouse between their tops; south facade corrected to two double-hung + two smaller fixed sash plus south shed-roofed addition at the east corner with flush door/fixed sash; ventilation noses added N/S/W. Manse share of merged 632.5 m2 church/manse outline: manse modelled at the north end of the outline at the NRHP point, remainder presumed church/other, split unverified, anchor unverified.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 4.0/3.0/3.5/3.5/2.0), footprintProblem `one-of-several`.
