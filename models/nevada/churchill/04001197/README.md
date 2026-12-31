---
nrhp_ref: 04001197
name: Fallon City Hall
state: nevada
county: churchill
city: Fallon
address: 55 E. Williams Ave.
gers_id: 784d6f23-0fa6-4f3f-952b-b1ab8cafbe93
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.7779857625
lat: 39.47451364375
eave_height_m: 5.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001197
anchor:
  lon: -118.7779857625
  lat: 39.47451364375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000006b33a9fcc6b15dc062aefb7db5bc43405f29cb10c7b15dc0554b3acac1bc4340b197b734c8b15dc06d8d08c6c1bc43403a36a737c8b15dc0c6e63e94c3bc4340ebd4a6fbcab15dc0372c5789c3bc43402d9622f9cab15dc0436a7f0cc2bc4340f1bc546cccb15dc0322da006c2bc4340a9dfe066ccb15dc04b4dccc4bebc4340ce76e0f7cab15dc05d8aabcabebc434092ba53f0cab15dc0122d1e83babc4340516c054dcbb15dc0e8ad7081babc4340f14cc34bcbb15dc048d04ebcb9bc4340bbd7a436ccb15dc05f121db8b9bc434009ba0732ccb15dc061a8c30ab7bc4340d4a9e111cbb15dc04966f50eb7bc4340156b5d0fcbb15dc056760b6eb5bc43406b33a9fcc6b15dc062aefb7db5bc4340
  bbox:
  - -118.778102
  - 39.4742868
  - -118.7777702
  - 39.4747186
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001197 — Fallon City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Fallon City Hall (1931, Frederick DeLongchamps), 55 E Williams Ave, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-4 viewed. Spanish Colonial Revival, 14,352 sq ft, one story over high basement, fired brick stretcher walls, hipped/gabled terra-cotta tile roof 6/12, north primary facade with wall dormer, semicircular arched main entrance with curvilinear keystone, steps with wrought-iron balustrades, ornate light fixtures, recessed wood double door with multi-light arched window, matching south and west entrances, wood double-hung windows with metal balcony-railing details below, 30-ft tower (lowered from 50 ft after 1954 earthquake) with arched openings, bricked-in fire garage doors west. Park/fountain south NOT modelled.

## Match decision

REASSIGNED: top 08159296 named 'Fallon Nugget' (1,780 m2) rejected by name/use as casino; chosen 784d6f23 (1,100 m2, 0.8 m, score 39.2) unnamed footprint at NRHP point, complex outline 28.5x47.8 m, oversize vs ~667 m2/floor implied footprint (merged/park edges flagged); model volumes scaled within extents. Anchor unverified.
Anchor = footprint ring vertex-mean (-118.7779857625, 39.47451364375),
never the NRHP point [-118.77776355699996, 39.47448719800008]. Footprint 1100.2 m2,
dist 0.8 m, score 39.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 10.2 m. Eave 5.4/ridge 8.0, tower top 10.2 m (30 ft tower stated); Overture height 6.1 m noted.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: 30-ft tower reduced to roof box, weak north dormer/entrance, merged footprint): west siren/hose tower rebuilt protruding from the roof mass to the stated 30 ft (9.14 m) with arched openings and cornices, north wall dormer raised with arched window, keystone, step balustrades and entry lights. Merged 1,100 m2 footprint remains flagged too-big; no re-root without candidate data. Regression: height now matches stated tower height. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 04001197 Fallon City Hall

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2.5/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 30-ft tower is reduced to a tiny roof box and north wall dormer/arched entrance composition barely reads; 1,100 m2 merged footprint oversizes the 14,352 sq ft building.
footprintProblem: too-big

## Assessment
One-story brick Spanish Colonial mass, terra-cotta hipped/gabled roof, arched entries and regular double-hung windows present.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Restore tower to stated 30 ft with arched openings, wall dormer, keystone arch/steps/balustrade/lights; re-root to true footprint excluding merged edges.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged 1,100 m2 footprint remains flagged and the model is an oversize long block (26.5x45.0 m extents); the rebuilt west tower reaches the stated 30 ft (9.14 m) but rises only ~1.1 m above the main ridge, so it still reads as a small roof box against Photos 1-3, and the north wall dormer/entrance pavilion merges into the roof.
footprintProblem: too-big

Assessment: Tower protrudes from the roof mass with arched openings/cornices, north dormer raised with arched window, keystone, step balustrades and entry lights, arched south/west entrances, balcony-railing details and regular double-hung windows present. Brick/terra-cotta tile palette correct in kind, walls more saturated than the light fired brick in photos.
Regression/detail check vs stage-3: Openings regular; tower/dormer silhouettes improved but still weak. No irregular openings or invented ornament beyond documented details.
