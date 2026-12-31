---
nrhp_ref: '75000141'
name: South Hero Inn
state: vermont
county: Grand Isle
city: South Hero
address: South St. and U.S. 2
gers_id: ee9b3ece-4338-416b-a47e-1ac14219bd93
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; North portico pediment
  is a separate lower gable (7.15-9.35 m) in front of the main gable instead of the pedimented main-gable
  overhang with flush-board tympanum and central louvered fan, and east/north window-plus-shutter blocks
  merge into oversize dark rectangles; ell south addition/shed are boxy trim volumes.
footprintProblem: merged-complex
lon: -73.302934875
lat: 44.64556960833334
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000141
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; North portico
    pediment is a separate lower gable (7.15-9.35 m) in front of the main gable instead of the pedimented
    main-gable overhang with flush-board tympanum and central louvered fan, and east/north window-plus-shutter
    blocks merge into oversize dark rectangles; ell south addition/shed are boxy trim volumes.
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: d02e5bb5-10b5-4293-81a1-24e793446d77 (stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
sculpt: sculpt.py
anchor:
  lon: -73.302934875
  lat: 44.64556960833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000101c3cb8605352c0c44fd2b2a4524640df60b9ef625352c0e1687d80a4524640864666e4625352c0952d9276a3524640555dd1f7645352c07185c146a3524640a33f34f3645352c071fb8adaa2524640a20e8695655352c0fa8271cba25246407978cf81655352c0c5a3f908a152464098c86020635352c09048803fa1524640744ea214635352c06d8c4237a0524640b66ede93625352c0fb462a42a0524640ceb0ac8f625352c0b4f688e29f52464004b63984605352c043df8211a0524640101c3cb8605352c0c44fd2b2a4524640
  bbox:
  - -73.3030752
  - 44.6455043
  - -73.3027659
  - 44.6456512
publishable: false
---

# 75000141 — South Hero Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; independently judged HELD, mean 3.20/5,
see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4 geometry, judge gate). Stage-5 = candidate, verified
by no-argument `uv run python sculpt.py` exit 0 with candidate/stage-5 hash
match on 2026-12-30, rendered against the nomination photos, with a
regression/detail check against stage 3. **Stage-5 pending independent
re-judge; no self-score claimed.** footprintProblem: merged-complex

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- 1829 inn, main section 2.5 stories Federal/Greek Revival, rectangular central-hall plan, gable ends north/south, coursed hammered local stone blocks, standing-seam metal gable roof, stone interior chimney at each gable end.
- Five bays wide by three deep, evenly set 2/2 sash with louvered shutters, cut-stone sills/lintels, mutules/guttae at soffits/frieze.
- North (Route 2) portico most prominent: two tiers of four square timber columns, intermediate balcony, pedimented gable overhang infilled with flush boards, central louvered fan, plain railings/valances; oval 1829 datestone above door.
- East central entrance with fanlight/sidelights under gabled porch on six turned columns; south gable two half-round windows, no central-bay windows.
- Clapboarded 2.5-story gable ell west with slate roof, two brick stove chimneys, irregular fenestration, small south addition and shed; motel cabins/barn further west not in chosen footprint.

## Match decision

REASSIGNED to ee9b3ece name-sim 1.00 'South Hero Inn', 267m2 main+ell outline, 54.8m from NRHP point (point offset into village/district). Rejected nearer unnamed 04187ac2 (24.7m) and museum/fire-department named neighbours. footprintProblem merged-complex. Anchor = footprint ring vertex-mean (-73.302934875, 44.64556960833334),
never the NRHP point (-73.30323213799994, 44.645059772000025).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 7.4m/ridge 10.2m (2.5 stories, photos), ell eave 6.6m/ridge 8.8m; Overture height 9.1m between eave and ridge.
4. Judge gate (stage 3, HELD mean 3.20/5): largest discrepancy in `JUDGE.md`.
5. Fix round: North portico given its pedimented gable overhang with flush-board tympanum, central louvered half-fan, valances and square columns; east entrance porch rebuilt gabled on six turned columns with sidelights; louvered shutters on east/north windows; oval datestone over the north door; ell fenestration irregularised with the documented south addition and west-end shed. Bay count: the nomination says five bays wide by three deep with gable ends north/south, so the five-bay facade is the east long facade (modelled so, photo-confirmed) and the north portico front remains the three-bay gable end -- the judge's five-bay-north reading was not followed, for the re-judge to settle.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
