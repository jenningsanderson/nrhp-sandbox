---
nrhp_ref: 100009283
name: Natural Bridges National Monument Visitor Center
state: utah
county: san_juan
city: Natural Bridges NM
address: Natural Bridges Entrance Rd. / UT 275
gers_id: 1fff4629-5863-45a0-b753-3bfc300315ae
overture_version: 2
status: finished
held_reason: null
lon: -109.97710997777777
lat: 37.609352027777774
eave_height_m: 4.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009283
anchor:
  lon: -109.97710997777777
  lat: 37.609352027777774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000003cdfaa468a7e5bc00ba249bd02ce4240f4e4f5bb8b7e5bc03583537a01ce42409bcd3eea8a7e5bc024dc1ac7fecd424042823d818b7e5bc0a2cfec5ffecd42404e30f7248b7e5bc02510655efdcd42403031f1a28a7e5bc08ad5d5d3fdcd4240ad52d55f8a7e5bc037f11f1cfdcd42407ee8ddb3897e5bc09cb69091fdcd4240964451fb887e5bc049d2dad9fccd4240329985d1877e5bc08bdb0d47fccd4240cdedb9a7867e5bc0671998cbfccd4240b6c590f7857e5bc0e3d81fcdfdcd4240bc9c6dc9857e5bc03c044477ffcd4240df72501d867e5bc077ba980b01ce4240204839f3867e5bc0f379200d02ce4240ccb96f10887e5bc0e198654f02ce424007b87b14897e5bc0e7e50bb501ce4240372273c0897e5bc0e2ccafe600ce42403cdfaa468a7e5bc00ba249bd02ce4240
  bbox:
  - -109.9772787
  - 37.6092614
  - -109.9769157
  - 37.6094586
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009283 — Natural Bridges National Monument Visitor Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Natural Bridges Visitor Center (1966-68, Mission 66 NPS Modern, Cecil Doty/Cannon & Mullen): lofty 1-story steel-frame pavilion, oval ellipse plan, half-high stack-bond CMU walls, metal-framed glass entrance ensemble SW, floor-to-ceiling windows north, 12-section center-peak low-pitched roof buttressed by freestanding CMU piers at 4 of 6 perimeter positions, VISITOR CENTER lettering (not modelled). NPS Text/Photos PDFs not digitized (placeholder files in cache-ut7); description from Utah SHPO nomination form via history.utah.gov (see README).

## Match decision

Point-in-footprint named candidate 1fff4629 score 130, name-sim 1.00, 479 m2; margin decisive. Anchor verified.
Anchor = footprint ring vertex-mean (-109.97710997777777, 37.609352027777774), never the NRHP
point [-109.97704399999998, 37.60935600000005]. Footprint 479.1 m2, dist 0.0 m,
score 130.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Natural Bridges National Monument Visitor Center'.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.2 m, total 5.8 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. NPS PDFs not digitized; substitute evidence: Utah SHPO nomination form, http://history.utah.gov/wp-content/uploads/2022/06/PRES-UT_San-Juan-County_NABR-Visitor-Center_form-compressed-compressed.pdf and https://history.utah.gov/repository-item/natural-bridges-visitor-center-natural-bridges-national-monument-san-juan-county/ . No Mapillary used.

## Judge reviews

# Judge — 100009283 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/3.5/3.5/3/5 = 3.80
Verdict: PASS
footprintProblem: none

Largest discrepancy: SW glass entrance ensemble and 12-section roof articulation are simplified; CMU stack-bond texture absent (stucco).

Fix instructions: Strengthen SW metal/glass entrance, floor-to-ceiling north glazing, CMU piers at 4 of 6 positions and stack-bond CMU texture; keep oval footprint/centre-peak roof.
