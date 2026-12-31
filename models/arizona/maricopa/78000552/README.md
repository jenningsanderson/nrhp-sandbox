---
nrhp_ref: '78000552'
name: St. Mary's Church--Our Lady of Mount Carmel Catholic Church
state: arizona
county: maricopa
city: Tempe
address: College and University Ave.
gers_id: 94bdd091-230d-48e9-ace3-8e7cb034037c
overture_version: 1
status: finished
held_reason: null
lon: -111.93524735
lat: 33.42220377
eave_height_m: 6.5
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000552
sculpt: sculpt.py
anchor:
  lon: -111.93524735
  lat: 33.42220377
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003dfb80f6d9fb5bc0a435069d10b6404048139447dcfb5bc0ecfb709010b640409bfae538dcfb5bc037983c5409b6404054200e6ddbfb5bc01f566e5809b64040cb811e6adbfb5bc0cc8b5dec07b6404084d558c2dafb5bc0208ab8ef07b640404314ddc4dafb5bc031653b3a09b640405b423ee8d9fb5bc0aee2433f09b640403dfb80f6d9fb5bc0a435069d10b64040
  bbox:
  - -111.9353198
  - 33.4221168
  - -111.935175
  - 33.422382
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 78000552 — St. Mary's Church--Our Lady of Mount Carmel Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: one-story local brick church 77x40ft, steep gable roof, square tower with 8-sided steeple, 12 tall arched stained-glass windows (5/side, 2 front flanking double door), fanlight, stone foundation, faces south. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `94bdd091-230d-48e9-ace3-8e7cb034037c` v1, score 53.8, dist 1.2 m,
area 340.6 m², sources OpenStreetMap, USGS Lidar. score53.8 dist1.2 margin26.5; footprint 13.5x29.3m fits documented 12.2x23.5m + tower.
Anchor = footprint ring vertex-mean (-111.93524735, 33.42220377), never the NRHP
point (-111.93527988199997, 33.42214213900007). Held/identity flags: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 6.5 m / total 21.5 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): front flanking windows attached on the nave front wall beside the tower (no floating panels), invented north pair removed, fanlight added. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 78000552 St. Mary's Church--Our Lady of Mount Carmel

Scores: 4.0/2.5/3.5/3.5/4.0 = 3.50
Verdict: HELD
Largest discrepancy: two front flanking windows are detached floating panels in air beside the tower (bbox openings)
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 77x40ft brick church, steep gable, square tower/8-sided steeple, 12 tall arched stained-glass windows (5/side, 2 front flanking door), fanlight. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: nave gable + front tower/steeple silhouette correct in both renders.
- Openings: 5/side arched windows correct, but front pair coded on tower plane at u=+-4.4 outside tower width, visibly detached; invented north pair.
- Features: steeple cross, tower arches, step present; fanlight/gable window conflated behind tower.
- Materials: local brick TEXTURE and dark shingle roof plausible; stained glass as uniform dark accent.
- Footprint: documented size + tower fits footprint well.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: steeple is a squat octagonal cone vs documented steep spire; fanlight conflated behind tower
footprintProblem: none

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Floating front windows gone: flanking pair now attached on nave front beside tower, invented north pair removed, 5 arched windows/side retained, fanlight added in code. Nave gable, square tower and cross correct; brick palette correct, roof dark grey-brown.

Regression/detail check: No regression vs stage 3: same bbox, detached panels eliminated, opening rhythm regular; silhouette detail (spire profile) is the remaining simplification. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
