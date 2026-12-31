---
nrhp_ref: '11000571'
name: Hall, Arthur C. and Helen Neel, House
state: arizona
county: pima
city: Tucson
address: 4875 N. Campbell Ave.
gers_id: f1c14259-db77-41c5-af74-43c02f4e42dc
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest footprint 32.3m, score 7.7'
lon: -110.94194102
lat: 32.29751864
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000571
sculpt: sculpt.py
anchor:
  lon: -110.94194102
  lat: 32.29751864
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ab025a5f49bc5bc03baea12f1826404027a83c154bbc5bc0b2f8a81a182640400f4f65074bbc5bc00dda50d614264040981e03684abc5bc04996dddd1426404033e3c85e4abc5bc02c6ffdaa12264040d53cec2a49bc5bc00e2840b912264040db41db2049bc5bc0e69a5d5210264040b9ed314745bc5bc07583578110264040ade3535b45bc5bc04820144a15264040eeb5a0f746bc5bc0e9e9c83615264040b2101d0247bc5bc0066dcdb117264040ecc3d55c49bc5bc041fb479517264040ab025a5f49bc5bc03baea12f18264040
  bbox:
  - -110.9420827
  - 32.2973731
  - -110.9417284
  - 32.2976131
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 1.0
  footprint_fit: 1.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest footprint 32.3m, score 7.7'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000571 — Hall, Arthur C. and Helen Neel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1941 Joesler Spanish Colonial Revival, plastered mud adobe, Mission-tile cross-gabled roof, east wing Contemporary shed/monitor, prominent brick-capped chimney + weathervane, steel casements. Section 7 read.

## Match decision

Chosen GERS `f1c14259-db77-41c5-af74-43c02f4e42dc` v2, score 7.7, dist 32.3 m,
area 630.5 m², sources OpenStreetMap, Microsoft ML Buildings, evidence [].
identity_held: nearest 32.3m score7.7 area630m2; size/form converge, NRHP point offset from footprint, no nearer candidate.
Anchor = footprint ring vertex-mean (-110.94194102, 32.29751864), never the NRHP point
(-110.94148890999998, 32.29716959600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30×16 m modelled mass on footprint axes
   (u at -26.1°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.6 m / total 6.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: plan shrunk 30x16->24x14, monitor clerestory glass band added to east wing, brick-capped chimney and weathervane enlarged/legible; identity cannot be fixed by sculpting. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.88, 0.82, 0.72, 1] roof [0.62, 0.3, 0.2, 1] accent(dark glass) [0.12, 0.15, 0.18, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 11000571 Hall, Arthur C. and Helen Neel, House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 3/3/4/3/1 = 2.8
Verdict: HELD
Largest discrepancy: identity unconfirmed: nearest footprint 32.3 m away, score 7.7, README identity_held; model cannot be verified as this house
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Cross-gabled Mission-tile roof, east shed/monitor wing, prominent chimney and weathervane are strong documented features; plastered adobe palette and steel-casement rhythm plausible. Scale/plan (30x16 m rectangles) unverified against footprint identity, so footprint capped at 1 despite feature fidelity.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/4/1 = 3.2
Verdict: HELD
Largest discrepancy: identity unconfirmed: nearest footprint 32.3 m away, score 7.7, identity_held; sculpting cannot fix identity
footprintProblem: wrong-building

### Critique
Model itself improved: plan shrunk to 20x11 m main + east shed/monitor wing with clerestory glass band, Mission-tile cross-gables, plastered adobe palette [0.88,0.82,0.72] with tile [0.62,0.3,0.2], brick-capped chimney and enlarged weathervane legible in render, steel casements regular. But footprint identity remains unverified (630 m2, no nearer candidate), so footprint capped at 1 and verdict HELD however good the form.

### Regression / detail check
Vs stage-3: monitor band, chimney cap and weathervane strengthened - improvement, no regression. Windows regular, no irregular overlap. Chimney/weathervane silhouette documented and present; no unevidenced dormers/signage/statues.
