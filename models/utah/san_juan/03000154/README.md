---
nrhp_ref: 786540
name: Jones, Frederick Issac and Mary M., House
state: utah
county: san_juan
city: Monticello
address: 117 E 200 S
gers_id: f88d4080-4b48-45e3-976d-813e38a969b2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.34068871666666
lat: 37.8700607
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000154
anchor:
  lon: -109.34068871666666
  lat: 37.8700607
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a25b5430cf555bc09a92510a5fef4240b4812a24cf555bc0c6f594415aef4240df967e78cc555bc067ed5b525aef424097d01385cc555bc04b4bf61961ef4240de6234e1cd555bc04b4bf61961ef4240f6a402ddcd555bc06a0eb5125fef4240a25b5430cf555bc09a92510a5fef4240
  bbox:
  - -109.3407708
  - 37.8699419
  - -109.3406049
  - 37.8701508
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000154 — Jones, Frederick Issac and Mary M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Jones House c.1896, 117 E 200 S Monticello: 1.5-story adobe-brick cross-wing house, sandstone foundation, cross-gabled asphalt-shingle roof, south facade wrap porch to east with chamfered posts/brackets and porch-roof landing, central door flanked by windows, two gabled dormers + central dormer door above, 4/4 arched-top double-hung windows, corbelled brick chimney, rear ell with semi-octagonal bay; bishop's storehouse behind not modelled (Section 7; Photos pp.1-4 viewed).

## Match decision

Top f88d4080 score 34.0, 6.0 m, 281 m2, margin 8.8 over fa835704 (134 m2 east); trace likely merges house+porch/ell (and possibly storehouse edge), identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-109.34068871666666, 37.8700607), never the NRHP
point [-109.34055058599995, 37.86995022100007]. Footprint 281.3 m2, dist 6.0 m,
score 34.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.6 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

subdivided merged trace to house+porch/ell mass centred in footprint; south wrap porch to east restored with porch-roof landing railing, central door flanked by arched 4/4 windows, two dormers + central dormer door, rear ell with semi-octagonal bay, adobe stucco walls. Footprint/GERS/anchor unchanged; rematch still owed.

## Judge reviews

# Judge — 03000154 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2.5/3/3/2 = 2.70
Verdict: HELD
footprintProblem: merged

Largest discrepancy: 281 m2 trace stretches the 1.5-story cross-wing house (porch/ell, possibly storehouse edge merged); wrap-porch landing/balcony and arched 4/4 bay rhythm are weak/sparse.

Fix instructions: Rematch/subdivide trace to house+porch only, restore south wrap porch with landing railing, central door flanked by windows, two dormers + dormer door, semi-octagonal rear bay.

## Re-judge (stage 5)

Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 281 m2 merged trace (house+porch/ell, possibly storehouse edge) still unproven/subdivided only in model; identity of trace extent not proven by cache.
footprintProblem: merged
Regression check: Wrap porch, dormers and arched windows regular; no floating features; roof not flat (cross-gable correct); dormer/porch silhouette reads, minor window bowtie render artifacts.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Stage-5 porch landing, dormers, rear semi-octagonal bay and adobe stucco substantially match photo/Section 7, but merged footprint keeps it HELD.
