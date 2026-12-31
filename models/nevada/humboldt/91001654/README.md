---
nrhp_ref: 91001654
name: Winnemucca Grammar School
state: nevada
county: humboldt
city: Winnemucca
address: 522 Lay St.
gers_id: 274c444f-4a4d-4b7a-9d4b-b70a987c4b6b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.73451697894737
lat: 40.970173626315784
eave_height_m: 5.2
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001654
anchor:
  lon: -117.73451697894737
  lat: 40.970173626315784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000e3bbde47ff6e5dc0a5f44c2f317c4440fa9eecc1ff6e5dc0feddf1dc317c444047228f3b006f5dc057c7968a327c4440294effa3006f5dc0a5daa7e3317c44403b43273a016f5dc051f0b9b8327c444011f28b5c016f5dc0874b3382327c444045e570f7036f5dc07ff21c36367c444098daf74d066f5dc0ce119e75327c4440eafd90c8086f5dc0954d147c2e7c4440b4b92011096f5dc05a0751082e7c444002b9c491076f5dc072970ee72b7c444086860f36066f5dc002cef7f8297c444034ab2d2b036f5dc0ff36d5a4257c4440ac85a3f5016f5dc0c4526eec237c44408fa67a32ff6e5dc0ce1c925a287c44403db1f3dbfc6e5dc0e93d3a1a2c7c4440483c3487ff6e5dc029d9a0e52f7c4440718dcf64ff6e5dc0883dfe1c307c4440c5e74eb0ff6e5dc0f3075e88307c4440e3bbde47ff6e5dc0a5f44c2f317c4440
  bbox:
  - -117.7349284
  - 40.9698463
  - -117.7341833
  - 40.9704044
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: dad77f95-b229-4ed8-a996-1d921db85549
  judge_agent: 1be24238-31fd-4681-a4e1-3f2dd04d081e
  fix_agent: d2bf5ac4-3e97-47d8-92f7-107dda2d757f
  rejudge_agent: 6b31ff8a-535e-4606-81d6-a177a101f680
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001654 — Winnemucca Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending re-judge (stage-4 was the judge gate).

## Evidence

Winnemucca Grammar School (1927), 522 Lay St, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (1990, Lay St facing S/SW/SE). Nearly square red-brick building, central two-story core within larger one-story mass, flat built-up roofs, white cast-stone ornament, symmetrical primary facade, canopied entry in protruding two-story three-bay central mass, recessed center bay large library windows above doorway, double horizontal cornice bands with rectilinear ornament, shallow crenelations, square-within-square plan classrooms around auditorium/gym core, sign panel over entry (lettering not modelled). Portable classrooms and replacement high-school structure NOT modelled.

## Match decision

Chosen 274c444f (1,942 m2, 7.4 m, score 62.6, margin 4.8) over overlapping 4442d686 (1,515 m2, 12.2 m) - duplicate/overlapping footprint variants flagged, larger nearer chosen; rejected Portable 1/2/3 by name. Outline extents ~62x62 m frame, oversize/merged flagged; model square massing within extents. Anchor unverified.
Anchor = footprint ring vertex-mean (-117.73451697894737, 40.970173626315784),
never the NRHP point [-117.73457497655879, 40.969811693173426]. Footprint 1941.7 m2,
dist 7.4 m, score 62.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 10.1 m. One-story eave 5.2, two-story core parapet 9.6 m from Photos 1-3 proportion; Overture height 5.1 m matches one-story mass.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (judge largest: oversize/merged duplicate footprint, pale slit windows, weak entry/library bay): window accent changed from pale cast-stone to dark glass, classroom windows enlarged to regular 2.3 m bays with sill bands, entry projection deepened with flanking windows/canopy columns, projecting library bay with three windows, sign panel moved to entry. Duplicate/merged footprint variant NOT resolved (no index/candidate data in repo); footprint remains flagged too-big. Regression: extents unchanged. Pending independent re-judge; still HELD.

## Judge reviews

# Judge review — 91001654 Winnemucca Grammar School

Independent judge (did not sculpt this model), Nevada tranche2-0, stage-3 candidate.
Compared candidate.gltf pipeline render plus depth-buffer re-renders (two
azimuths; painter-sort diagonals and texture-color loss in the pipeline
renderer not scored as model defects; materials scored from sculpt.py
WALL/ROOF/TEXTURE palette) against README evidence, nomination Section 7 /
description text and nomination photos in cache-tranche2-0 (photos not
digitized where README so states), and tranche2-0.json match data.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Oversize/merged duplicate footprint (1,942 m2, ~62x62 m) inflates square mass; classroom windows are pale slits and protruding three-bay entry/library bay barely reads.
footprintProblem: too-big

## Assessment
Central two-story core within one-story flat-roof mass, canopy and crenellation dots present; brick/cast-stone palette correct.

## Regression / detail checks
Stage-3 is the first judged round (no prior judged version to regress
against). Window/bay regularity checked in depth-buffer renders: openings
are regular rectangles except where noted above; no irregular overlapping
opening shapes scored. Silhouette details (chimneys, dormers/belfry/cupola/
turret, signage, porch/portico) checked against Section 7/photos;
discrepancies are in Largest discrepancy / fix instructions.

## Fix instructions
Resolve duplicate footprint variant and re-root at true school extent; enlarge regular classroom windows, projecting entry mass, library windows, cornice bands/sign panel.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared depth-buffer renders of candidate.gltf at two azimuths (candidate verified byte-identical to rounds/stage-5.gltf) against stage-3 geometry/extents, nomination Section 7/description and Photos pp.1-3 in cache-tranche2-0 (08000509 photos not digitized, text-judged), README match evidence, and sculpt.py WALL/ROOF/TEXTURE palette (wall texture color not in render). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3.5/3.5/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Oversize/merged duplicate footprint (1,942 m2, model extents 67.9x67.9 m in frame) remains unresolved and inflates the nearly-square mass; the huge flat roof slabs dominate and the two-story core/entry read small against the Lay St facade in Photos 1-3.
footprintProblem: too-big

Assessment: Dark-glass classroom windows are now regular 2.3 m bays with sill bands, entry projection deepened with flanking windows/canopy columns, projecting library bay with three windows plus library row, sign panel at entry, cornice bands and crenelations present. Red brick/cast-stone palette correct.
Regression/detail check vs stage-3: Openings regular, no pale-slit regression; extents unchanged. Crenellation/sign silhouettes present, lettering not modelled as documented.
