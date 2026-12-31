---
nrhp_ref: 99000399
name: Owens Jr., William T. and Mary Isabell R., House
state: utah
county: garfield
city: Panguitch
address: 95 N 100 E
gers_id: 45852f33-3598-4329-99fc-c7d8df099062
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.43415062222223
lat: 37.824059438888895
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000399
anchor:
  lon: -112.43415062222223
  lat: 37.824059438888895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000005924dc1ac71b5cc0df9a85877ae94240ca80fd21c71b5cc085494cab7ce9424011fc146cc81b5cc08b4e3ba17ce942407c3c3e6bc81b5cc0026b30687ce9424070777bb5c81b5cc0d8eb82667ce942403ad7e6b5c81b5cc01f0e12a27ce942409fded627ca1b5cc091532a977ce942400a1f0027ca1b5cc0b471c45a7ce9424027a83c15cb1b5cc079b537537ce94240f70c970bcb1b5cc045381c4c79e942407a4a73d0ca1b5cc06fb7c94d79e94240b0ea07d0ca1b5cc0b64f221d79e94240b7515381c91b5cc0b04a332779e9424022927c80c91b5cc09eb12fd978e94240e1bc93aac81b5cc045aee5df78e94240767c6aabc81b5cc05747e92d79e942403b7e5ea7c71b5cc027c34c3679e94240233c90abc71b5cc0f7dc53837ae942405924dc1ac71b5cc0df9a85877ae94240
  bbox:
  - -112.4342702
  - 37.8240005
  - -112.4340274
  - 37.8241171
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000399 — Owens Jr., William T. and Mary Isabell R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Owens House (c.1916), 95 N 100 E Panguitch: 1.5-story red-brick Craftsman Bungalow, full basement, raised pink sandstone foundation, brick chimney, wide eaves, front porch with steps (west elevation photo), triple casements, sandstone basement windows (Section 7; Photos pp.1-2 viewed, south + west elevations).

## Match decision

Nearest 45852f33 232 m2 at 13.7 m (<=25 m convergence, assumptive; trace includes porch). Identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-112.43415062222223, 37.824059438888895), never the NRHP
point [-112.43421532999997, 37.823883624000075]. Footprint 232.4 m2, dist 13.7 m,
score 26.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.2 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

subdivided porch-inclusive trace to house mass with restored 1.5-story proportion and wide eaves; raised sandstone foundation with basement windows, open front porch with steps, triple casements front/back, brick chimney, wider dormers.

## Judge reviews

# Judge — 99000399 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2.5/2/2.5/3.5/2 = 2.50
Verdict: HELD
footprintProblem: too-big

Largest discrepancy: 232 m2 / 21 m trace stretches the 1.5-story Craftsman bungalow into a low slab; front porch, triple casements, raised sandstone foundation/basement windows weak.

Fix instructions: Subdivide porch-inclusive trace to house mass, restore 1.5-story proportion with wide eaves, front porch+steps, triple casements, pink sandstone foundation and basement windows, brick chimney.

## Re-judge (stage 5)

Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 232 m2 porch-inclusive trace at 13.7 m assumptive/oversize, subdivided in model; hip roof slab dominates 1.5-story bungalow and porch barely reads.
footprintProblem: too-big
Regression check: Triple casements regular where visible; chimney/dormer grounded; hip roof correct form but oversized; porch silhouette weak at edge.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Brick texture, raised sandstone foundation/basement windows, chimney and wide eaves improved, but footprint fit <3, so HELD.
