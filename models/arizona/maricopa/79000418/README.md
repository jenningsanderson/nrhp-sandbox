---
nrhp_ref: '79000418'
name: Adams School
state: arizona
county: maricopa
city: Phoenix
address: 800 W. Adams St
gers_id: d0e5b70a-823e-4dc9-9621-b10bac0dbba5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08368955
lat: 33.44962597
eave_height_m: 10
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000418
sculpt: sculpt.py
anchor:
  lon: -112.08368955
  lat: 33.44962597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000074e904d957055cc000aab8718bb94040f2834e6356055cc0e867ea758bb94040ce20996956055cc07ac7293a92b94040d9243fe257055cc026c9ce3692b94040cd0358e457055cc04923b08394b94040e7bc6b755e055cc0a82be97294b94040f3dd52735e055cc09109f83592b94040f9dc09f65f055cc0a94bc63192b940401c40bfef5f055cc0f471c8618bb94040297ee7725e055cc0dc2ffa658bb94040359fce705e055cc02516421889b94040d7e484645c055cc0a2934a1d89b940400c8519645c055cc0738577b988b9404085d8f4fb59055cc019822dc088b940404f3860fc59055cc007cf842689b94040800aecd657055cc0190c642c89b9404074e904d957055cc000aab8718bb94040
  bbox:
  - -112.083982
  - 33.449485
  - -112.0833977
  - 33.4498448
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000418 — Adams School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1911 two-story Neoclassical Revival main school (33,492sqft), Tucson buff pressed brick, portico 4 Tuscan columns up 8 steps, entablature with school name, denticulated cornice, tall rear chimney; complex has 2 further buildings not in matched footprint. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `d0e5b70a-823e-4dc9-9621-b10bac0dbba5` v1, score 90.0, dist 0.0 m,
area 1832.1 m², sources OpenStreetMap, USGS Lidar. score90 point-in-footprint margin77.5; footprint 54x40m = main building, complex partial flagged.
Anchor = footprint ring vertex-mean (-112.08368955, 33.44962597), never the NRHP
point (-112.08351219099995, 33.449526373000026). Held/identity flags: complex partial: main building only, 2 ancillary buildings unmodelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 10 m / total 12 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): portico opened as a 4-column colonnade with architrave/entablature, blank name panel, dentils and steps. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 79000418 Adams School

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: portico is a solid centre block behind 4 columns, not an open Tuscan colonnade; 2 ancillary complex buildings omitted
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 2-storey Neoclassical main school, buff pressed brick, 4-column portico/8 steps/entablature name, dentil cornice, tall rear chimney; complex has 2 further buildings. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: long flat-roofed main block correct; complex partial cap.
- Openings: regular tall classroom panels front/rear/ends, centre bay handled; grouping/mullions collapsed.
- Features: columns, steps, blank name slab and chimney present; entablature/dentils as trim slabs, portico solid.
- Materials: buff brick TEXTURE correct; flat roof mid-grey pale in render.
- Footprint: point-in main building, ancillary buildings outside matched footprint.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: portico is low/small against the 2-storey facade vs tall Tuscan portico in photo; 2 ancillary complex buildings omitted
footprintProblem: complex

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Solid centre block replaced by open 4-column colonnade with architrave/entablature, blank name panel, dentil band and steps. Buff brick palette and regular classroom bays correct; columns thin and portico roof sits well below eave, rear chimney not legible opposite.

Regression/detail check: No regression vs stage 3: bbox essentially unchanged, openings regular/attached, no invented complexity; complex-partial cap holds footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
