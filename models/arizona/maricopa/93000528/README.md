---
nrhp_ref: '93000528'
name: Sunflower Ranger Staiton
state: arizona
county: maricopa
city: Punkin Center
address: AZ 87 W of Punkin Center, Tonto NF
gers_id: 0d8c14b1-6391-45d8-997e-14ab7d302c69
overture_version: 4
status: finished
held_reason: null
lon: -111.48249564
lat: 33.89435662
eave_height_m: 3.35
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000528
sculpt: sculpt.py
anchor:
  lon: -111.48249564
  lat: 33.89435662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b1fcf9b6e0de5bc079fdeec27bf240402786e464e2de5bc020144a157bf2404015bfcef2e1de5bc057d7570d78f240406a954f45e0de5bc0b0c0fcba78f24040b1fcf9b6e0de5bc079fdeec27bf24040
  bbox:
  - -111.482568
  - 33.8942887
  - -111.4824384
  - 33.8944019
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000528 — Sunflower Ranger Staiton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix), `stage-6.gltf` (round-2 fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Sunflower Ranger Station residence: Craftsman bungalow wood frame, low cross-gable asphalt-shingle roof, horizontal board siding, open two-bay front porch with square posts on red-brick piers, masonry chimney, 6/1 and 4/1 sash, concrete foundation; barn/garage is second contributing building not modelled. Photos 1-3 viewed.

## Match decision

Chosen GERS `0d8c14b1-6391-45d8-997e-14ab7d302c69` v4, score 55.7, dist 14.3 m,
area 102.5 m², sources Microsoft ML Buildings.
score 55.7, dist 14.3m, polygon overlap; identity confident for residence range, complex second building flagged. Anchor = footprint ring vertex-mean (-111.482496, 33.894357),
never the NRHP point (-111.48271317204768, 33.89433141198445).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 14°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): cross-gable ridges lowered, two-bay porch given square posts on masonry piers and a shed porch roof, chimney widened at base; barn/garage remains unmodelled within the residence footprint. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

6. Round-2 fix (stage-6, re-judge 3.40, complex): roof rebuilt as one valley-clipped
cross-gable — main ridge 4.95 m / eave 3.35 m, cross ridge 4.75 m over the porch,
valley lines from the cross eave corners to where the cross ridge meets the main
south slope, main south slope a single planar hexagon; no overlapping gable planes
or shards, ridge caps, eave fascia and rafter tails added. Front wall recessed
behind the open two-bay porch (square posts on red-brick piers, beam, deck, low
screened board wall between piers with step gap at the door), front gable with vent
over the porch, chimney moved onto the main ridge. Barn/garage second contributing
building remains unmodelled — outside the matched residence footprint, flagged in
held_reason. Wall colour encoded via
`write_model(..., stage=6, texture_from_stage=6, wall_color_from_stage=6)`.

Wall [0.9, 0.87, 0.8, 1] texture `clapboard`, roof [0.44, 0.42, 0.4, 1], accent dark glass
only. Heights eave 3.35 m / total 5.6 m (ridge 4.95 m, chimney top) from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 93000528 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: cross-gable roofs intersect too steeply/messily and two-bay porch lacks square posts on red-brick piers; barn/garage second contributing building absent
footprintProblem: complex

## Critique
Craftsman bungalow residence, low cross-gable asphalt roof, horizontal siding, masonry chimney, regular sash. Residence footprint confident, complex incomplete. Wall baseColorFactor absent, pale texture suits white board siding; roof grey present.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: cross-gable roof planes still intersect messily and dominate the bungalow; barn/garage second contributing building absent
footprintProblem: complex

Stage-5: ridges lowered, two-bay porch given square posts on masonry piers with shed roof, chimney widened at base; wall factor [0.90,0.87,0.80] board siding encoded. Residence footprint confident and sash regular, but render roof intersection remains jagged/oversized vs low Craftsman cross-gable in photos, and complex is incomplete.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.

## Re-judge (stage-6)
Evidence: cache-az8-11 Section 7/desc + Photos sheet, stage-6 render vs stage-5 render and photos, candidate.gltf == rounds/stage-6.gltf (md5-verified, no rebuild), wall baseColorFactor [0.9,0.87,0.8] encoded with clapboard texture, roof [0.44,0.42,0.4]. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; complex cap applied.
Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: barn/garage second contributing building remains unmodelled outside the residence footprint, and porch piers render grey (roof material) rather than red brick
footprintProblem: complex

Stage-6 fixes the stage-5 hold: the roof is now one valley-clipped cross-gable (main ridge 4.95 m, cross ridge 4.75 m over the porch, planar valley-clipped south slope, ridge caps/fascia/rafter tails) with no jagged intersecting planes or shards, matching the low Craftsman cross-gable in the photos. Front wall is recessed behind the open two-bay porch — square posts on piers, beam, deck, low screened board wall between piers with step gap at the door (as documented), front gable vent over the porch, chimney on the main ridge. Sash openings are regular; cream board-siding palette is encoded in materials, not just README.
Regression/detail: no regression vs stage-5 — window panels remain regular with no overlap, no invented signage/dormers, silhouette details (cross-gable valleys, porch posts/piers/screen, gable vent, ridge chimney) are documented in Section 7/photos. Remaining gaps are the absent barn/garage (complex, flagged) and grey rather than red-brick piers.
