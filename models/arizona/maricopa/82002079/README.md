---
nrhp_ref: '82002079'
name: Scott, Robert, House
state: arizona
county: maricopa
city: Mesa
address: 2230 E. Grandview St.
gers_id: eadf61a4-3014-4765-96d8-57dcaf11391f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7818217
lat: 33.44028996
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002079
sculpt: sculpt.py
anchor:
  lon: -111.7818217
  lat: 33.44028996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000042716ce209f25bc0dd5f3dee5bb8404077c6ad380bf25bc04752770a5eb84040ee974f560cf25bc048ce78115cb84040ad3bcc4d0af25bc044a7e7dd58b84040c6f99b5008f25bc050dfd7ed58b84040b5d9fdcf06f25bc0d16f044e5bb84040449149a107f25bc0a1b71dbf5cb840401f2bf86d08f25bc0cb98277c5bb8404042716ce209f25bc0dd5f3dee5bb84040
  bbox:
  - -111.782003
  - 33.440212
  - -111.7816658
  - 33.4403699
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002079 — Scott, Robert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1909-10 California Craftsman, broad 1-story U plan around patio, facade south, 3 projecting gables, shingled roofs, pyramidal 2nd-story tower west, recessed 3x1-bay porch west, curved brackets, 12/1 windows, painted white c.1970 (original redwood clapboard). Moved 1972 to present site. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `eadf61a4-3014-4765-96d8-57dcaf11391f` v1, score 35.1, dist 4.9 m,
area 273.5 m², sources OpenStreetMap, USGS Lidar. score35.1 dist4.9 margin0.7 over 65.6m2 outbuilding - size convergence chooses 273.5m2 house, identity_held.
Anchor = footprint ring vertex-mean (-111.78182170, 33.44028996), never the NRHP
point (-111.78179450699997, 33.440341731000046). Held/identity flags: identity_held thin margin; size convergence flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `wood`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 4.2 m / total 7.6 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): U patio opened (porch deck/columns/roof only), roof-shard overhangs reduced, 12/1 mullion strips and brackets. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002079 Scott, Robert, House

Scores: 3.0/3.0/2.5/3.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: U-plan patio infilled by solid porch block and roof intersections shard/gap in opposite render
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey Craftsman U plan around patio, south facade, 3 projecting gables, shingle roofs, pyramidal west tower, recessed porch, brackets, 12/1 windows, painted white. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: main + two wings and west tower present, but porch/patio mass fills U and gable hierarchy muddled.
- Openings: sparse generic panels, 12/1 pattern absent; tower windows present.
- Features: porch columns/slab and chimney; curved brackets/eaves detail missing, roof shards at intersections.
- Materials: white wood TEXTURE matches painted-white evidence; shingle roof grey-brown.
- Footprint: thin margin 0.7 over outbuilding, size convergence defensible, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: roof intersections still shard/gap in opposite render; projecting gables and pyramidal tower weak
footprintProblem: none

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: U patio opened — porch deck/columns/roof only, visible front — with 12/1 mullion strips and brackets added, overhangs reduced. White painted palette and shingle roofs correct; opposite render still shows roof shard at rear gable and window panels irregular.

Regression/detail check: Improvement vs stage 3, bbox slightly smaller; patio complexity evidence-based. Roof-shard regression not fully cured, thin-margin identity caps footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
