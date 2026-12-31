---
nrhp_ref: '13001120'
name: Roberge--Desautels Apartment House
state: vermont
county: Chittenden
city: Burlington
address: 54 N. Champlain St.
gers_id: 32a2a6c3-ecf8-4d3f-8d7f-95f438054244
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: tall gable-topped front bay window, south bay windows, shed dormers and
  twin entries. Remaining: rear addition is a blank oversize wing, windows irregular X, scalloped slate
  bands absent, assumptive identity. No regression.'
lon: -73.21261246666667
lat: 44.486601175000004
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001120
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: tall gable-topped front bay window, south bay windows, shed dormers and
    twin entries. Remaining: rear addition is a blank oversize wing, windows irregular X, scalloped slate
    bands absent, assumptive identity. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2
footprint_problem: assumptive nearest 9m; rear addition merged in outline
sculpt: sculpt.py
anchor:
  lon: -73.21261246666667
  lat: 44.486601175000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e647b2fd9a4d52c0b44a9f0c443e4640e77bfc94994d52c0b8431e1c473e4640ed66463f9a4d52c02f7480bb473e46401d1c9194994d52c0bdfa1d2f493e46403aeae8b89a4d52c0dab16c414a3e46409363fc459a4d52c086f5903a4b3e464057ccadb59c4d52c0c19140834d3e4640a438471d9d4d52c0f10170a24c3e46405d610b8b9b4d52c0513ef3284b3e4640921271299d4d52c011ffb0a5473e4640aa6ee4709c4d52c04dd5e2f8463e464033ae13f29c4d52c0b3a08be1453e4640e647b2fd9a4d52c0b44a9f0c443e4640
  bbox:
  - -73.2127174
  - 44.4864517
  - -73.2124988
  - 44.4867405
publishable: false
---

# 13001120 — Roberge--Desautels Apartment House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- c.1900 Roberge-Desautels Apartment House, tall 2.5-story gable-front wood frame, clapboard, slate scalloped bands, tall 3-story front bay window gable-topped, south bay windows, twin entries, shed dormers. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 32a2a6c3 score 31.4, dist 8.6m, area 295m2; evidence ['dist 8.6m']. Rejected neighbours: 71a4cd17 (28, 12m), b1a7e92f (27, 13m). Anchor = footprint ring vertex-mean (-73.21261246666667, 44.486601175000004), never
the NRHP point ([-73.21281201799997, 44.48651654100007]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 9m; rear addition merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 147°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.3, 0.32, 0.36];
   eave 7.2 m, roof ridge 11.2 m, overall 11.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Photos not digitized, judged on Sec.7: assumptive nearest footprint with rear addition merged into a 33x32m mass; tall 3-story gable-topped front bay window, south bay windows and shed dormers absent, twin entries collapse to a green X door, clapboard renders beige with sparse windows.

Stage-5 changes, addressing that discrepancy first: Merged outline subdivided into the gable-front main block and a differentiated lower rear addition (no 33 m mass); tall 3-story gable-topped front bay window modelled with glazing at all three levels; south bay windows, shed dormers and twin front entries added; sash widened/regularised in even bays; white clapboard palette, green X door/windows replaced by dark glass. Assumptive identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: assumptive-nearest (weak score, flagged); footprint problem: assumptive nearest 9m; rear addition merged in outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 805309354971fe48e65d56bd75d0f989) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
