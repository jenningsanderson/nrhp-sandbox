---
nrhp_ref: 71000862
name: St. George Tabernacle
state: utah
county: washington
city: St. George
address: Jct. of Tabernacle and Main Sts.
gers_id: 1bb10e8f-30cf-47c7-bc06-5a960eb687e4
overture_version: 3
status: finished
identity_held: false
lon: -113.58378437500001
lat: 37.10782715
eave_height_m: 9.5
total_height_m: 42.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000862
anchor:
  lon: -113.58378437500001
  lat: 37.10782715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000038e2242859655cc0ad799ff4cf8d4240709a3e3b60655cc0d1217024d08d4240e712584a60655cc04565c39aca8d4240e4fad23659655cc021bdf26aca8d424038e2242859655cc0ad799ff4cf8d4240
  bbox:
  - -113.5840021
  - 37.1077398
  - -113.5835667
  - 37.1079145
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 71000862 — St. George Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Red sandstone tabernacle 106x56 ft, 40 ft to square incl. 9-ft basement, tower at east end of gabled roof with clock rising 140 ft, main entrance east, tall arched side windows, 29-ft ceilings/gallery inside; photo p.1 viewed from southeast: slender clock tower + tall spire dominating, buttressed corners, arched windows between piers.

## Match decision

Candidate 1bb10e8f named 'St. George Tabernacle', score 51.0, 14.0 m, 716 m2 trace incl. tower/steps, margin 33.9; documented 32.3x17.1 m hall + east tower modelled within trace.
Anchor = footprint ring vertex-mean (-113.58378437500001, 37.10782715), never the NRHP point
[-113.58357051099995, 37.10803574600004]. Footprint 716.4 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name St. George Tabernacle. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 9.5 m, total 42.7 m. Eave 9.5/ridge 14.5 m; tower+spire 42.7 m = documented 140 ft, full scale.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.30)

Slender white spire (trim pyramid, narrower) over white clock stage with
larger clock discs on four faces, hall eave raised 9.5->11.0 m (40 ft to
square incl. basement), taller arched side windows, stepped side/corner
buttresses full scale. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Clock tower spire is a fat dark pyramid in roof material, where photo p.1 shows a slender white spire over a white clock stage; hall eave also reads low vs documented 40 ft to square, and corner buttresses are weak.
footprintProblem: none
Regression check: Tall arched side windows in regular rhythm between piers, gable roof correct, clock faces present but tiny/dark, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named footprint 716 m2 incl. tower/steps contains documented 32.3x17.1 m hall + east tower; red sandstone ok, white spire palette absent. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Corner buttresses still weak and clock faces small vs photo p.1; hall eave low relative to tower.
footprintProblem: none
Regression check: Stage 5 vs 3: fat dark spire replaced by slender cream spire over cream clock stage; tall arched side windows regular between piers, no floating features.
Justification: Named 716 m2 trace incl. tower/steps contains documented hall+tower; red sandstone/cream spire palette correct. Meets pass bar.
