---
nrhp_ref: '85000053'
name: Matthews Hall
state: arizona
county: maricopa
city: Tempe
address: ASU Campus (Bldg. 172)
gers_id: f0d354c9-e69a-4a72-a91b-1054d8b26292
overture_version: 2
status: finished
held_reason: null
lon: -111.93612613
lat: 33.42011832
eave_height_m: 7.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000053
sculpt: sculpt.py
anchor:
  lon: -111.93612613
  lat: 33.42011832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b3fd75b8e7fb5bc0e39d8da6c4b5404014e17030e5fb5bc0e39d8da6c4b5404049810530e5fb5bc01172deffc7b54040e99d0ab8e7fb5bc0a631b500c8b54040e99d0ab8e7fb5bc05dc136e2c9b54040bd6e1118ebfb5bc05dc136e2c9b54040bd6e1118ebfb5bc046578e35c8b54040f7072527eefb5bc046578e35c8b54040f7072527eefb5bc08f9f32a3c4b5404017725b11ebfb5bc08f9f32a3c4b5404017725b11ebfb5bc0e4d1d73dc3b54040b3fd75b8e7fb5bc0e4d1d73dc3b54040b3fd75b8e7fb5bc0e39d8da6c4b54040
  bbox:
  - -111.9364107
  - 33.4200208
  - -111.9358635
  - 33.4202235
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 85000053 — Matthews Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf`, `stage-7.gltf` (= candidate, fix round 3).
Status held: awaiting independent re-judge of stage-7. No new judge scores claimed.

## Evidence

Matthews Hall symmetrical two-story elongated 135x40ft telescoping side wings projecting sleeping-porch bays, buff brick concrete foundation wood detailing, Prairie broad wood cornices/eaves Union Jack vents grouped double-hung windows steel lintels raised brick emphasis. NPS Text+Photos; front south.

## Match decision

Chosen GERS `f0d354c9-e69a-4a72-a91b-1054d8b26292` v2, score 59.5, dist 5.5 m,
area 799.3 m², sources ['OpenStreetMap', 'USGS Lidar']. Named Matthews Hall 59.5/5.5m/799m2; reject nearer McClintock Hall 36.4/3.6m wrong name/oversize. Footprint telescoping plan modelled centre+wings+bays.
Anchor = footprint ring vertex-mean (-111.93612613, 33.42011832), never the NRHP point [-111.93600948899996, 33.419971994000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): wings to documented 135x40ft, centre projection reduced, sleeping-porch bays hipped, grouped windows, vents in frieze clear of windows.
6. Fix round 2 (stage-6, addressing re-judge too-big centre): centre block depth shrunk from 17.0 m to documented 12.2 m (v -6.1..6.1, same depth as wings; overall main block 41x12.2 m = 135x40 ft), centre kept taller for the telescoping read. Sleeping-porch bays kept projecting south to v=-8.2 with hipped roofs and their window rhythm; centre front/rear openings regrouped as triplets symmetric about the centre door, wing triplet groups that fell inside the centre span removed, vents/band/steps moved to the new centre faces.

7. Fix round 3 (stage-7, addressing re-judge feature depth): Prairie cornices rebuilt as substantial stepped bead/frieze/crown slabs projecting 0.40 m (wings, per segment) / 0.44 m (centre) / 0.36 m (sleeping-porch bays), with bracket blocks on the frieze between vents. Union Jack vents rebuilt as legible framed panels (1.5 m wide, wood field in roof material — not accent-black — with proud trim frame, diagonal X bars and centre cross) on south, north and end friezes, clear of upper windows (wing/bay upper windows shortened to clear the cornice zone). Telescoping centre strengthened within total height 8.6 m: centre eave raised 7.0→7.3 m (ridge 8.6 m, wider hip overhang), wing roofs split at the centre wall and lowered to ridge 7.85 m so they no longer merge into one hip, raised-brick piers with trim capitals mark the centre junctions. Wall colour encoded via write_model(stage=7, texture_from_stage=7, wall_color_from_stage=7).

Palette WALL [0.72, 0.58, 0.42, 1] ROOF [0.42, 0.34, 0.26, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 7.3 m (centre; wings 6.6 m) / total 8.6 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85000053 Matthews Hall

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: centre block modelled over-deep (bbox about 48x22 m versus documented 135x40 ft) and sleeping-porch bays read as flat-roof boxes
footprintProblem: too-big

## Critique
Elongated buff-brick two-story mass, telescoping wings, south projecting bays, grouped-looking window rows, broad eave bands and steps are attempted. Windows are uniform rows rather than grouped double-hung units, Union Jack vents overlap the upper window row as token panels, and Prairie cornices are just bands. Named footprint identity is good but modelled plan is too big/deep.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Window rows regular but vent panels overlap upper windows - a detail regression; silhouette low hip correct, chimney present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: centre block still modelled over-deep (overall about 41x17 m versus documented 135x40 ft), so footprint fit remains too-big
footprintProblem: too-big

### Critique
Wings are now documented 135x40 ft in length/depth, sleeping-porch bays are hipped, windows are grouped triplets rather than uniform rows, and Union Jack vents sit in the frieze clear of windows; buff-brick palette and broad eave bands fit the Prairie School description. Centre projection still extends well beyond documented depth, centre/bay window rows are uniform, and cornices are only bands.

### Regression / detail check
Regression vs stage-3: plan/grouping/vents improved, no vent-window overlap regression; openings regular, low-hip silhouette correct, chimney present. Too-big centre keeps it held.

## Re-judge round 2 (stage-6, separate from all prior sculptors/judges/fixers)

Evidence: cache-az8-7 nomination text/photos, stage-6 candidate.gltf (= rounds/stage-6.gltf, hash-verified) render vs stage-5 render, README palette, sculpt.py dimensions/openings. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity cap retained as before (named footprint, nearer wrong-name candidate rejected).

Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Prairie broad wooden cornices and Union Jack vents remain thin bands and token dark panels, and the telescoping centre barely reads under the merged low hip roofs
footprintProblem: none

### Critique
The too-big centre is fixed: main block is now the documented 135x40 ft (41x12.2 m, centre v -6.1..6.1, same depth as wings; overall bbox depth 14.84 m only from the documented projecting sleeping-porch bays and eaves, down from 18.43 m at stage-5). Centre front/rear openings are regrouped as triplets symmetric about the centre door, wing groups inside the centre span are gone, and vents/bands/steps sit on the new centre faces. Buff-brick palette, grouped double-hung rhythm, hipped sleeping-porch bays and low-hip silhouette fit the nomination/photo. What keeps it below the bar is feature depth, unchanged by this round: cornices are flat trim bands with no broad wooden projection, Union Jack vents are plain dark slots in the frieze, and the taller centre is largely swallowed by the continuous hip roof.

### Regression / detail check
Regression vs stage-5: plan depth and centre grouping improved, no opening irregularity introduced; triplets regular on both elevations, vents clear of upper windows, chimney/steps present, no dormers/signage expected. Footprint problem resolved (none), but features below the level needed for the mean keeps it held.

## Re-judge round 3 (stage-7, separate from all prior sculptors/judges/fixers)

Evidence: cache-az8-7 nomination text (135x40 ft, telescoping wings, projecting sleeping-porch bays, buff brick, Prairie broad wooden cornices/eaves, Union Jack vents, grouped double-hung windows) and photo (looking north-northeast: broad light cornice band with dark vent panels in the frieze, grouped windows in projecting bays), stage-7 candidate (= rounds/stage-7.gltf, hash-verified identical to candidate.gltf) front-elevation render vs stage-6, sculpt.py dimensions/features, README palette. Note: pipeline/render_gltf_png.py timed out on this model, so front elevations were rendered directly from the glTF geometry for both stages. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: low hip roofs (especially the raised centre hip) read more prominently than the photo's near-flat broad-eave silhouette, and the sleeping-porch bays merge into the wing faces in elevation
footprintProblem: none

### Critique
The stage-6 largest discrepancy is addressed: cornices are now substantial stepped bead/frieze/crown slabs projecting 0.40 m (wings) / 0.44 m (centre) / 0.36 m (bays) with bracket blocks between vents, Union Jack vents are legible framed panels with diagonal X bars and centre cross on a wood field (not token dark slots) on south, north and end friezes, and the telescoping centre now steps clear — centre eave 7.3 m / ridge 8.6 m against split wing roofs at ridge 7.85 m, with raised-brick piers at the junctions. Plan is unchanged from stage-6 (documented 41x12.2 m main block; stage-7 bbox 41.8x15.14 m includes only cornice/eave projection and the documented projecting bays). Buff-brick wall colour is now encoded in the glTF material, grouped triplet double-hung rhythm is regular and symmetric about the centre door, and vents sit clear of the shortened upper windows. Remaining weaknesses are roof prominence versus the photo and window triplets reading as tall dark panels rather than individual double-hung units — real, but no category falls below the bar.

### Regression / detail check
Regression vs stage-6: feature depth and centre/wing step improved with no opening irregularity introduced; upper wing/bay windows shortened to clear the cornice zone, vents clear of windows on all faces, chimney/steps present, no dormers/signage expected, no complexity added without evidence (brackets/piers/X-bars all serve the documented Prairie cornice and Union Jack vents). Footprint problem remains none.
