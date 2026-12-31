---
nrhp_ref: '82002080'
name: Central School
state: arizona
county: maricopa
city: Peoria
address: 10304 N. 83rd Ave.
gers_id: 26f40a83-c955-4638-9ddf-d5669e883449
overture_version: 2
status: finished
held_reason: null
lon: -112.237998
lat: 33.578685
eave_height_m: 4.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002080
sculpt: sculpt.py
anchor:
  lon: -112.237998
  lat: 33.578685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000068200193a0f5cc0cb2c42b115ca4040b1bfec9e3c0f5cc0cb2c42b115ca4040b1bfec9e3c0f5cc0c382fb010fca4040068200193a0f5cc0c382fb010fca4040068200193a0f5cc0cb2c42b115ca4040
  bbox:
  - -112.238075
  - 33.578583
  - -112.237921
  - 33.578787
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002080 — Central School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: one-story Mission Revival masonry 65x39ft, faces east, rough plaster, central entry pavilion flared base + curvilinear parapet, semicircular arch entry/transom, 5 bays, recessed casements upper wall, ornamental panels, stringcourse, basement square windows. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `26f40a83-c955-4638-9ddf-d5669e883449` v2, score 90.0, dist 0.0 m,
area 322.1 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in margin78.3; footprint 14.3x22.6m fits documented 11.9x19.8m + pavilion.
Anchor = footprint ring vertex-mean (-112.23799800, 33.57868500), never the NRHP
point (-112.23801967199995, 33.578591955000036). Held/identity flags: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `stucco`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 4.8 m / total 6.4 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): pitched roof behind parapet, flared pavilion base, stepped curvilinear pavilion parapet, ornamental panels, smaller casements, light doors. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002080 Central School

Scores: 3.0/3.0/3.0/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: flat slab roof and rectangular pavilion parapet replace pitched roof behind curvilinear flared entry pavilion in photo
footprintProblem: too-big

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey Mission Revival 65x39ft east-facing, rough plaster, central pavilion flared base/curvilinear parapet, semicircular arch, 5 bays, recessed upper casements, ornamental panels, basement windows. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: single block + entry projection, but roof flat in render vs pitched roof visible behind parapet in photo.
- Openings: 5-bay east rhythm with basement windows; windows too tall vs small upper casements, side/rear generic, front panels overlap/bowtie.
- Features: stringcourse bands and step; ornamental panels/flared base/curvilinear profile absent, door dark vs light doors in photo.
- Materials: rough plaster stucco palette correct; roof pale grey.
- Footprint: point-in match, model slightly larger than documented 11.9x19.8m + pavilion.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: footprint/model wider than documented 65x39ft; pavilion parapet stepped rather than truly curvilinear
footprintProblem: too-big

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Pitched roof now behind parapet, flared pavilion base, stepped curvilinear pavilion parapet, ornamental panels, smaller recessed casements and light doors — front reads as photo. Rough-plaster stucco palette correct; basement windows present.

Regression/detail check: No regression vs stage 3: same bbox, flat-slab defect cured, openings regular/attached; mild too-big footprint noted honestly. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
