---
nrhp_ref: '11000575'
name: Van Schaick, Nellie Mae Kellogg, House
state: arizona
county: pima
city: Tucson
address: 4141 N. Pontatoc Rd.
gers_id: 8e802be0-a0dc-4b7d-8a24-bd1c07ddfdfc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive nearest
lon: -110.90431002
lat: 32.28406096
eave_height_m: 3.7
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000575
sculpt: sculpt.py
anchor:
  lon: -110.90431002
  lat: 32.28406096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005e013beddfb95bc0c4a16deb5d244040933f7331e1b95bc0e2163d015e244040e63dce34e1b95bc07119dc7b5d244040e5208dafe2b95bc0e28c06955d24404092393bbee2b95bc0fbc09f2b5b24404080892e5ee2b95bc0b49e10f05a244040f701486de2b95bc05688a29b58244040e7b63302e0b95bc085de2c6f58244040ab11b00ce0b95bc027ae19cf5624404070ce88d2deb95bc0747973b856244040118134addeb95bc0c5d5b7825c244040411f76f0ddb95bc077dc4b755c24404041086ddeddb95bc09aee75525f244040c9ffe4efdeb95bc0f924c1655f24404005bc71f7deb95bc03b76ab425e2440409fc2b6eadfb95bc0dc6d72535e2440405e013beddfb95bc0c4a16deb5d244040
  bbox:
  - -110.9044643
  - 32.2838965
  - -110.9041668
  - 32.2841613
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000575 — Van Schaick, Nellie Mae Kellogg, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1953 Joesler Ranch crescent, mortar-washed burnt adobe, complex telescoping gabled red terra-cotta tile roof, split-level NW wing, arched breezeway, recessed entry porch posts/brackets, vented brick chimney + weathervane, steel casements. Section 7 read.

## Match decision

Chosen GERS `8e802be0-a0dc-4b7d-8a24-bd1c07ddfdfc` v2, score 19.0, dist 21.0 m,
area 492.4 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 21.0m'].
identity_held: nearest 21m score19 area492m2; crescent size converges, assumptive.
Anchor = footprint ring vertex-mean (-110.90431002, 32.28406096), never the NRHP point
(-110.90394418199998, 32.28415545800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×17 m modelled mass on footprint axes
   (u at 49.2°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.7 m / total 6.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: overlapping rectangles replaced by 6-segment crescent arc, telescoping stepped tile hips, split-level raised end; breezeway is a real void under an arch bridge; walled patio arc, porch posts/brackets, vented chimney+weathervane. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.78, 0.66, 0.54, 1] roof [0.62, 0.32, 0.22, 1] accent(dark glass) [0.12, 0.15, 0.18, 1], texture brick; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 11000575 Van Schaick, Nellie Mae Kellogg, House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: crescent one-room-wide plan flattened to overlapping rectangles; arched breezeway is an arch on a solid end wall, not a breezeway void; identity_held assumptive match
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Telescoping red-tile gables, split-level wing, recessed porch columns, vented chimney and weathervane present; mortar-washed burnt-adobe palette plausible. Crescent curvature, walled patio entry, corbels/posts and split-level terrain blending absent. Footprint 492 m2, model extent overfills.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: identity_held assumptive match (492 m2, score 19.0, 21.0 m); segmented crescent roofs read fragmented in render
footprintProblem: too-big

### Critique
Crescent one-room-wide plan now legible as six arc segments with telescoping stepped tile hips, split-level raised end, real breezeway void under arch bridge, recessed entry porch posts/brackets, walled patio arc, vented brick chimney and weathervane, per Section 7. Mortar-washed burnt adobe [0.78,0.66,0.54] with terra-cotta tile [0.62,0.32,0.22] plausible. Segment joints fragment the roof reading. Identity cap: assumptive nearest, footprint 2.

### Regression / detail check
Vs stage-3: overlapping rectangles replaced by documented crescent and breezeway void - major improvement, no window regression; openings regular per segment. Chimney/weathervane/porch/breezeway silhouette documented; no unevidenced dormers/signage.
