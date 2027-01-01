---
nrhp_ref: 95000424
name: National Park Service Housing, Old, Historic District
state: utah
county: garfield
city: Bryce Canyon
address: Bryce Canyon National Park
gers_id: 9438e25b-1e70-4c77-bb32-a041449be298
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.168932025
lat: 37.63042015
eave_height_m: 2.9
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000424
anchor:
  lon: -112.168932025
  lat: 37.63042015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000907a9972cf0a5cc0ec55bf2db3d04240dd9e7b6ad00a5cc027b627edb2d042402a25ba1dd00a5cc05ea74709b0d04240a8604326cf0a5cc02347df49b0d04240907a9972cf0a5cc0ec55bf2db3d04240
  bbox:
  - -112.1689707
  - 37.6303722
  - -112.1688934
  - 37.6304681
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000424 — National Park Service Housing, Old, Historic District

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Old NPS Housing Historic District, Bryce Canyon: nine buildings in loose cluster; modelled building is the cabin at the NRHP point, of HS-2 type: one-story rectangular, stone foundation, 8-inch rustic brown siding, side-gable wood-shingle roof, shingled gable ends, open entry porch with cross-gable roof, 4/2 windows, stone fireplace chimney (Section 7 HS-2 description; Photos pp.1-4 viewed, interiors). Other district buildings not modelled.

## Match decision

Top 9438e25b score 63, 7.0 m, 52 m2, polygon-overlap 1.00; district complex — single nearest cabin modelled, identity (which HS number) held, anchor unverified.
Anchor = footprint ring vertex-mean (-112.168932025, 37.63042015), never the NRHP
point [-112.16902055247486, 37.63049953261762]. Footprint 52.1 m2, dist 7.0 m,
score 63.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 2.9 m, total 4.7 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

regular uniform 4/2 window rhythm both long sides, stone foundation + wider stone fireplace chimney, shingled gable ends, open cross-gable entry porch on posts (rail removed), rustic brown siding kept. HS-number identity in district cluster still unconfirmed.

## Judge reviews

# Judge — 95000424 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: HS-2 cabin form/porch/chimney read, but which of nine district buildings this is is unproven and 4/2 window rhythm is sparse.

Fix instructions: Confirm HS number/identity in district cluster, regularise 4/2 windows, stone foundation/fireplace chimney, rustic brown siding and shingled gable ends.

## Re-judge (stage 5)

Re-judge scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity unproven: which HS number/building in nine-building Old NPS Housing district this cabin is is not proven by cache evidence.
footprintProblem: unsure-match
Regression check: 4/2 windows regular both sides; porch posts/chimney grounded; side-gable roof correct; cross-gable porch silhouette reads, no overlaps.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). HS-2 form, stone foundation/fireplace chimney, shingled gables and rustic brown siding are convincing as a type, but identity-unproven (HS number) stays HELD explicitly.
