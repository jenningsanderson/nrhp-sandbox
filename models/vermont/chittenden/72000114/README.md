---
nrhp_ref: '72000114'
name: U.S. Post Office and Customhouse
state: vermont
county: Chittenden
city: Burlington
address: SE corner of Main and Church Sts.
gers_id: 3cda94d9-f7e9-4e8f-b9ae-b903533236b7
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: U-plan
  upper floors, 2-story double-column portico, parapet balustrade ticks and pale marble palette vs photo.
  Remaining: portico shallow with thin columns, large windows are X slits, brick rear walls render as
  a cream annex, rustication/cornice detail absent. No regression.'
lon: -73.21197649999999
lat: 44.47556375
eave_height_m: 12.8
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000114
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: U-plan
    upper floors, 2-story double-column portico, parapet balustrade ticks and pale marble palette vs photo.
    Remaining: portico shallow with thin columns, large windows are X slits, brick rear walls render as
    a cream annex, rustication/cornice detail absent. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 3
footprint_problem: matched 1.9m but Overture name 'Chittenden County Courthouse' is wrong (courthouse
  demolished, separate ref); U-plan approximated as main mass
sculpt: sculpt.py
anchor:
  lon: -73.21197649999999
  lat: 44.47556375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008e72d5e18d4d52c0ba675da3e53c46401f0027ca944d52c01ae65f26e53c4640fb404d88944d52c0e8d610c1dd3c46407fc97cf6924d52c0ac4896dddd3c46402cb418e1924d52c0e9f6ed7fdb3c46403a88e7b68e4d52c03c516dcbdb3c46408d9d4bcc8e4d52c0f99d2633de3c46406ab3fb9f8d4d52c082531f48de3c46408e72d5e18d4d52c0ba675da3e53c4640
  bbox:
  - -73.2122064
  - 44.4754486
  - -73.2117691
  - 44.475758
publishable: false
---

# 72000114 — U.S. Post Office and Customhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- U.S. Post Office and Customhouse, 3-story marble/granite Beaux-Arts, U-plan upper floors, flat roof parapet balustrade, 2-story portico double columns Main St front, large windows, brick rear walls.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 3cda94d9 score 38.1, dist 1.9m, area 1005m2, named 'Chittenden County Courthouse'; evidence ['dist 1.9m']. Rejected neighbours: f6d1b8e6 (10, 30m), f74e1028 (4, 36m). Anchor = footprint ring vertex-mean (-73.21197649999999, 44.47556375), never
the NRHP point ([-73.21189336299994, 44.47577115100006]). Identity: confident.
Footprint problem: matched 1.9m but Overture name 'Chittenden County Courthouse' is wrong (courthouse demolished, separate ref); U-plan approximated as main mass.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: ashlar texture, wall [0.84, 0.84, 0.82], roof [0.25, 0.25, 0.27];
   eave 12.8 m, roof ridge 14.0 m, overall 15.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: U-plan Beaux-Arts block approximated as a solid 36x37m flat-roof mass; 2-story double-column Main St portico becomes thin stacked slabs on sticks, parapet balustrade absent, large windows are pale slits clustered at corners, marble/granite renders beige, brick rear walls not differentiated.

Stage-5 changes, addressing that discrepancy first: U-plan modelled with an open rear courtyard between upper side wings (no solid flat-roof mass) over a full ground floor, with the narrower rear stem differentiated; 2-story Main St portico rebuilt with double columns at both levels, entablature and balcony rail; parapet balustrade added around the front roof edge; large windows widened/regularised in even bays; marble/granite palette lightened, pale slits replaced by dark glass, rear stem in muted accent for the brick rear walls.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (matched 1.9m, U-plan approximated); footprint problem: matched 1.9m but Overture name 'Chittenden County Courthouse' is wrong (courthouse demolished, separate ref); U-plan approximated as main mass.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 ed48b796f6e1a4b2632a9676d7362a8a) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
