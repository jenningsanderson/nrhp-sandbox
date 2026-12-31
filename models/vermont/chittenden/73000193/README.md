---
nrhp_ref: '73000193'
name: Grassemount
state: vermont
county: Chittenden
city: Burlington
address: 411 Main St.
gers_id: adc57e37-fb63-4700-a81d-a07728bbf9e3
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: pink-painted
  brick, low hip roof with balustrade rail, Doric portico, louvered shutters and rear service wing differentiated.
  Remaining: oblong central cupola absent vs photos, Ionic pilasters faint, windows giant X shapes, reassigned
  named footprint with wing merged. No regression.'
lon: -73.20302679666666
lat: 44.475661116666664
eave_height_m: 7.4
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000193.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000193.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000193
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: pink-painted
    brick, low hip roof with balustrade rail, Doric portico, louvered shutters and rear service wing differentiated.
    Remaining: oblong central cupola absent vs photos, Ionic pilasters faint, windows giant X shapes,
    reassigned named footprint with wing merged. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: reassigned named 'Grasse Mount' 101m from offset point; top candidate 396 Main rejected;
  service wing merged
sculpt: sculpt.py
anchor:
  lon: -73.20302679666666
  lat: 44.475661116666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f00000048533d99ff4c52c09c4eb2d5e53c46408fd1f01c004d52c073cf04d4e53c464053156415004d52c0c2c073efe13c46401e8cd827004d52c02d019deee13c4640f40c2b26004d52c022b53f06e13c46404d69fd2d014d52c03af70d02e13c4640e1b20a9b014d52c081053065e03c4640b8335d99014d52c05872158bdf3c464065abcb29014d52c04c82dceade3c46400c4ff921004d52c0a08037eede3c4640e2cf4b20004d52c06bb52c04de3c4640e967452ffe4c52c0a671b90bde3c4640e967452ffe4c52c017e5e324de3c464096f6bcd1fd4c52c0aca4ba25de3c4640543541d4fd4c52c0a53d6f74df3c4640675eb301fd4c52c0f93bca77df3c464085bc7905fd4c52c07b14ae47e13c46406d663e31fc4c52c0ce12094be13c46402ca5c233fc4c52c0aa6400a8e23c4640612e4e21fc4c52c0aa6400a8e23c4640eacc3d24fc4c52c0502d6c17e43c4640916dcfe2fb4c52c0e5ec4218e43c4640854ce8e4fb4c52c0261e5036e53c4640deab5626fc4c52c0fc9ea234e53c4640674a4629fc4c52c03122f6aee63c46408a4b9f67fd4c52c0b4a4eda9e63c46401f0b7668fd4c52c048eefa16e73c4640a2b8e34dfe4c52c06030c912e73c46400df90c4dfe4c52c060a692a6e63c4640a7727f9aff4c52c04e69b3a0e63c464048533d99ff4c52c09c4eb2d5e53c4640
  bbox:
  - -73.203223
  - 44.4755254
  - -73.2028739
  - 44.4758023
publishable: false
---

# 73000193 — Grassemount

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Grassemount, 2-story brick painted pink, white trim, 52x44ft main block, low hip roof balustrade, oblong cupola center, 5-bay north front, Ionic pilasters, Doric portico + side porches, louvered shutters, 2-story brick rear service wing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen adc57e37 score 23.9, dist 101.3m, area 547m2, named 'Grasse Mount'; evidence ["name-sim 0.96 'Grasse Mount'"]. Rejected neighbours: 598b5193 (25, 15m), 34d1dbc4 (10, 30m). Anchor = footprint ring vertex-mean (-73.20302679666666, 44.475661116666664), never
the NRHP point ([-73.20306311499996, 44.476712949000046]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned named 'Grasse Mount' 101m from offset point; top candidate 396 Main rejected; service wing merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 69°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.8, 0.58, 0.52], roof [0.72, 0.72, 0.7];
   eave 7.4 m, roof ridge 9.8 m, overall 12.1 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.90/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2, footprint_fit 2).
Largest discrepancy: Reassigned named footprint with service wing merged into a 35x41m slab versus 52x44ft main block; low hip roof reads but oblong central cupola absent (tiny roof nubs), balustrade, Doric portico, Ionic pilasters and louvered shutters in photos absent, pink-painted brick renders beige with sparse white slits.

Stage-5 changes, addressing that discrepancy first: Merged slab subdivided into the documented 52x44 ft pink-brick main block and a differentiated 2-story rear service wing; oblong central cupola modelled glazed with hip cap; Doric portico and side porches rebuilt with stouter columns, entablature/pediment and rails; roof balustrade, Ionic pilasters and louvered-shutter panels flanking the 5-bay north front added; sash widened/regularised, pink-painted brick palette kept saturated, white slits replaced by dark shutter/glass accent.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: reassigned (see footprint problem); footprint problem: reassigned named 'Grasse Mount' 101m from offset point; top candidate 396 Main rejected; service wing merged.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 9bb1b8a6be78dff4e3a7fcf88650ab95) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
