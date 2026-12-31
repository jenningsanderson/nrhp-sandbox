---
nrhp_ref: 92001551
name: Church of the Crossroads
state: hawaii
county: Honolulu
city: Honolulu
address: "1212 University Ave."
gers_id: 7d50fdea-0364-4909-b7b2-bae6c00171e2
status: held
held_reason: "independent re-judge HELD mean 3.20; Only the sanctuary of the four-building courtyard complex is modelled \u2014 courtyard colonnade, classrooms and Administration Building remain outside the footprint/model."
footprint_problem: one-of-several
lon: -157.82163155
lat: 21.29383165
eave_height_m: 5.6
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001551
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: one-of-several
  held_reason: "independent re-judge HELD mean 3.20; Only the sanctuary of the four-building courtyard complex is modelled \u2014 courtyard colonnade, classrooms and Administration Building remain outside the footprint/model."
  review_status: "independent re-judge after stage-5 fix (rejudge-7.json); see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.82163155
  lat: 21.29383165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 (version 1)
  footprint_wkb_hex: 01030000000100000005000000ad97f0954aba63c0263acb2c424b3540aa2798d64bba63c0287a85aa3d4b354021753bfb4aba63c0650bf7802f4b3540d7193ad149ba63c0bc5ef5db324b3540ad97f0954aba63c0263acb2c424b3540
  bbox: [-157.8217576, 21.2936936, -157.8215109, 21.2939785]
publishable: false
---

# 92001551 - Church of the Crossroads

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD (independent re-judge after stage-5 fix, mean 3.20; see JUDGE.md), status held.70; see JUDGE.md), status held.

## Evidence

Four interconnected buildings around open grassy court, red-column hipped colonnade; sanctuary cruciform with Music Tower east side, lanai with three monkeypod doors, plastered concrete, light-green patterned block panels at corners/between doors/tower centre, clerestory jalousies alternating wood panels, three long jalousie windows each side, wood-shingle roofs; c.1937 classroom buildings and 1957 Administration Building. Photos viewed: courtyard to chapel/tower, courtyard SW, from University Ave. Nomination Text+Photos digitized, cache-first.

## Match decision

REASSIGNED. Top candidate 7fbca684 (score 90, point-in-footprint, 1731.8 m2) is named 'Our Redeemer Evangelical Lutheran Church' (1404 University Ave), a different church ~200 m north, rejected despite the score. Chosen 7d50fdea is named 'Church of the Crossroads' in Overture (religious, OSM, version 1), 449.3 m2 rectangle, at 1212 University Ave place coordinates 21.293929,-157.821626. Unnamed footprint f0afa0b3 north (1279 m2) may hold administration/classroom buildings; not modelled. GERS not used elsewhere in Honolulu (grep checked).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/tower/lanai features (`openings`).
3. Materials/refinement: bands, panels, shutters/columns, steps, palette (`materials`).
5. Fix round (stage 5, awaiting independent re-judge): palette inverted back to documentation — accent is now the light-green patterned concrete block (chapel corners, between doors, Music Tower centre panel with raised relief studs); red restricted to lanai/colonnade columns via the red-brown roof material; lanai deck and tower cap no longer red; side jalousies dark wood-toned (not red X-panels), clerestory jalousies alternate dark with pale wood panels, monkeypod doors wood-toned. Music Tower slimmed (6×5 m→3.4×3.6 m shaft) with open post-and-flat-slab cap per Photo 1; invented slit windows removed (one small opening under cap). Transept gable lowered/narrowed to clean the hip intersection. Courtyard, classrooms and Administration Building remain unmodelled and explicitly flagged (one-of-several).

## Palette / heights

Eave 5.6 m, total 14.5 m. Wall [0.88, 0.84, 0.74, 1],
roof [0.42, 0.25, 0.17, 1] (red-brown shingle/red columns), accent [0.52, 0.7, 0.52, 1] (light-green patterned block, stage 5), texture stucco.

## Gaps

Only the named sanctuary footprint modelled; courtyard, colonnade, classrooms, administration building omitted. Sanctuary internal cruciform/tower split inferred; heights estimated from photos; patterned-block green rendered as trim tone.

## Judge review

Independent judge (independent judge, 2026-12-30 run-2252), did not sculpt. Mean 2.70, verdict HELD, footprint problem `one-of-several`. Largest discrepancy: Only the sanctuary of a four-building courtyard complex is modelled, and red material overuse plus missing light-green patterned block invert the documented palette. Full scores/fixes in JUDGE.md (local package).

Independent re-judge after stage-5 fix (rejudge-7): mean 3.20, verdict HELD, footprint problem `one-of-several`. Largest discrepancy: Only the sanctuary of the four-building courtyard complex is modelled — courtyard colonnade, classrooms and Administration Building remain outside the footprint/model. Full scores in JUDGE.md (local package).
