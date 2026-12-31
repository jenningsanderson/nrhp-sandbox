---
nrhp_ref: '100000515'
name: White, H.C., Company Mill Complex
state: vermont
county: Bennington
city: North Bennington
address: 940 Water St.
gers_id: 5f113eb1-2ae9-418c-82d4-e932f97d1ee4
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stringcourses, pilaster
  divisions and multi-row window banks were added, but at complex scale the four historic blocks still
  merge into long flat dark-roofed slabs. NR#1 shallow-gable novelty-siding factory, NR#3 brick office,
  NR#4 13x4 and NR#2 18x6 steel-window blocks are not individually readable, fenestration is tiny slits,
  and timber/brick/office material distinction is lost; sub-mass identity remains approximate in the merged
  footprint.
lon: -73.24618218387097
lat: 42.915692274193546
eave_height_m: 11.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000515.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000515.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000515
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stringcourses,
    pilaster divisions and multi-row window banks were added, but at complex scale the four historic blocks
    still merge into long flat dark-roofed slabs. NR#1 shallow-gable novelty-siding factory, NR#3 brick
    office, NR#4 13x4 and NR#2 18x6 steel-window blocks are not individually readable, fenestration is
    tiny slits, and timber/brick/office material distinction is lost; sub-mass identity remains approximate
    in the merged footprint.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
footprint_problem: merged complex footprint (11,952m2) includes infill/non-contributing warehouse; four
  historic blocks modelled within it, identity of sub-masses approximate
sculpt: sculpt.py
anchor:
  lon: -73.24618218387097
  lat: 42.915692274193546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000200000002b1f381db74f52c0e397b0ec3875454010525cfabc4f52c01fca0688387545406ef200bbbf4f52c0e41c2be741754540a4eeb902c04f52c014a1c7de417545407952cb7bc14f52c0d27def25437545400208c490c14f52c01205e918467545403e54bf77c04f52c077fea325457545407a861513c04f52c0e2804c2146754540cd9b7928c04f52c081107f034975454036fba82bc44f52c0fe3163c048754540cb44b698c44f52c0d910d20957754540930843d3c84f52c086b652be567545405ec76e55c84f52c0bfaa69cd4575454058c51b99c74f52c065a71fd4457545404d762277c74f52c04e6b894b44754540177a692fc74f52c017a53ad33a754540902c0549c44f52c029102cfd3a754540ddc94c0ec44f52c0457012393375454065d295bec64f52c03305210f3375454071804f62c64f52c0636cd73a277545402b22799dc34f52c075d7c864277545406699ea6ec34f52c0f5c8d57e217545406bee8dc6c64f52c042661d4421754540c4f473f9c54f52c08c74f5190675454099edafc3bd4f52c091312da006754540ece86e8dbe4f52c0b3d9475d21754540227832eebc4f52c0244d72762175454081c58613bd4f52c099e1f54f26754540cc5b1a64b74f52c08d333cac267545403dcf447db74f52c002fc091d2a754540cc75bfafb64f52c0a3f3d02d2a7545402b1f381db74f52c0e397b0ec38754540
  bbox:
  - -73.2466324
  - 42.9142487
  - -73.2455253
  - 42.9167187
publishable: false
---

# 100000515 — White, H.C., Company Mill Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 7f121f848615e4f4976edcb2bd338944), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Interconnected mill complex 1887-1919: NR#1 narrow 3-story timber factory, shallow gable, novelty siding, 17 bays; NR#3 2-story brick office c.1900 (Sec.7).
- NR#4 2-story 13x4-bay brick building 1907; NR#2 'North Building' flat-roofed 3-story 18x6-bay brick with large steel multi-pane windows; later infill and warehouse.

## Match decision

weak score 19.8 but polygon-overlap 0.66 and complex programme converge; assumptive complex match flagged. Footprint problem: merged complex footprint (11,952m2) includes infill/non-contributing warehouse; four historic blocks modelled within it, identity of sub-masses approximate.
Anchor = footprint ring vertex-mean (-73.24618218387097, 42.915692274193546), never the NRHP point.
Eave 11.0m, total 13.4m; Overture height 12.6.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5,
openings_bays 2.0, features 2.0, materials_color 2.5,
footprint_fit 2.5). Largest discrepancy: Four historic blocks merge into long flat slabs at complex scale: NR#1 17-bay shallow-gable novelty-siding factory, NR#3 brick office, NR#4 13x4-bay and NR#2 18x6-bay steel-window blocks are not individually readable, fenestration is a single slit row, and all-brick texture loses timber/office distinction; sub-mass identity approximate in merged footprint.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Sub-masses made individually readable: floor stringcourses and regular pilaster/bay divisions on all four blocks, large steel multi-pane window banks (wide, mullioned) in three regular rows on the NR#2/NR#4 long faces and the NR#1 factory face, parapet/cornice bands distinguishing the flat-roof blocks from the shallow-gable novelty-siding NR#1 (light trim material kept) and the hipped brick office (quoins, entrance surround, stone band). Fenestration is now regular banks, not a slit row; no mass enlarged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 7f121f848615e4f4976edcb2bd338944). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
