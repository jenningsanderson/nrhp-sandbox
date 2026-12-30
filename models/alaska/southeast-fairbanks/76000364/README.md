---
nrhp_ref: '76000364'
name: Rika's Landing Roadhouse
state: alaska
county: Southeast Fairbanks
city: Big Delta
address: Mile 252, Richardson Hwy.
gers_id: 730a01e2-0320-4b63-bcdf-e397a3207ec5
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -145.84093062857144
lat: 64.15518664285715
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000364
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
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
  lon: -145.84093062857144
  lat: 64.15518664285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000002d98f8a3e83a62c01a4e999bef09504094f2ff4fea3a62c0de324c12f0095040a235502aeb3a62c02d1e83baed095040d09a1f7fe93a62c033993b44ed095040a7913b11e93a62c0b6a2cd71ee0950406635b808e73a62c0b6ea84e1ed0950409c4b169ce63a62c0e5f5bb0bef0950402d98f8a3e83a62c01a4e999bef095040
  bbox:
  - -145.84121704101562
  - 64.15510559082031
  - -145.84063720703125
  - 64.15528106689453
publishable: false
---

# 76000364 - Rika's Landing Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "built in a massive single detached \"L\" shape, measuring 40 feet on the front by 75 feet deep"; "walls were of horizontal log construction... two stories and an attic in height"
- "front entrance was a centre located door on the gable facade, on the heel of the \"L\""
- "two roof sections were a medium gable of approximately 48 degree pitch. Midway on the outer surface of each of the main roof sections was a medium gable" (attic dormitory light)
- "no centrally constructed chimney"; stove-pipe apertures in walls
- Photo p.1 (from west): two-story log wall, steep dark roof, gabled dormer, white-trimmed square windows both floors

## Match decision

Candidate 730a01e2 named 'Rika's Landing Roadhouse' in Overture/OSM, 19.8 m from NRHP point, score 45.2, accepted. L-shaped 279.1 m2 footprint (27.7 x 19.3 m) is larger than the documented 40 x 75 ft L, so footprintProblem=too-big; model follows the footprint L at reduced wing depths. Same GERS appears inside Big Delta Historic District polygon (district entry unmatched, not duplicated).

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

Horizontal log walls (brown), dark shingle/metal steep gables, white window trim. Eave 6.0 m, ridge 10.2 m (~48 deg pitch).

## Gaps

- Footprint larger than documented plan; wing depths fitted to footprint, not 40x75 ft.
- Cross-gable dormers modelled as dormers on outer roof slopes; exact bay rhythm inferred.
- Stage 5: Documented-size L now sits inside the oversize polygon; exact siting within the polygon remains approximate.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 2.5 / openings 2.5 / features 3 / materials 3.5 / footprint 2.5, mean 2.80, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `too-big`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): wings shrunk to the documented 40x75 ft L (overall 22.8x12.2 m; main wing 8.0x12.2 m, second wing 14.8x7.0 m) inside the 27.7x19.3 m polygon instead of inflated to it, 48-degree gable ridges kept (10.2/9.9 m); centre heel door placed on the main gable facade; flat windows densified at uniform size on all six main wall surfaces, two floors; window glass darkened (accent was white, so openings read blank) with white trim retained; cross-gable dormers re-seated midway on the outer slopes; footprintProblem stays `too-big`. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.0), footprintProblem `too-big`.
