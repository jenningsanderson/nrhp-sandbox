---
nrhp_ref: '82002078'
name: San Marcos Hotel
state: arizona
county: maricopa
city: Chandler
address: 1 San Marcos Pl.
gers_id: c51314a3-86cb-4dd8-97a2-fc107bf80d61
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.84275908
lat: 33.30406153
eave_height_m: 8
total_height_m: 13
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002078
sculpt: sculpt.py
anchor:
  lon: -111.84275908
  lat: 33.30406153
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000021000000cea21c71edf55bc08ca77922e3a64040fe3dc27aedf55bc0eef5a402dda6404036c82423e7f55bc02a841fe6dca640403ccd1319e7f55bc009258227e3a64040dbfd8579eaf55bc0809d9b36e3a6404076c24b70eaf55bc018c04af4e8a640408e1ebfb7e9f55bc0c4c1eff0e8a640409423aeade9f55bc0d314014eefa640402f2af3a0eaf55bc0bbd23252efa64040e74c7f9beaf55bc0d797b6c9f2a640405eae8f98eaf55bc059428875f4a640408dcd339becf55bc0be7dc27ef4a640404b0cb89decf55bc0e9d495cff2a6404093e92ba3ecf55bc056c50a6defa640404546ac6aeef55bc026416e75efa64040d3e98a63eef55bc08f13cbd2f3a6404042902859f3f55bc0ad889ae8f3a640402a4e5a5df3f55bc0551bf741f1a6404094b65d0df5f55bc090d78349f1a6404011346612f5f55bc04b1d893ceea64040ff4f0f1bf6f55bc0c89a9141eea6404041118b18f6f55bc00828c3a7efa64040a5bc5642f7f55bc085a5cbacefa6404064fbda44f7f55bc09eedd11beea64040286ac427f8f55bc086ab0320eea64040e0a35934f8f55bc08ac91b60e6a64040781fecb9f1f55bc03198bf42e6a640408440d3b7f1f55bc0366964a1e7a64040ccd82b87f1f55bc0a1a98da0e7a64040c0b74489f1f55bc01984036be6a64040a2b83e07f1f55bc05a457f68e6a640401f36470cf1f55bc098df6932e3a64040cea21c71edf55bc08ca77922e3a64040
  bbox:
  - -111.8432742
  - 33.3036163
  - -111.8422301
  - 33.3043364
publishable: false
footprint_problem: merged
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002078 — San Marcos Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1912-13 two-story reinforced-concrete Mission Revival hotel, Z plan in 187x221ft rectangle, flat roofs parapet embattlements, segmental-arch arcades, towers red-tile roofs + curvilinear parapets, north wing 68x136ft, south 68x119ft, connecting 51x85ft slightly higher, faces east to plaza. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `c51314a3-86cb-4dd8-97a2-fc107bf80d61` v2, score 37.7, dist 64.6 m,
area 4269.7 m², sources OpenStreetMap, Microsoft ML Buildings. two same-name resort candidates tied 37.7; nearer/eastern c51314a3 (64.6m) chosen over western later resort mass (154m) by plaza frontage convergence, identity_held; merged-shrink documented Z within footprint.
Anchor = footprint ring vertex-mean (-111.84275908, 33.30406153), never the NRHP
point (-111.84155340099994, 33.30393676600005). Held/identity flags: identity_held reassignment + merged footprint; documented Z shrink flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `stucco`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 8 m / total 13 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): Z plan rescaled to documented wing/connector dims in the 187x221ft rectangle, open patio arcades, pale flat roofs with tile tower hips only, centre tower removed. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002078 San Marcos Hotel

Scores: 3.0/3.0/2.5/3.0/2.5 = 2.80
Verdict: HELD
Largest discrepancy: oversized Z plan in reassigned merged resort footprint, arcades as dark panels and flat roofs terracotta
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 2-storey Mission Revival Z plan in 187x221ft rectangle, flat parapet roofs, segmental arcades, tile-roof towers/curvilinear parapets, wings 68x136/68x119ft, connector 51x85ft. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: Z arrangement recognisable but wings/connector oversized vs documented dims, bbox 62x79m vs 57x67m rectangle.
- Openings: regular arch panels both floors; arcades not open, secondary elevations repetitive.
- Features: 3 hip-roof towers (centre extra), canopy columns; embattlements/curvilinear parapets missing.
- Materials: stucco correct, but all flat roofs terracotta instead of pale flat behind parapets; tile only on towers.
- Footprint: tied same-name candidates, eastern chosen 64.6m, merged shrink; identity_held below pass.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.0/3.0/3.0/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: reassigned merged resort footprint; open arcades still read as dark panels and Z wings remain oversized slabs
footprintProblem: merged

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Z plan rescaled to documented wing/connector dims in 187x221ft rectangle, centre tower removed, pale flat roofs with tile tower hips only, patio arcades coded open. Stucco palette correct, but renders show striped roofs, small tower caps and arcade openness not legible; curvilinear parapets weak.

Regression/detail check: BBox shrank vs stage 3 as intended, no invented complexity; identity/footprint cap 2.5 keeps it held. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
