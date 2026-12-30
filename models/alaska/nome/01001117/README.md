---
nrhp_ref: '01001117'
name: Teller Mission Orphanage
state: alaska
county: Nome
city: Brevig Mission
address: Jct. of Shelman Creek Rd. and Mission St.
gers_id: ad4234df-8e2c-4ae0-9818-3ba9c8f1395e
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -166.48586998000002
lat: 65.33231363
eave_height_m: 3.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001117
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -166.48586998000002
  lat: 65.33231363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000092b7b7b68bcf64c0551a8c6c425550405d0652188acf64c0183b866c455550408f64a07c8bcf64c0539852f245555040fde0d7a38bcf64c089dcc2a94555504032f499fd8bcf64c0cacb50cb45555040cd14843c8ccf64c0fac5b6564555504026d016c68ccf64c0062cb98a455550402f3c8ace8dcf64c07e20d4a043555040d580f7448dcf64c072bad16c43555040f928c8748dcf64c09cc651144355504092b7b7b68bcf64c0551a8c6c42555040
  bbox:
  - -166.486083984375
  - 65.3321762084961
  - -166.48558044433594
  - 65.3323974609375
publishable: false
---

# 01001117 - Teller Mission Orphanage

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "wood frame two-story building is on a post and pad foundation. It was originally 28 feet by 30 feet. An addition... increased the length of the building to 54 feet. The second floor of the building is tucked beneath the gable roof"
- "Shed roof wall dormers are centrally placed on each of the east and west elevations... approximately one-third the length of the current building's side wall"
- "sided with both beveled and shiplap siding... corrugated metal roof... tongue and groove plank skirting"
- "south elevation is a gable end and was the main entry... enclosed arctic entrance about 10 x 10 feet" gabled, at its right side; west elevation first floor: double doors, picture windows, sash windows, arctic entry (all boarded)
- "north elevation... shed roof addition that extends almost across its length. This addition was for a generator"
- Photo p.1: weathered gable end, boarded windows, smaller gabled arctic entry attached right, peeling paint

## Match decision

Nearest candidate ad4234df, 10.0 m from NRHP point, 286.4 m2, score 30.0, accepted assumptively (<=25 m, flagged). Polygon (22.8 x 15.0 m) is roughly twice the documented 54 x 28 ft (16.5 x 8.5 m) orphanage and likely merges a neighbouring building (second similar polygon 23 m away), so footprintProblem=too-big; the documented building is modelled inside the polygon's main rectangle.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

Weathered grey-brown shiplap (paint failed), corrugated metal roof. Eave 3.4 m, ridge 7.4 m (second floor under roof); dormer walls to 5.6 m.

## Gaps

- Modelled at documented 54x28 ft inside oversize merged polygon; exact siting within polygon approximate.
- Boarded openings modelled as dark windows; picture-window rhythm from text.
- Stage 5: Siting within the merged polygon unverified; dormers now at documented one-third length.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 3.5 / openings 3 / features 3 / materials 3 / footprint 2.5, mean 3.00, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `too-big`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): shed wall dormers shortened from 10 m (60% of the side wall, clumsy in render) to the documented approximately one-third length (5.5 m, centred on each elevation) with three equal, evenly spaced sash per dormer; openings densified and regularized (paired gable windows both ends, uniform east first-floor rhythm, west double door + picture windows + uniform sash, generator-shed door/window); arctic entry set to documented 10x10 ft; which part of the merged polygon is the orphanage vs the neighbour remains unverified -- documented-size block kept in place, footprintProblem stays `too-big`. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
