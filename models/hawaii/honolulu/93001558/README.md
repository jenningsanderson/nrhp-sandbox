---
nrhp_ref: 93001558
name: Smyth, Mabel, Memorial Building
state: hawaii
county: Honolulu
city: Honolulu
address: "501 Punchbowl St. (510 S. Beretania St.)"
gers_id: 7cca6c2e-a0da-4173-ac8e-d1266272df70
status: held
held_reason: "independent re-judge HELD mean 3.40; Footprint still the merged 865 m2 outline: the documented 42x69 ft L-plan is now modelled at correct scale inside it, but its NW-portion subdivision/placement is inferred, not footprint-verified."
footprint_problem: too-big
lon: -157.855185425
lat: 21.306884675
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001558
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 4.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "independent re-judge HELD mean 3.40; Footprint still the merged 865 m2 outline: the documented 42x69 ft L-plan is now modelled at correct scale inside it, but its NW-portion subdivision/placement is inferred, not footprint-verified."
  review_status: "independent re-judge after stage-5 fix (rejudge-7.json); see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.855185425
  lat: 21.306884675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 (version 2)
  footprint_wkb_hex: 01030000000100000009000000355ab33a5ebb63c044d14dac9d4e3540e27261495ebb63c0eae1708b9e4e354082c3b0685fbb63c058ec8a749a4e354059d70d805dbb63c0436e2b627d4e3540b986be605cbb63c0ace46377814e3540b6d4e6a45cbb63c06e5ee685854e354024c44b265dbb63c0db85e63a8d4e35408cdcd3d55dbb63c0534f30ad974e3540355ab33a5ebb63c044d14dac9d4e3540
  bbox: [-157.8553966, 21.3066007, -157.8550266, 21.3071067]
publishable: false
---

# 93001558 - Smyth, Mabel, Memorial Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD (independent re-judge after stage-5 fix, mean 3.40; see JUDGE.md), status held.50; see JUDGE.md), status held.

## Evidence

1941 C.W. Dickey, two-storied L-shaped reinforced concrete/stucco, ceramic-tile hip roof with overhanging eaves, approx 42x69 ft, entrance via two stair sets to central landing, ape-leaf railing and ape-leaf/caduceus panel above door, four office bays left of entrance with casement pairs per floor in vertical panels with ape-leaf reliefs, larger end rooms with three casement sets, auditorium right revealed by inset vertical panels, bronze rain spouts. Photos viewed: south elevation, entrance panel '510', railing, interior. Nomination Text+Photos digitized, cache-first.

## Match decision

REASSIGNED. Top candidates at NRHP point (Honolulu Hale 3607 m2/26.7 m, Hawaii State Library, Kalanimoku Building) are named neighbours, rejected. Chosen 7cca6c2e is named 'The Queen's Conference Center' in Overture (medical/hospital, OSM+ML, version 2, hipped roof, height 9.27 m) - the Smyth Building's later name - at 510 S Beretania coordinates 21.30694,-157.85528, ~190 m NE of the NRHP point. Area 865 m2 vs nomination 269 m2, so outline merges later annex/conference fabric. GERS not used elsewhere in Honolulu (grep checked).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/tower/lanai features (`openings`).
3. Materials/refinement: bands, panels, shutters/columns, steps, palette (`materials`).
5. Fix round (stage 5, awaiting independent re-judge): rebuilt at the documented 42×69 ft (12.8×21.0 m) L-plan inside the merged 865 m2 outline, on its NW portion at the 510 S Beretania place point; SE remainder of the outline treated as later annex fabric and not modelled (footprint still too-big, flagged; subdivision inferred, not footprint-verified). Far-left rooms now have three casement sets per floor; auditorium side has inset panels with ape reliefs and no windows; entrance panel given raised ape-leaf rows plus caduceus stem/snakes (Photo 3); railing given posts, top rail and leaf panels (Photo 4); rear casements reduced to six bays. Regression/detail: four office bays with casement pairs and reliefs preserved at correct spacing, hip roof/eaves and bronze spouts retained.

## Palette / heights

Eave 7.4 m, total 10.2 m. Wall [0.86, 0.8, 0.68, 1], roof [0.55, 0.3, 0.2, 1],
accent [0.35, 0.42, 0.38, 1], texture stucco.

## Gaps

Footprint length/area far exceeds nomination dimensions; bay rhythm stretched over whole outline. L-return inferred at NW end. Heights anchored to Overture height 9.27 m; tile colour assumed from ceramic-tile description (photos B/W).

## Judge review

Independent judge (independent judge, 2026-12-30 run-2252), did not sculpt. Mean 2.50, verdict HELD, footprint problem `too-big`. Largest discrepancy: Oversize merged footprint modelled whole: building is ~2.4x its documented 69 ft length, distorting massing, roof and bay rhythm. Full scores/fixes in JUDGE.md (local package).

Independent re-judge after stage-5 fix (rejudge-7): mean 3.40, verdict HELD, footprint problem `too-big`. Largest discrepancy: Footprint still the merged 865 m2 outline: the documented 42x69 ft L-plan is now modelled at correct scale inside it, but its NW-portion subdivision/placement is inferred, not footprint-verified. Full scores in JUDGE.md (local package).
