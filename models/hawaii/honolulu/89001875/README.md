---
nrhp_ref: 89001875
name: Sacred Heart Church
state: hawaii
county: Honolulu
city: Honolulu
address: "1701 Wilder Ave."
gers_id: fffdb1d8-0675-45c7-8476-a1029003da23
status: finished
held_reason: null
footprint_problem: one-of-several
lon: -157.83103097999998
lat: 21.301589515
eave_height_m: 9.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001875
  materials_status: digitized-text+photos-viewed
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 4.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: one-of-several
  held_reason: null
  review_status: "independent re-judge after stage-5 fix (rejudge-7.json); see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.83103097999998
  lat: 21.301589515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 (version 2)
  footprint_wkb_hex: 01030000000100000015000000c860c5a996ba63c08f931d763a4d35400303ad6597ba63c051b17b3c3e4d3540d9b1118897ba63c058eab4c93c4d3540414063cb97ba63c00abdfe243e4d35404a9869fb97ba63c094c0e61c3c4d35402607a2dd97ba63c0c48c3a843b4d3540fc28345a98ba63c0e42d573f364d3540683b4b3598ba63c07f0cc281354d35402cf2eb8798ba63c0e6c93505324d354094f6065f98ba63c08eb27e33314d35400b6f206e98ba63c0c383c190304d3540dfe1766898ba63c0a03d4d1c2f4d3540be47a23c98ba63c0dcb75a272e4d35409791d50898ba63c0fa2c2a3d2e4d3540292ca7f397ba63c03b3025372f4d354080f3e2c497ba63c0f4273b472e4d3540be4a3e7697ba63c052802898314d35402a5d555197ba63c0c3dfe5d8304d35402abc15d396ba63c01ab7e22c364d3540c2b7fafb96ba63c073ce99fe364d3540c860c5a996ba63c08f931d763a4d3540
  bbox: [-157.8311195, 21.3014855, -157.8308915, 21.3017309]
publishable: true
---

# 89001875 - Sacred Heart Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict PASS (independent re-judge after stage-5 fix, mean 3.60; see JUDGE.md), status finished.60; see JUDGE.md), status finished.10; see JUDGE.md), status held.

## Evidence

1914 Late Gothic Revival, concrete block mimicking rusticated stone, cruciform plan, outset bell tower at right front junction of nave/transept with spire, Latin cross, flying buttresses, Gothic-arched stained glass with tracery in transept/front gables, octagonal apse with five Gothic windows, raised foundation, composition-shingle gable roof, louvered eave vents, flat-roofed entry porch with three Gothic arches, mock buttresses. Photos viewed: front looking S, rear looking N, interior, rectory. Nomination Text+Photos digitized, cache-first.

## Match decision

REASSIGNED. Top candidates at the NRHP point (Mamiya Science Center 3941 m2/12 m, Pauahi Hall, Montague Hall) are named Punahou School buildings, rejected; NRHP point is ~210 m north of the church. Chosen fffdb1d8 is named 'Sacred Heart Church' in Overture (religious, OSM, version 2), cruciform with apse, 369.9 m2, at 1701 Wilder Ave coordinates 21.30167,-157.83111. West footprint 4e4731a4 (religious) is presumably Bachelot Hall, not modelled. GERS not used elsewhere in Honolulu (grep checked).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/tower/lanai features (`openings`).
3. Materials/refinement: bands, panels, shutters/columns, steps, palette (`materials`).
5. Fix round (stage 5, awaiting independent re-judge): walls darkened to rusticated concrete-block tone; blue-grey accent restricted to stained glass — plinth, porch cap, tower band, buttress caps and eave vent band now roof/wall tones, porch/tower-entry arches dark voids, crosses concrete trim. Flying buttresses rebuilt as diagonal stepped struts from tower top corners to the spire shaft; spire slimmed (half-width 2.1→1.5 m); gothic-arched porch parapet added; apse given its five documented gothic windows (one per facet); tracery mullion bars on front/transept glass. Bachelot Hall and rectory remain unmodelled and explicitly flagged (one-of-several). Regression/detail: nave lancet rhythm unchanged, crosses retained in kind.

## Palette / heights

Eave 9.0 m, total 24.0 m. Wall [0.31, 0.27, 0.24, 1] (dark rusticated block, stage 5), roof [0.3, 0.28, 0.27, 1],
accent [0.55, 0.62, 0.7, 1] (stained glass only), texture ashlar.

## Gaps

Bachelot Hall (1923) and rectory (1927) not modelled. Tower placed NW side per photo 1 (looking S, tower right); heights estimated from photo; stained-glass colour generic blue-grey.

## Judge review

Independent judge (independent judge, 2026-12-30 run-2252), did not sculpt. Mean 3.10, verdict HELD, footprint problem `one-of-several`. Largest discrepancy: Blue-grey accent trim (plinth/porch cap/buttress caps/eave band) and too-pale walls contradict the dark rusticated-block church in the photos; hall and rectory of the complex are absent. Full scores/fixes in JUDGE.md (local package).

Independent re-judge after stage-5 fix (rejudge-7): mean 3.60, verdict PASS, footprint problem `one-of-several`. Largest discrepancy: Bachelot Hall (1923) and rectory (1927) of the complex remain unmodelled (explicitly flagged); the church itself now meets the bar. Full scores in JUDGE.md (local package).
