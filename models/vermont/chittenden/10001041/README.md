---
nrhp_ref: '10001041'
name: Moran Municipal Generation Station
state: vermont
county: Chittenden
city: Burlington
address: 475 Lake St
gers_id: f8dc23a2-98d3-4f62-8d83-c374125b9f93
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: stepped red-brick units, steel-sash window banks, SW entrance pavilion and
  steel frame rail. Remaining: windows warped X shapes, soldier-course copings and chrome lettering band
  absent, conveyor frame only a rail, reassigned ''Moran Frame'' footprint. No regression.'
lon: -73.22413915555555
lat: 44.48214877777778
eave_height_m: 11.5
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001041
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: stepped red-brick units, steel-sash window banks, SW entrance pavilion
    and steel frame rail. Remaining: windows warped X shapes, soldier-course copings and chrome lettering
    band absent, conveyor frame only a rail, reassigned ''Moran Frame'' footprint. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2
footprint_problem: reassigned named 'Moran Frame' footprint; top candidate is O'Brien Water Treatment
  Facility rejected; frame/plant mass merged, sluiceways not modelled
sculpt: sculpt.py
anchor:
  lon: -73.22413915555555
  lat: 44.48214877777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000305e98f15b4e52c0a51fc319b23d4640b9b76cbe5b4e52c07c1c171fb03d4640769f88ea524e52c0693524eeb13d46409affa1aa534e52c0a77c6363b93d4640edcc4e50544e52c0d1cdfe40b93d4640933c32b1544e52c0ab2d2b03bd3d4640b9895a9a5b4e52c082e2c798bb3d4640e395da415b4e52c0a2d9d028b83d4640ad93e9865c4e52c01ffbb4e5b73d4640305e98f15b4e52c0a51fc319b23d4640
  bbox:
  - -73.2243974
  - 44.4819373
  - -73.2238108
  - 44.4823307
publishable: false
---

# 10001041 — Moran Municipal Generation Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1954 Moran Municipal Generating Station, stepped rectangular flat-roof red-brick industrial units rising S to N, common bond soldier-course copings, steel-sash window banks, SW entrance pavilion, chrome lettering (plain band), steel boiler/conveyor frame north. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen f8dc23a2 score 0.0, dist 0.0m, area 1550m2, named 'Moran Frame'; evidence ["reassigned named 'Moran Frame' footprint; top candidate is O'Brien Water Treatment Facility rejected; frame/plant mass merged, sluiceways not modelled"]. Rejected neighbours: 7956eb80 (26, 14m), 928a543a (9, 31m), bacb4024 (6, 34m). Anchor = footprint ring vertex-mean (-73.22413915555555, 44.48214877777778), never
the NRHP point ([-73.22333144999999, 44.48139234700005]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned named 'Moran Frame' footprint; top candidate is O'Brien Water Treatment Facility rejected; frame/plant mass merged, sluiceways not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 8°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.25, 0.25, 0.27];
   eave 11.5 m, roof ridge 12.6 m, overall 15.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.80/5** (massing_roof 1.5, openings_bays 2, features 1.5, materials_color 2, footprint_fit 2).
Largest discrepancy: Photos not digitized, judged on Sec.7: reassigned 'Moran Frame' footprint; stepped brick industrial units rising S to N become a single 48x44m flat slab, steel-sash window banks are tiny white slits clustered at corners, SW entrance pavilion, soldier-course copings, lettering band and steel boiler/conveyor frame absent, brick renders beige.

Stage-5 changes, addressing that discrepancy first: Single slab subdivided into three stepped brick units rising south to north with soldier-course coping bands at each roof edge; steel-sash window banks modelled as wide regular glazing on front, sides and step faces; SW entrance pavilion and plain lettering band added; steel boiler/conveyor frame modelled at the north end (posts and beams); saturated brick palette, tiny white slits replaced by dark glass. Reassigned identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: reassigned (see footprint problem); footprint problem: reassigned named 'Moran Frame' footprint; top candidate is O'Brien Water Treatment Facility rejected; frame/plant mass merged, sluiceways not modelled.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 ae1014f13fd1ddf86ac85dfbc6683956) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
