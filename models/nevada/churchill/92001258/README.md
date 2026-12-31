---
nrhp_ref: 92001258
name: Churchill County Courthouse
state: nevada
county: churchill
city: Fallon
address: 10 Williams St.
gers_id: 17e6a3ff-7a24-4768-b320-3191df7a3f2a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.77739235
lat: 39.475553000000005
eave_height_m: 7.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001258
anchor:
  lon: -118.77739235
  lat: 39.475553000000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075594c6cbeb15dc0f7e7a221e3bc4340c0401020c3b15dc06e60bc30e3bc4340195b632bc3b15dc0cc9bc3b5dabc4340ce739f77beb15dc05523aaa6dabc434075594c6cbeb15dc0f7e7a221e3bc4340
  bbox:
  - -118.7775372
  - 39.4754227
  - -118.7772475
  - 39.4756833
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001258 — Churchill County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Churchill County Courthouse (1903, Ben Leon), 10 Williams St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-2 viewed (1987 looking SW). Two-story frame Neo-classical, N-S longitudinal axis, north terminus of main street, monumental pedimented portico paired Ionic columns, second-floor porch/balustrade, hipped asphalt roof, hipped cupola with stylized fanlights centrally above portico, pediment inscribed CHURCHILL 1903 (lettering not modelled), extended eave simple board cornice, three-bay weatherboard walls cornerboards, 1/1 double-hung simple surrounds projecting sills, masonry foundation. Fire/telephone/search-rescue buildings on parcel NOT modelled.

## Match decision

REASSIGNED by name: candidates at NRHP point (59a8a146 459 m2 score 33.9 etc., ~390 m W) rejected - point is offset west toward county admin complex; chosen 17e6a3ff named 'Churchill County Courthouse' (709 m2, 24.9x28.6 m rectangle) from jail-record candidate list, adjacent east of jail parcel per both nominations. Duplicate check: not used by any other model. Anchor unverified, identity flagged.
Anchor = footprint ring vertex-mean (-118.77739235, 39.475553000000005),
never the NRHP point [-118.78173077999998, 39.47505714300007]. Footprint 709.4 m2,
dist 29.3 m, score 40.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Churchill County Courthouse. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 13.2 m. Eave 7.4/pediment 10.4, cupola top 13.2 m from 1987 photo proportion (two stories+portico+cupola).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: monumental portico/balustrade not reading, sunk cupola, oversize rectangle): solid portico sides removed, six paired Ionic columns with capitals, entablature, deeper second-floor deck with front/side balustrades, main block shrunk inside the rectangle to a three-bay front, cupola raised on a drum above the portico with fanlights and cornice. Named reassignment/anchor remains unverified, footprint flagged too-big. Regression: overall extents unchanged. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 92001258 Churchill County Courthouse

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/2.5/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Monumental pedimented portico with paired Ionic columns and second-floor balustrade does not read, cupola is sunk/small, and 709 m2 rectangle is oversize for the three-bay courthouse.
footprintProblem: too-big

## Assessment
Two-story weatherboard block, hipped roof, cupola trace and regular 1/1 three-bay rhythm present; named reassignment adjacent to jail is plausible but anchor unverified.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Rebuild portico/pediment/paired columns/balustrade, raise hipped cupola with fanlights above portico, verify/shrink footprint to courthouse extent.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/4/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Oversize 709 m2 named rectangle remains: the full-footprint foundation slab reads as a plaza around a shrunk 18x21 m main block that is too wide/short vs the narrow longitudinal courthouse in the 1987 photo, cupola sits back on the main roof rather than centrally above the portico, and the reassigned anchor is unverified.
footprintProblem: too-big

Assessment: Open monumental portico with six paired Ionic columns/capitals, entablature, deeper second-floor deck with front/side balustrades, three-bay front, cornerboards, raised cupola on a drum with fanlights/cornice and regular 1/1 rhythm all read. White weatherboard/dark hipped roof palette correct.
Regression/detail check vs stage-3: Openings regular; portico/cupola silhouettes much improved vs stage 3, no solid portico sides. Pediment inscription panel present, lettering not modelled.
