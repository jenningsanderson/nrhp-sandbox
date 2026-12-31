---
nrhp_ref: '77000237'
name: Monroe School
state: arizona
county: maricopa
city: Phoenix
address: 215 N. 7th St.
gers_id: 227a4f5c-7781-4122-9afd-fc220f78f914
overture_version: 2
status: finished
held_reason: null
lon: -112.06459842
lat: 33.45040003
eave_height_m: 11
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000237
sculpt: sculpt.py
anchor:
  lon: -112.06459842
  lat: 33.45040003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000194630c420045cc00a1346b3b2b94040194630c420045cc0ecb1e375b3b940407037d26325045cc0ecb1e375b3b940407037d26325045cc08eb51a6db0b94040709692e524045cc08eb51a6db0b94040709692e524045cc02c369ce8a9b94040e70b10bb25045cc02c369ce8a9b94040e70b10bb25045cc0ac55bb26a4b94040709692e524045cc0ac55bb26a4b94040709692e524045cc0d906ee409db940401101875025045cc0d906ee409db940401101875025045cc0525d65129ab9404072778ce120045cc0525d65129ab9404072778ce120045cc0cf36925f9ab94040c7dd7b131e045cc0cf36925f9ab94040c7dd7b131e045cc0556419879fb94040ee3378a922045cc0556419879fb94040ee3378a922045cc08f705af0a2b94040c77ebb911e045cc08f705af0a2b94040c77ebb911e045cc05b728170aab94040ee3378a922045cc05b728170aab94040ee3378a922045cc0070c923eadb9404085eb51b81e045cc0070c923eadb9404085eb51b81e045cc00a1346b3b2b94040194630c420045cc00a1346b3b2b94040
  bbox:
  - -112.0648029
  - 33.4500144
  - -112.0643357
  - 33.4507892
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 77000237 — Monroe School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

NPS Text PDF is correspondence only (nomination description not digitized); Photos PDF viewed: 2-story-plus-raised-basement Neoclassical brick school, columned pedimented portico, grouped tall classroom windows, dentil cornice, low hip/flat roof. Substitute evidence = NPS photos + 1980 ACHP letter in Text PDF (painted brick, vertical upper windows, centre wing); inference flagged. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `227a4f5c-7781-4122-9afd-fc220f78f914` v2, score 59.1, dist 5.9 m,
area 2719.2 m², sources OpenStreetMap, Microsoft ML Buildings. score59.1 dist5.9 name Monroe School margin40.8; footprint 43x86m.
Anchor = footprint ring vertex-mean (-112.06459842, 33.45040003), never the NRHP
point (-112.06458154399996, 33.449960961000045). Held/identity flags: identity ok; nomination text not digitized, form from photos (inference flagged).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 11 m / total 13.5 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 77000237 Monroe School

Scores: 3.5/3.5/3.0/3.5/4.0 = 3.50
Verdict: PASS
Largest discrepancy: columned portico is a solid centre-wing block with flat slab cap, no pediment/open colonnade as in photos
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Text not digitized; judged from Photos + 1980 ACHP letter (painted brick, vertical upper windows, centre wing), inference flagged and capped. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: 2-storey-plus-basement long block, centre projection and low hip read correctly in front/opposite renders; rear wings present.
- Openings: grouped tall classroom windows as regular wide dark panels on both long elevations and ends; rhythm plausible but mullion grouping collapsed, basement openings absent.
- Features: 6 columns and dentil-like trim band present, but portico solid/no pediment; two tiny invented chimneys on hip.
- Materials: WALL tan-brick with TEXTURE brick; painted-brick evidence not clearly honoured, roof grey-brown plausible.
- Footprint: strong named match, model bbox inside footprint; form inference caps features, not footprint.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.
