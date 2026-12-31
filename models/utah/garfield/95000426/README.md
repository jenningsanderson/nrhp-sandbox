---
nrhp_ref: 95000426
name: Utah Parks Company Service Station
state: utah
county: garfield
city: Bryce Canyon
address: Bryce Canyon National Park
gers_id: b60c90cf-0ba5-4adf-907f-980cecf69014
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.16703918666667
lat: 37.62934241999999
eave_height_m: 3.4
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000426
anchor:
  lon: -112.16703918666667
  lat: 37.62934241999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000000b7bdae1af0a5cc087dd770c8fd042406ac82e07b00a5cc06f675f7990d04240ff284586b00a5cc05006fd3b91d04240bdc3edd0b00a5cc06ef195e590d04240225b4c22b10a5cc0877b1b5190d04240f349dd84b10a5cc00413c9a18fd042401620c0d8b10a5cc004ff5bc98ed042400428fc08b20a5cc040a77bf88dd0424052387128b20a5cc09a9658198dd0424022b4d430b20a5cc01271cee38bd04240a5dd431db10a5cc0b30c71ac8bd0424005e67c0cb10a5cc082f865d58cd0424000ea61c3ae0a5cc07d27c1768bd04240e2186e65ae0a5cc0e8058eba8cd042400bc0f517b00a5cc05e786f568ed042400b7bdae1af0a5cc087dd770c8fd04240
  bbox:
  - -112.1671259
  - 37.6292561
  - -112.1668943
  - 37.6294322
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000426 — Utah Parks Company Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Utah Parks Company Service Station, Bryce Canyon: irregular one-story, concrete foundation, curved west wall of rough-cut regularly coursed local stone extending beyond other walls, small stone chimney, glass/wood-panel south/east/north elevations, picture windows with smaller upper windows, glass-light door, overhead sliding garage door to lift room, east canopy on steel posts over former pump island (Section 7; Photos pp.1-3 viewed).

## Match decision

Top named 'Historic Service Station' b60c90cf score 52, 4.4 m, 200 m2, name-sim 0.66, margin decisive. Anchor verified.
Anchor = footprint ring vertex-mean (-112.16703918666667, 37.62934241999999), never the NRHP
point [-112.16709820499995, 37.62922658400004]. Footprint 199.9 m2, dist 4.4 m,
score 52.0, sources ['OpenStreetMap'], name 'Historic Service Station'.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.4 m, total 3.9 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

curved stone west wall exposed beyond walls/roof, roof mass reduced to thin flat slab, picture + upper windows on glass elevations, glass-light door, overhead sliding garage door with panel rails, open east pump-island canopy on thin steel posts (deck/rail removed), small stone chimney, stone texture.

## Judge reviews

# Judge — 95000426 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2/3/2.5/4 = 2.90
Verdict: HELD
footprintProblem: none

Largest discrepancy: Curved stone west wall is buried behind an oversized roof; glass/wood-panel elevations, picture windows, sliding garage door and pump-island canopy are weak.

Fix instructions: Expose curved rough-cut stone wall beyond other walls, add picture+upper windows, glass-light door, overhead sliding door, east canopy on steel posts, small stone chimney; reduce roof mass.

## Re-judge (stage 5)

Re-judge scores: 2.5/2/2.5/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Oversized roof slab with central pale hole dominates; curved stone west wall only peeks behind roof and glass/picture-window elevations read blank.
footprintProblem: none
Regression check: Openings not regular/readable on visible elevations; canopy posts grounded but canopy token-sized; flat roof reads pyramidal/sloped, not flat; silhouette is roof slab.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Named verified footprint and stone texture, but massing/openings/features regressed/weak vs photos, so HELD.
