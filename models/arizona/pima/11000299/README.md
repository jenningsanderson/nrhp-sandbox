---
nrhp_ref: '11000299'
name: Gordon Residence
state: arizona
county: pima
city: Tucson
address: 6225 N. Camino Escalante
gers_id: e7aefbc2-88a9-454a-9b94-d627a1dc89be
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive nearest, footprint incl patio/pool
lon: -110.93700027
lat: 32.31917293
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000299
sculpt: sculpt.py
anchor:
  lon: -110.93700027
  lat: 32.31917293
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000004a7cee04fbbb5bc07102d369dd284040eb73b515fbbb5bc0b9162d40db284040aad216d7f8bb5bc0d72fd80ddb2840406fd40ad3f7bb5bc08bc6dadfd9284040f88903e8f7bb5bc06e15c440d7284040ed0f94dbf6bb5bc05130630ad6284040d5cdc5dff6bb5bc0ab7b6473d52840405323f433f5bb5bc005fbaf73d3284040a7cb6262f3bb5bc0e54526e0d7284040b22b2d23f5bb5bc02bbea1f0d928404011346612f5bb5bc0e3a9471adc2840405d4f745df8bb5bc0edbb22f8df284040ecc1a4f8f8bb5bc0bd378600e0284040336e6aa0f9bb5bc046d3d9c9e02840404a7cee04fbbb5bc07102d369dd284040
  bbox:
  - -110.9372
  - 32.318953
  - -110.93673
  - 32.31936
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive nearest, footprint incl patio/pool
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000299 — Gordon Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Cliff May Gordon/Ocotillo House: burnt-adobe angular buttresses, ocotillo roof overhangs casting light/shadow, glass walls and gables at living/dining, beehive fireplace, patio/pool. NPS not digitized; 1963 Tucson Citizen photo captions + HSRC minutes read.

## Match decision

Chosen GERS `e7aefbc2-88a9-454a-9b94-d627a1dc89be` v2, score 30.6, dist 9.4 m,
area 848.7 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 9.4m'].
identity_held: nearest 9.4m score30.6 area849m2 incl patio/pool terraces; shrunk to house mass.
Anchor = footprint ring vertex-mean (-110.93700027, 32.31917293), never the NRHP point
(-110.93669192699997, 32.31898617300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×16 m modelled mass on footprint axes
   (u at -45.1°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.6 m / total 5.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 28x16 rectangle shrunk to 22x12 centre+wings; glass gables (accent gable triangles) and panelized glass walls legible, stepped triangular buttresses, ocotillo stick overhangs, beehive fireplace cylinder+cone. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.62, 0.42, 0.3, 1] roof [0.45, 0.3, 0.22, 1] accent(dark glass) [0.08, 0.12, 0.16, 1], texture brick; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 11000299 Gordon Residence

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest footprint including patio/pool terraces (849 m2); glass walls/gables and angular buttresses not legible in rectangular 28x16 m mass
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Large glass openings, central gable, buttress-like boxes, ocotillo overhang sticks and chimney gesture at Cliff May features, but plan is a solid rectangle and beehive fireplace is a generic chimney. Burnt-adobe/brown palette plausible; NPS not digitized, substitute captions/minutes only. Identity cap applied.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest footprint incl. patio/pool terraces (849 m2, score 30.6, 9.4 m); glass walls/gables still not legible under dominant brown roof planes
footprintProblem: merged

### Critique
Shrunk 28x16 m rectangle to 22x12 m centre+wings with glass-gable triangles, panelized glass walls, stepped triangular buttresses, ocotillo overhang sticks and beehive fireplace (cylinder+cone, visible in render). In render the brown burnt-adobe/roof palette [0.62,0.42,0.3]/[0.45,0.3,0.22] dominates and glass identity features read weakly. NPS not digitized, substitute captions/minutes only. Identity cap: merged terrace footprint, footprint 2.

### Regression / detail check
Vs stage-3: mass reduced and documented Cliff May features added - improvement. Openings/glass panels regular, no irregular overlap regression. Buttresses, ocotillo sticks and beehive silhouette present; no unevidenced dormers/signage.
