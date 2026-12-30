---
nrhp_ref: '80004563'
name: Point Barrow Refuge Station
state: alaska
county: North Slope
city: Barrow
address: Browersville
gers_id: 30f2d4f7-2f42-4dd3-94a8-37c73eff73a5
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -156.773196975
lat: 71.29842991666668
eave_height_m: 3.1
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004563
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: 45fb3430-e3c4-4825-ac34-1f7614c354f3
  judge_agent: 021f2dc4-cd8c-4849-bda2-8242794bd063
  fix_agent: 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5
  rejudge_agent: 9133ed03-198e-4b91-81ac-8cbac86b4768
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.773196975
  lat: 71.29842991666668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ae0a79a9bd9863c02e98535d1bd35140acb65153c19863c04cb7369e19d35140e8024d3ac09863c04770c8ab18d351401eeb98a9bf9863c0f3cd91f018d35140393effe2be9863c08ec3054518d351405d2e8782be9863c088ec287318d35140cb20883dbe9863c0776a2e3718d351409ac5d512bc9863c06486d73f19d35140e71a6668bc9863c08e61a98919d351409436b0b0bb9863c00536e7e019d35140bd0ee6c0bc9863c0cfc0c8cb1ad35140051a6ceabc9863c0a52a12b81ad35140ae0a79a9bd9863c02e98535d1bd35140
  bbox:
  - -156.7736053466797
  - 71.29834747314453
  - -156.77288818359375
  - 71.29854583740234
publishable: false
---

# 80004563 - Point Barrow Refuge Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photo. No generic generator, no photo textures.
Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/4.0/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos 1-2 (1979) viewed; Section 7 read.)

- "rectangular structure, 30 x 48 feet... shed-roofed 20-ton coal bunker room attached at the east end of the SE wall"
- "one story height with loft... medium gable" roof later raised
- front door flanked by two windows; three windows at center of SE wall

## Match decision

reassigned by exact OSM name 'Point Barrow Refuge Station (Historical)', 161.8m from NRHP point (point rejected). Merged complex outline 284.8m2; main 30x48ft block + wing modelled inside.
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30; identity confident by name).

## Stages

1. Massing: footprint-rooted main mass(es) and roof form from Section 7/photo.
2. Openings/features: doors, windows, porch/tower/dormers as documented.
3. Materials/refinement: foundation band, chimneys/crosses/trim.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: forward extension + flat-roofed appendage (see Judge reviews). Candidate = stage 5.

## Palette / heights

White frame walls, dark gable roof, dark flat appendage roof. Eave 3.1m, ridge 5.7m.

## Gaps

- NRHP point 162m from named footprint - point rejected, name convergence used; merged one-of-several outline, placement/orientation of complex within outline unverified, anchor unverified.
- Appendage modelled ~5.4m square vs documented ~20ft (6.1m) square to stay near outline; unseen elevations inferred; heights from photo proportion.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 021f2dc4-cd8c-4849-bda2-8242794bd063): massing 3.0 / openings 3.5 / features 3.0 / materials 4.0 / footprint 2.5, mean 3.20, HELD.

Stage 5 fix 2026-12-30 (fix agent 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5, did not judge): extant complex modelled more completely inside the merged outline: 15' forward extension added at the front (same 30' width, continuous raised roof, recessed junction seam, front door/flanking windows/loft window/platform moved to the extension front) and the coal-bunker wing enlarged to a ~5.4 m square flat-roofed appendage on the SE wall (documented ~20' square; flat slab roof, two SE windows, east window, vent per 1979 photo 1), historic 30' x 48' block kept legible between them with its three regular SE windows and NW windows retained. Name-based identity kept; NRHP point 161.8 m away still rejected; placement within merged outline unverified, anchor unverified.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/4.0/2.5), footprintProblem `one-of-several`.
