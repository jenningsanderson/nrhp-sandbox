---
nrhp_ref: 95000430
name: Administration Building, Old
state: utah
county: garfield
city: Bryce Canyon
address: Bryce Canyon National Park
gers_id: b0cce053-3718-4bcf-88b5-10997851353a
overture_version: 3
status: finished
held_reason: null
lon: -112.16509854166667
lat: 37.63152579166667
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000430.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000430.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000430
anchor:
  lon: -112.16509854166667
  lat: 37.63152579166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f62a8df3920a5cc0a48ae255d6d0424097af26aa920a5cc0cf296d16d4d042405622f543910a5cc00a70308ad4d042406848cb37910a5cc0c31f8f2ad4d0424075cb0ef18f0a5cc070ab6a93d4d04240995cd60e900a5cc010b79e7cd5d0424033c577bd8f0a5cc016ea9f96d5d042407bd0fde68f0a5cc0158843dbd6d0424051c47d3f900a5cc05116bebed6d042403fb5b05d900a5cc0af6076aad7d04240df4a1bb3910a5cc01b17693dd7d042409e7296a3910a5cc0a41419c2d6d04240f62a8df3920a5cc0a48ae255d6d04240
  bbox:
  - -112.1652192
  - 37.6314724
  - -112.1650232
  - 37.6315816
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000430 — Administration Building, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Old Administration Building (HS-31), Bryce Canyon: T-shaped log building on stone foundation, ventral saddle notches, chopper-cut staggered log ends, vertical-log gable infill, dark-brown stained logs, green window trim, cross-gable wood-shingle roofs doubled every fifth course, east central open porch with cross-gable roof on log columns and exposed king-post truss, eight-light casements flanking entry, picture windows north/west (Section 7; Photos pp.1-3 viewed).

## Match decision

Top named 'Old Administration Building' b0cce053 score 58.7, 2.6 m, 142 m2, name-sim 0.85. Anchor verified.
Anchor = footprint ring vertex-mean (-112.16509854166667, 37.63152579166667), never the NRHP
point [-112.16509312799997, 37.631454623000025]. Footprint 142.1 m2, dist 2.6 m,
score 58.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Old Administration Building'.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.2 m, total 5.6 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

dark log texture; east porch rebuilt with log columns + exposed king-post truss (tie beam/king post/struts, rail removed), eight-light casements flanking entry, north/west picture windows, vertical-log gable infill, regular south casements.

## Judge reviews

# Judge — 95000430 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/3.5/3/4.5 = 3.40
Verdict: HELD
footprintProblem: none

Largest discrepancy: T-plan cross-gables, log porch and green trim read, but eight-light casements/picture windows are sparse and king-post truss/vertical-log gable infill missing.

Fix instructions: Add east porch king-post truss on log columns, eight-light casements flanking entry, N/W picture windows, vertical-log gable infill, dark log texture (not stucco).

## Re-judge (stage 5)

Re-judge scores: 3.5/3/3.5/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: King-post truss/porch detail small and partly overlapped by cross-gable roof planes in render; green casements read as bowties.
footprintProblem: none
Regression check: Casements/picture windows regular; porch columns grounded; cross-gable roofs correct; vertical-log gable/porch silhouette reads, roof-plane overlaps noted.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Named verified footprint, T-plan log massing, dark log texture/green trim palette, porch truss and eight-light casements meet pass bar.
