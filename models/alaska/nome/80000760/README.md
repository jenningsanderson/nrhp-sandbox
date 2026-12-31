---
nrhp_ref: '80000760'
name: Solomon Roadhouse
state: alaska
county: Nome
city: Solomon
address: Nome-Council Hwy.
gers_id: c7a83032-e849-4ed7-98ef-80ca5899a27a
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -164.442636325
lat: 64.55982235
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000760.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000760.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000760
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -164.442636325
  lat: 64.55982235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b47acc5278e64c0e063b0e2d4235040d968ef42298e64c004650921d623504054da87612c8e64c011058e5fd32350407c687ae42a8e64c0ee033521d22350401b47acc5278e64c0e063b0e2d4235040
  bbox:
  - -164.44293212890625
  - 64.55970001220703
  - -164.44235229492188
  - 64.55995178222656
publishable: false
---

# 80000760 - Solomon Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "rectangular, two-story wood frame building that measures approximately 20 by 35 feet. The exterior walls are covered with shiplap siding painted white. The medium gable roof is covered with tar-paper"
- "low shed-roof dormer with a window is set in the southwest corner of the roof"
- "front entrance is through a one-story enclosed porch that covers the southern two-thirds of the front of the structure. The door is centered in the front of the porch and flanked on either side by two sets of six-paned windows"
- "second story has three evenly spaced double sash windows on the long sides. In the front facade the second story has a double sash window on either side of a boarded doorway"
- Photos: distant view only (roadhouse at right center across pond); form from text

## Match decision

Explicit reassignment: nearest unnamed candidate (34.2 m, 130.9 m2) rejected; candidate c7a83032 named 'Solomon Roadhouse' at 121.8 m accepted on exact name convergence. Its 26.1 x 12.1 m / 317.7 m2 polygon is far larger than the documented 20 x 35 ft roadhouse, so footprintProblem=too-big (polygon likely includes later additions/site); the documented building is modelled centred in it, flagged for judge verification.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

White shiplap, dark tar-paper gable roof. Eave 5.6 m, ridge 8.2 m; porch 2.7 m.

## Gaps

- Identity/size conflict: named polygon 4x documented area; building centred in polygon, siting unverified.
- No close photo in nomination; openings from text only.
- Stage 5: Building centred in a polygon ~4x its documented area; exact siting unverified.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 4 / openings 3.5 / features 3.5 / materials 3.5 / footprint 2.5, mean 3.40, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `too-big`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): centred placement in the oversize polygon kept and footprintProblem stays `too-big` (siting unverified, no relocation invented); porch front corrected to the text -- door flanked on either side by two sets of six-paned windows; stage-3 gabled dormer replaced with the documented low shed-roof dormer in the southwest roof corner; east gable upper window, white corner boards and eave/foundation bands added. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
