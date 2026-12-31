---
nrhp_ref: '82002084'
name: Ong's, Jim, Market
state: arizona
county: maricopa
city: Phoenix
address: 1110 E. Washington St.
gers_id: c502014a-2174-4cd7-acfb-73bffeb38e75
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05844161
lat: 33.44856571
eave_height_m: 5.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002084
sculpt: sculpt.py
anchor:
  lon: -112.05844161
  lat: 33.44856571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000021fc30e7be035cc0452fa3586eb94040579cc5e6be035cc017a3096f6ab94040bcd7ffefbe035cc0c08355ab65b940403a8ceec5bc035cc085c7c8a365b94040db6cacc4bc035cc05457998466b940405eefa3bfbc035cc017a3096f6ab94040db80199dbd035cc082e3326e6ab940406f40f09dbd035cc03a5f47776bb940406495d233bd035cc08d5da27a6bb94040c3b41435bd035cc02d7d433c6db94040c313d5b6bc035cc045bf11386db9404070157ab3bc035cc0b06fcc576eb9404021fc30e7be035cc0452fa3586eb94040
  bbox:
  - -112.0585289
  - 33.4484143
  - -112.0583924
  - 33.44868
publishable: false
footprint_problem: none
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

# 82002084 — Ong's, Jim, Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: one-story brick market, east end of 3-unit block, pink scored-brick front, two double doors flanking central display, iron canopy Chinese embellishment, sign panel, curvilinear Chinese parapet with central gap/balustrade, stepped east parapet, 3 east windows + side entry. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `c502014a-2174-4cd7-acfb-73bffeb38e75` v2, score 35.3, dist 4.7 m,
area 326.7 m², sources OpenStreetMap, USGS Lidar. score35.3 dist4.7 margin0.1 over 511.9m2 ML footprint - OSM/USGS footprint + east-end-of-block convergence chooses 326.7m2, identity_held.
Anchor = footprint ring vertex-mean (-112.05844161, 33.44856571), never the NRHP
point (-112.05834587299995, 33.448571284000025). Held/identity flags: identity_held thin margin flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 5.2 m / total 6.6 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): clean Chinese parapet/sign/canopy forms with balustrade gap and blank sign panel, pink brick desaturated, party windows removed. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002084 Ong's, Jim, Market

Scores: 3.5/3.5/3.0/3.0/3.0 = 3.20
Verdict: HELD
Largest discrepancy: curvilinear Chinese parapet/sign/canopy reduced to messy slabs and pink brick oversaturated
footprintProblem: none

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 1-storey brick east end of 3-unit block, pink scored-brick front, two double doors flanking central display, iron canopy/Chinese embellishment, sign panel, curvilinear parapet central gap/balustrade, stepped east parapet, 3 east windows + side entry. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: single-storey block with parapet gap/step present.
- Openings: front doors/display and east 3 windows + entry correct; invented west party-wall windows, rear generic.
- Features: canopy on thin columns, sign trim slab, balustrade slab; Chinese embellishment/lettering absent, slabs overlap in render.
- Materials: pink brick direction correct but WALL too saturated salmon; flat roof grey.
- Footprint: thin margin 0.1, east-end convergence defensible, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: curvilinear Chinese parapet still stepped slabs, sign lettering blank; thin-margin identity
footprintProblem: none

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Cleaner parapet/sign/canopy forms with balustrade gap and blank sign panel, pink brick desaturated in palette, party windows removed, east windows/side entry retained. Front canopy and double doors read; parapet curve and Chinese embellishment remain schematic.

Regression/detail check: No regression vs stage 3: bbox unchanged, sparser party wall correct, no messy added slabs; thin margin caps footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
