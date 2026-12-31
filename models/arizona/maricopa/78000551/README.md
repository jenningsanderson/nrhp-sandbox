---
nrhp_ref: '78000551'
name: St. Mary's Church
state: arizona
county: maricopa
city: Phoenix
address: 231 N. 3rd St.
gers_id: 1628b5be-834e-4c64-b5de-3031556e1042
overture_version: 3
status: finished
held_reason: null
lon: -112.06940923
lat: 33.45073322
eave_height_m: 12
total_height_m: 24
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000551
sculpt: sculpt.py
anchor:
  lon: -112.06940923
  lat: 33.45073322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e00000056c8a6a66e045cc075af93fab2b9404056c8a6a66e045cc068fba1e3b4b94040f7915b936e045cc068fba1e3b4b94040f7915b936e045cc0d8c4b8d1b6b94040f7915b936e045cc089bfdcddb9b940405fbd40ff73045cc01e7fb3deb9b940405fbd40ff73045cc001c864ccb8b94040f437fcc973045cc001c864ccb8b94040e81615cc73045cc043d7cfacb6b94040bf9767ca73045cc044aff5fbb4b94040b9da2f4473045cc044aff5fbb4b940405abbed4273045cc07495eeaeb3b940405abbed4273045cc093f650ecb2b94040136b4ce372045cc0dabcbbdfb2b940406669a7e672045cc0ac58fca6b0b940407eab75e272045cc0fab9fce2adb94040480be1e272045cc0f6c07dd3aab9404066248cb072045cc0f6c07dd3aab94040b4098be571045cc08b8054d4aab94040b4098be571045cc05581ff52abb94040f6b6990a71045cc05581ff52abb940409139e00470045cc0ea40d653abb940409139e00470045cc020402bd5aab940409d2f51186f045cc049bfd8d6aab94040bb5f05f86e045cc020402bd5aab9404086bf70f86e045cc016c1ff56b2b9404086bf70f86e045cc051d9b0a6b2b94040275b13c16e045cc051d9b0a6b2b94040275b13c16e045cc075af93fab2b9404056c8a6a66e045cc075af93fab2b94040
  bbox:
  - -112.0695799
  - 33.4505257
  - -112.069249
  - 33.4509848
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000551 — St. Mary's Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: Mission Revival/Romanesque cruciform church, raised basement, symmetrical two-tower facade, square towers 3 stories + octagonal 4th with domes/lanterns, louvered 3rd openings, hooded rose window, curvilinear parapet, round openings, raised porch double stair, cream stucco over brick, red-tile cross-gable roof, domed skylights over crossing/apse. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `1628b5be-834e-4c64-b5de-3031556e1042` v3, score 40.8, dist 14.1 m,
area 1263.6 m², sources OpenStreetMap, Microsoft ML Buildings. score40.8 dist14.1 name Saint Mary's Basilica margin23.6; friary candidate rejected (separate building).
Anchor = footprint ring vertex-mean (-112.06940923, 33.45073322), never the NRHP
point (-112.06910986599996, 33.45073371600006). Held/identity flags: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `stucco`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 12 m / total 24 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 78000551 St. Mary's Church

Scores: 4.0/3.5/3.5/4.0/4.0 = 3.80
Verdict: PASS
Largest discrepancy: curvilinear facade parapet missing and tower domes rendered as cones, with cross-gable roof shards
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: cruciform Mission Revival/Romanesque, two square towers + octagonal upper stages/domes/lanterns, rose and round windows, raised porch, cream stucco, red-tile cross-gable, crossing/apse domes. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: nave/transept/apse and twin towers read strongly front and opposite; crossing drum present.
- Openings: rose disc, tower round/arch openings and tall nave arches regular; louvered tower openings become dark glass panels.
- Features: crosses, porch columns/slabs and lanterns present; curvilinear parapet/hooded rose simplified, domes conical not domed.
- Materials: cream stucco TEXTURE + red-tile roof correct palette.
- Footprint: named match, friary correctly rejected; bbox in footprint.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.
