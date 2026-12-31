---
nrhp_ref: '91000910'
name: All Saints' Episcopal Church
state: delaware
county: sussex
city: Rehoboth Beach
address: 18 Olive Ave.
gers_id: 0e75786b-e8c9-44a7-9e6f-4263ed5552db
overture_version: 3
status: held
lon: -75.07800660625
lat: 38.7187521875
eave_height_m: 3.7
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000910
anchor:
  lon: -75.07800660625
  lat: 38.7187521875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000000c3b8c49ffc452c03c4cfbe6fe5b43407d21e4bcffc452c07c8b3d6a025c43402fac76a801c552c01798bad0015c4340c454449701c552c0e85bd548015c4340c33a9f4b02c552c0f437a110015c4340be4f55a101c552c0f08c11e4fb5b43408fa67a32ffc452c0d22bafa6fc5b43405ad8d30effc452c062760591fb5b43405cea7b68fac452c085bc7905fd5b434032b0e99cfac452c03cf0d69efe5b4340f7521d17fac452c04e5bc8c8fe5b4340fd265eaffac452c0638bee6a035c4340386a85e9fbc452c05efcc808035c4340a9ddaf02fcc452c09399c1ce035c43403dae57a2fdc452c0759abb4c035c43405b6bde27fdc452c0d7f61b92ff5b43400c3b8c49ffc452c03c4cfbe6fe5b4340
  bbox:
  - -75.0782651
  - 38.7186147
  - -75.0777643
  - 38.7188662
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 52295190-afce-4a8a-83b8-0cff298aad33
  judge_agent: a8b2750a-467a-411f-8e49-3453b373564c
  fix_agent: b7f57bf3-b2af-4284-9dcc-1c9da3cb1f75
  rejudge_agent: c329b9f8-1707-4559-b1fc-d6fe0a06b5ca
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000910 — All Saints' Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 pp.1-4 + Photos pp.1,3,5,7 viewed. 'small Arts and Crafts building, constructed in 1893 at 18 Olive Avenue...hand-molded brick, board-and-batten wainscotting, shingle walls, fish-scale shingle gables, ribbon windows, and a low-pitched roof...rectangular in plan, 100 x 30 feet, with the narrow, gable entrance oriented to the north. The church is adjoined through the former southeast portico to a Parish House...rectangular building...oriented perpendicular to the church. A chapel...southwest corner...extended to create a side aisle [west, 1962]...brick foundation...board-and-batten wainscotting on the bottom with shingle on the top...heavy cornice...composite shingles...bell cote rises from the peak of the roof on the southern end above the altar...replaced by a slender metal spire with a much smaller base covered with weatherboarding [1942]...gable entrance...large eave filled with fish-scale shingles. The rose window in the gable end was removed...two porches raised on three steps flank the church vestibule...long ribbon window facing Olive Avenue...side aisle...paired, pivoted, ribbon windows...north end of the aisle is lighted by two round arched windows, and the aisle wall is supported by brick buttresses...south elevation...Two small round arched windows...height of the wall to the eaves is about 12 feet...east elevation...paired ribbon windows.' Photos show a steep main gable (not low in effect), slender white spire near south end, west aisle cross-gables, parish house lower perpendicular block SE.

## Match decision

Top candidate chosen: score 63.6, dist 1.4 m, area 741.4 m2, exact name 'All Saints Episcopal Church'. Footprint problem (merged): outline spans 41x24 m, far larger than the 30.5x9.1 m church; it merges church + west aisle + SE parish house and apparently neighbouring masses west and NE. Modelled: central church block + west aisle + SE parish house within outline; west/NE merged lobes left unmodelled rather than inventing neighbours. Identity confident by exact name; anchor unverified, footprint fit poor.
Chosen GERS 0e75786b-e8c9-44a7-9e6f-4263ed5552db v3, score 63.6, dist 1.4 m,
area 741.4 m2, Overture height 5.542303562164307, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'All Saints Episcopal Church', evidence ['dist 1.4m', "name-sim 1.00 'All Saints Episcopal Church'"].
NRHP point [-75.07807353999993, 38.71875121800008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.07800660625, 38.7187521875), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands and
   documented features; lettering not modelled.

Heights: eave 3.7 m, total 15.5 m. Eave 3.7 m (12 ft documented) / ridge 10.6 m from steep gable Photos pp.3,5 / slender spire total 15.5 m; Overture height 5.54 m is between eave and ridge, not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments. Status held pending
independent judge.

## Stage 5 fix (2026-12-30)
Judge's largest discrepancy addressed within the merged-footprint limit: stubby pyramid spire replaced with a slender needle (0.84 m base, tall narrow bell stage with tall arched openings, eave flare, finial cross; total height unchanged at 15.5 m); parish house refined with cornice band and regular east gable-end sash; north porches given brick-arch openings and hipped caps instead of crude blocks. West/NE merged lobes remain unmodelled rather than inventing neighbours. Render-checked: needle spire silhouette now matches Photos 3-5.

## Judge reviews

# Judge review — 91000910

Final scores: 3.5/3.0/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Merged 741.4m2 footprint spanning church+aisle+parish house+neighbour lobes; modelled masses do not fill/root in the outline, and spire is stubby versus slender needle in photos.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Independent judge (did not sculpt); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-S2*.

Massing/roof: steep main gable, west aisle and perpendicular SE parish house present, but ridge/spire proportions off — pyramid spire too short/thick, parish block crude. Openings: north ribbon window, flanking doors, east/west ribbon windows and round-arch pairs per text; parish windows sparse/inferred. Features: bell-cote base, buttresses, porches and cross-gable dormers attempted, porches crude blocks. Materials: shingle walls, pale wainscot/cornice bands plausible. Footprint fit below bar: outline far larger than 100x30ft church, west/NE lobes unmodelled.

Identity: confident by exact name 'All Saints Episcopal Church' and 1.4m distance, but footprint is merged and anchor unverified.

## Re-judge (stage-5, separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.0/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged 741.4 m2 footprint spanning church+aisle+parish house+neighbour lobes; modelled masses still do not fill/root in the outline (west/NE lobes unmodelled).
footprintProblem: merged

Justification: Stage-5 fix verified in fresh render + sculpt.py (candidate = stage-5.gltf): stubby pyramid replaced by slender needle spire (0.84 m base, tall narrow bell stage with tall arched openings, eave flare, finial cross, total 15.5 m unchanged) matching Photos 3-5 silhouette; north porches now have brick-arch openings and hipped caps, parish house gained cornice band and regular east sash. Steep main gable, west aisle, perpendicular SE parish house, ribbon/round-arch openings, shingle walls with pale wainscot/cornice remain as before — no regression, no invented neighbours. Held solely on footprint fit: the merged outline remains far larger than the 100x30 ft church and the anchor is unverified, so footprint stays 2.5 (<3 bar) despite massing/features gains. Identity: confident — exact name 'All Saints Episcopal Church', 1.4 m distance.
