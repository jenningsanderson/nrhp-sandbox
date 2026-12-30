---
nrhp_ref: '80004582'
name: Nativity of Our Lord Chapel
state: alaska
county: Kodiak Island
city: Ouzinkie
address: In Ouzinkie
gers_id: c80356fa-27a6-4f1e-aa1a-9b97433dac8c
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -152.500131825
lat: 57.9231482
eave_height_m: 3.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004582
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -152.500131825
  lat: 57.9231482
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000071a13c3d001063c01a5245f12af64c408e55ef15021063c04ac274102af64c40973ac8eb011063c0620a7b7f28f64c4095d6df12001063c0329a4b6029f64c4071a13c3d001063c01a5245f12af64c40
  bbox:
  - -152.50025939941406
  - 57.92310333251953
  - -152.49998474121094
  - 57.923187255859375
publishable: false
---

# 80004582 - Nativity of Our Lord Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "traditional three-building segments; in this case, the main building surmounted by a large fully realized octagonal oriel, an extended altar section, and an entry vestibule"
- "In its 1939-1940 (and present) configuration, the church's three segments have lengths which are, respectively, from west to east, 10'4\", 33'6\", and 11'7\"; and, widths, respectively, of 11'3\", 18', and 13'4\""
- "cupola and bell tower were moved down to the front gate... to form the present entrance gateway" (not modelled)
- Photo p.1: white siding with dark corner trim, steep dark gable roofs, octagonal oriel with onion dome and cross over nave, separate gate bell tower left

## Match decision

Candidate c80356fa named 'Nativity of Our Lord Church', 11.0 m from NRHP point, score 50.3, accepted. Its 13.7 x 5.4 m rectangle is shorter than the documented three segments totalling 55'5" (16.9 m), so footprintProblem=too-small; segment proportions are scaled to the footprint. The relocated cupola/bell-tower gateway at the front gate (Photo p.1) is outside the footprint and not modelled.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

White siding, dark trim, dark shingle roofs, dark onion dome. Nave eave 3.6 m, ridge 6.4 m, oriel/dome top 8.8 m + cross.

## Gaps

- Segments scaled to too-small footprint; gate bell tower excluded.
- Window rhythm from photo only (side elevation partly obscured).
- Stage 5: Documented-length model overhangs the too-small footprint at both ends; entrance gateway omitted (separate structure).

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 4 / openings 3 / features 3.5 / materials 3.5 / footprint 2.5, mean 3.30, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `too-small`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): stretched to the documented segment lengths and widths (10'4"/33'6"/11'7" long, 11'3"/18'/13'4" wide; total 16.9 m vs the 13.7 m footprint, ends overhanging deliberately, footprintProblem stays `too-small`); nave windows increased to four regular bays per side on the lengthened nave, vestibule side windows and oriel arched lights added, foundation skirts extended to all three segments; relocated cupola/bell-tower entrance gateway remains unmodelled as a separate structure outside the footprint (explicitly noted). Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 4.0/3.5/3.0/3.5/2.5), footprintProblem `too-small`.
