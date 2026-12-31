---
nrhp_ref: '80000762'
name: Gilbert Elementary School
state: arizona
county: maricopa
city: Gilbert
address: Elliot and Gilbert Rds.
gers_id: 2739186a-dde2-4568-9561-69b29c02c0e5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.79021096
lat: 33.3493967
eave_height_m: 5.5
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000762.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000762.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000762
sculpt: sculpt.py
anchor:
  lon: -111.79021096
  lat: 33.3493967
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010600000002000000010300000001000000050000000ff2d5e99bf25bc0e04be141b3ac4040f8af07ee9bf25bc04074f7efb0ac4040d01154e897f25bc04c7ed5dbb0ac4040e85322e497f25bc05796e82cb3ac40400ff2d5e99bf25bc0e04be141b3ac404001030000000100000015000000c265ba7c90f25bc0c23baf67beac404009f8dad891f25bc0a5f4f175beac4040213aa9d491f25bc07ae5d594bfac4040df5e888b92f25bc0b6a1629cbfac40404483b98292f25bc0678819d0c1ac404029fe94cf97f25bc0f06b2409c2ac40400cb7d7dd97f25bc0c23baf67beac4040defc2bd093f25bc08751103cbeac40405ba846f993f25bc0155fa39bb3ac4040003d68d196f25bc00350d6b9b3ac40408ff74fdc96f25bc0823573edb0ac4040d987abb992f25bc0b18bfdc0b0ac4040fcea60b392f25bc0c3c2a453b2ac404003c5d9be91f25bc0c9c79349b2ac4040e56613bb91f25bc0c2042450b3ac4040ecfb709090f25bc009cb8e43b3ac4040d4a2998290f25bc0614c9fc2b6ac4040b04280c28ff25bc0259012bbb6ac404045eb4db18ff25bc0ee98ba2bbbac4040b03fe48890f25bc053d4f434bbac4040c265ba7c90f25bc0c23baf67beac4040
  bbox:
  - -111.7905192
  - 33.3491441
  - -111.7900203
  - 33.3496715
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000762 — Gilbert Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: Mission Revival school, central block 121x61ft stuccoed ceramic block, wings via covered arcades (north 83x36ft, south 121x61ft), buttressed portico 5 arches + curvilinear parapet pierced by 3 arched openings with bell, sandy beige stucco, grouped windows with tile hoods, flat roof, viga ends at parapet. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `2739186a-dde2-4568-9561-69b29c02c0e5` v2, score 90.0, dist 0.0 m,
area 1577.3 m², sources OpenStreetMap, USGS Lidar. score90 point-in name Gilbert Historical Society Museum; MultiPolygon main ring used for anchor/outline, flagged.
Anchor = footprint ring vertex-mean (-111.79021096, 33.34939670), never the NRHP
point (-111.79016759799998, 33.349282093000056). Held/identity flags: MultiPolygon footprint; main ring anchor.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `stucco`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 5.5 m / total 7.2 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): wings enlarged toward documented size within footprint, open arcades, open buttressed 5-arch portico, pierced parapet with bell, pale flat roofs, invented chimneys removed. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 80000762 Gilbert Elementary School

Scores: 3.0/3.0/2.5/3.0/3.0 = 2.90
Verdict: HELD
Largest discrepancy: wings undersized with covered arcades missing, and portico has 3 arches not 5 with no pierced parapet/bell
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: central 121x61ft, north wing 83x36ft, south 121x61ft via covered arcades, buttressed 5-arch portico, curvilinear parapet pierced by 3 arches with bell, sandy stucco, tile hoods, flat roof, vigas. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: central block plus two short square wings; documented wing lengths/arcade links not achieved, plan reads as offset slabs.
- Openings: grouped panels and 3 portico arches; tile hoods absent, secondary elevations sparse.
- Features: viga ends on east only, parapet slab with single dark arch, bell/buttresses missing, 3 invented chimneys.
- Materials: sandy stucco correct, but flat roofs saturated terracotta instead of pale flat roof behind parapet.
- Footprint: MultiPolygon main ring only, capped 3; bbox not whole complex.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.0/3.0/3.0/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: wings/arcades read as disjoint blocks with gaps; 5-arch portico, pierced parapet and bell barely legible at model scale
footprintProblem: complex

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Wings enlarged toward documented dims, open arcades and buttressed 5-arch portico coded, pierced parapet/bell added, invented chimneys removed, roofs paler. Sandy stucco correct. Front/opposite renders still show separated masses, striped flat roofs and a tiny portico vs photo's curvilinear parapet centrepiece.

Regression/detail check: BBox grew within footprint as intended; no invented chimneys/complexity, but arcade openness is not visually convincing — improvement, not yet pass. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
