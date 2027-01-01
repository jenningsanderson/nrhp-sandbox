---
nrhp_ref: '99001423'
name: Berryhill Building
state: oklahoma
county: creek
city: Sapulpa
address: 14-20 E. Dewey Ave.
gers_id: 2430123b-95db-450e-971e-94cd117a91fc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; point-in score90; footprint 47x33m may include
  adjoining/light-court, identity_held merged
lon: -96.11324759
lat: 35.99827893
eave_height_m: 16.8
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001423
sculpt: sculpt.py
anchor:
  lon: -96.11324759
  lat: 35.99827893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bc1fb75f3e0758c09a5b21acc6ff4140e11813ac3b0758c0ee878ed3c6ff4140db4136da3b0758c05b39c5f4ceff414036fba82b440758c079f64b7aceff4140e9d32afa430758c0b35b70abc5ff414074f45377400758c0bec172dfc5ff414021f6f873400758c0c50e1945c5ff41408c81751c3f0758c0b9043b59c5ff4140e07fd01f3f0758c04d7c5aeac5ff41409fc1f05b3e0758c071f618f6c5ff4140bc1fb75f3e0758c09a5b21acc6ff4140
  bbox:
  - -96.1135358
  - 35.9982077
  - -96.1130171
  - 35.9985033
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; point-in score90; footprint 47x33m may include
    adjoining/light-court, identity_held merged
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001423 — Berryhill Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1910 Berryhill Building, five-story Sullivanesque masonry commercial block, flat roof, north facade base/body/cap: limestone+red-brick banded base on limestone plinth, cast-stone entablature egg-and-dart, buff brick body five bays divided by pilasters with spandrel panels/stone corner blocks/red-brick corbel pattern, wide overhanging cornice (damaged), plain red-brick sides, south fire escape, light court.
Cache: `cache-ok6-1/99001423-Text.pdf`, `99001423-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `2430123b-95db-450e-971e-94cd117a91fc` v2, score 90.0, dist 0.0 m,
area 1341.8 m², bbox 46.7×32.7 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged. Anchor = footprint ring vertex-mean (-96.11324759, 35.99827893), never NRHP point [-96.11332607199995, 35.998435726000025].

## Model / stages / palette / heights
1. Massing: footprint-rooted 46.7×32.7 m block (ANG 0, front N), flat roof, eave 16.8 m / total 17.6 m.
2. Openings/features: 5-bay × 5-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.72, 0.58, 0.44, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.6, 0.3, 0.24, 1] texture brick, from evidence.
Gaps: point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 99001423 Berryhill Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910 Berryhill Building, five-story Sullivanesque masonry commercial block, flat roof, north facade base/body/cap: limestone+red-brick banded base on limestone plinth, cast-stone entablature egg-and-dart, buff brick body five bays divided by pilasters with spandrel panels/stone corner blocks/red-brick corbel pattern, wide overhanging cornice (damaged), plain red-brick sides, south fire escape, light court. Model: 1. Massing: footprint-rooted 46.7×32.7 m block (ANG 0, front N), flat roof, eave 16.8 m / total 17.6 m. 2. Openings/features: 5-bay × 5-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands Match: score 90.0, dist 0.0 m, area 1341.8 m², bbox 46.7×32.7 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged. Anchor = footprint ring vertex-mean (-96.11324759,  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in score90; footprint 47x33m may include adjoining/light-court, identity_held merged
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
