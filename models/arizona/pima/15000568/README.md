---
nrhp_ref: '15000568'
name: Catalina Foothills Estates Apartments
state: arizona
county: pima
city: Tucson
address: 2600 E. Skyline Dr.
gers_id: b36a81e2-2617-4522-bfdc-bf901e5a773a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93243795
lat: 32.32265473
eave_height_m: 6.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000568
sculpt: sculpt.py
anchor:
  lon: -110.93243795
  lat: 32.32265473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002000000013d4f02dacbb5bc0a08b868c47294040211e8997a7bb5bc0ada1d45e442940408d08c6c1a5bb5bc07007ea9447294040fea666c5a6bb5bc0882f134548294040bd72bd6da6bb5bc057772cb649294040ecdcb419a7bb5bc0336dffca4a29404027dbc01da8bb5bc0b6099c114a294040153f2196a8bb5bc09818cbf44b29404002b7eee6a9bb5bc0e6cfb7054b294040fdf9b660a9bb5bc0cd3ffa264d2940403ecf9f36aabb5bc0d2109f854e294040618bdd3eabbb5bc038f6ecb94c2940409ca38e8eabbb5bc0087250c24c29404054a9d903adbb5bc043705cc64d29404012a0a696adbb5bc0af264f594d2940400de36e10adbb5bc0378e588b4f2940404eb857e6adbb5bc054a1cbe55029404041f0f8f6aebb5bc031d120054f294040299485afafbb5bc0d2c8e7154f29404070404b57b0bb5bc0adbeba2a50294040408864c8b1bb5bc0a2444b1e4f29404058ca32c4b1bb5bc05a643bdf4f294040340ef5bbb0bb5bc01efe9aac512940408d25ac8db1bb5bc07cd2890453294040b1e1e995b2bb5bc0b9382a3751294040517754ebb3bb5bc029eed34c52294040c1fb4fa3b5bb5bc03d9347814f294040f168e388b5bb5bc02b14e97e4e2940401e34bbeeadbb5bc028f38fbe49294040b988efc4acbb5bc0b77f65a549294040b4cbb73eacbb5bc0a08b868c4729404013d4f02dacbb5bc0a08b868c47294040
  bbox:
  - -110.9329613
  - 32.322399
  - -110.931992
  - 32.322846
publishable: false
footprint_problem: complex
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000568 — Catalina Foothills Estates Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1963 Wörner Baz Mexican Colonial apartments, two residential compounds 24 units, CMU stucco, built-up/clay-tile roofs, steel windows, decorative pillars/statuary, loggias/glass. Section 7 read; modelled one compound.

## Match decision

Chosen GERS `b36a81e2-2617-4522-bfdc-bf901e5a773a` v2, score 59.6, dist 10.4 m,
area 1556.4 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 10.4m', 'polygon-overlap 1.00 of footprint'].
score59.6 dist10.4m area1556m2 polygon-overlap; one of two compounds, second compound/caretaker not modelled.
Anchor = footprint ring vertex-mean (-110.93243795, 32.32265473), never the NRHP point
(-110.93221356071116, 32.32233562082168).

## Model / stages / palette / heights

1. Massing: footprint-rooted 78×20 m modelled mass on footprint axes
   (u at -21.7°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 6.8 m / total 8.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 78x20 solid slab replaced by 44x30 courtyard compound: four tile-hipped two-story bars, open courtyard, entry arch gap, courtyard loggias+balcony rail, decorative pillars with statuary. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.93, 0.9, 0.84, 1] roof [0.62, 0.34, 0.24, 1] accent(dark glass) [0.11, 0.15, 0.19, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 15000568 Catalina Foothills Estates Apartments

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 2/3/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: one compound modelled as solid 78x20 m two-story slab filling 1556 m2 footprint; courtyard compound plan, clay-tile roofs, loggias, pillars/statuary absent
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Regular two-story 12-bay rhythm, stucco palette, banding and front loggia columns gesture at Mexican Colonial apartments. Second compound, caretaker/laundry, recessed balconies, decorative pillars/statues and tile roof forms absent; solid slab is wrong plan form for a compound.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: only one of two compounds modelled (85 contributing resources); decorative pillars/statuary generic
footprintProblem: complex

### Critique
78x20 m solid slab replaced by 44x30 m courtyard compound: four clay-tile-hipped two-story bars, open courtyard, entry arch gap, courtyard loggias with balcony rails, decorative pillars with statuary, regular two-story bays outer and courtyard faces per Section 7. Stucco [0.93,0.9,0.84] with clay tile [0.62,0.34,0.24] plausible; built-up roof areas and second compound/caretaker/pool etc. absent. Footprint 1556 m2 polygon-overlap for one compound, complex cap 2.

### Regression / detail check
Vs stage-3: courtyard plan, tile roofs, loggias and pillars/statuary added - major improvement, bays regular two-story rhythm, no overlap regression. Statuary is documented here (not unevidenced); no signage/dormers invented.
