---
nrhp_ref: '82002086'
name: Titus, Frank, House
state: arizona
county: maricopa
city: Scottsdale
address: 1310 N. Hayden Rd.
gers_id: 99ea6c2b-07d4-412d-b0a6-72cc07b7f280
overture_version: 2
status: finished
held_reason: null
lon: -111.90949983
lat: 33.46240333
eave_height_m: 5
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002086
sculpt: sculpt.py
anchor:
  lon: -111.90949983
  lat: 33.46240333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000014984eeb36fa5bc04b8fa67a32bb40402bda1ce736fa5bc0a09971642fbb4040f037352b36fa5bc0f497cc672fbb4040c7b8872936fa5bc0063708292ebb4040bc19daa532fa5bc0543074362ebb4040ce56b9ab32fa5bc0ec866d8b32bb404014984eeb36fa5bc04b8fa67a32bb4040
  bbox:
  - -111.909602
  - 33.4623462
  - -111.9093413
  - 33.46248
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 82002086 — Titus, Frank, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1892 one-story Queen Anne/Anglo-Territorial brick, 3-bay facade central paired doors, paired 1/1 windows segmental brick caps, brick piers/architrave/cornice, full 7x2-bay flat veranda slender piers/balustrade/7 steps, shingled hip roof, canted hipped dormer, 2 brick chimneys N/S slopes, raised basement water table. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `99ea6c2b-07d4-412d-b0a6-72cc07b7f280` v2, score 38.7, dist 1.3 m,
area 334.4 m², sources OpenStreetMap, Microsoft ML Buildings. score38.7 dist1.3 margin16; footprint includes veranda.
Anchor = footprint ring vertex-mean (-111.90949983, 33.46240333), never the NRHP
point (-111.90945513899999, 33.46233493600005). Held/identity flags: identity ok; facade orientation east inferred from Hayden Rd frontage.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 5 m / total 8.6 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): chimneys seated into the hip roof, veranda opened with 7 piers and side rails, paired front windows, lighter brick. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002086 Titus, Frank, House

Scores: 3.5/3.0/2.5/3.0/4.0 = 3.20
Verdict: HELD
Largest discrepancy: one chimney floats detached above hip roof and full veranda is enclosed solid block
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey Queen Anne/Anglo-Territorial brick, 3-bay facade paired doors/windows segmental caps, full 7x2-bay flat veranda slender piers/balustrade/steps, shingled hip, canted dormer, 2 chimneys, raised basement. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: hip-roof house + veranda projection and dormer present; veranda solid, dormer boxy not canted/hipped.
- Openings: 3-bay front and regular side/rear panels; paired windows collapsed to single wide arches.
- Features: 7 veranda columns, balustrade/steps, water-table band; floating chimney in both renders is a detached-element defect.
- Materials: brick TEXTURE plausible but red-brown vs light facade in photo; shingle roof grey-brown.
- Footprint: footprint includes veranda, bbox in footprint, orientation inferred east.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: veranda balustrade/steps simplified; facade orientation east inferred from Hayden Rd frontage
footprintProblem: none

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Chimneys seated into hip roof (no floating chimney), veranda opened with 7 piers and side rails, paired front windows with segmental caps, canted dormer and lighter brick palette. 3-bay facade and shingled hip read as photo.

Regression/detail check: No regression vs stage 3: same bbox, detached element eliminated, openings regular/attached; silhouette details (dormer, chimneys) verified seated. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
