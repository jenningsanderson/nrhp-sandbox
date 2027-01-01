---
nrhp_ref: 85001137
name: Stewart, Charles B., Ranch House
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: 1bdfafae-4fd2-4781-84ed-11425e5eb80f
overture_version: 2
status: finished
held_reason: null
lon: -111.126200475
lat: 40.579974575
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001137
anchor:
  lon: -111.126200475
  lat: 40.579974575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b0986c9711c85bc016b36f383d4a44403185bd3f14c85bc09e769db23f4a44401926aebe15c85bc01110ddfd3b4a44406199c81613c85bc01e0c8684394a4440b0986c9711c85bc016b36f383d4a4440
  bbox:
  - -111.1263272
  - 40.5798803
  - -111.1260737
  - 40.5800689
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001137 — Stewart, Charles B., Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1918-19 Charles B. Stewart Ranch House: 50-foot-square one-story log house, concrete foundation, pyramid roof over central section surrounded on three sides by enclosed porches with gentler-pitched roof extensions, north/east porch sections screened, west/east sections enclosed as bedrooms/kitchen, whole pine logs lap-notched, rows of adjoining screened windows spanning porch sections. Photos p.1 viewed (northeast corner). Section 7 read.

## Match decision

Top candidate score 34.8, margin 34.8, 236 m2 vs 50 ft square = 232 m2 exact size convergence, 5.2 m. Confident.
Anchor = footprint ring vertex-mean (-111.126200475, 40.579974575),
never the NRHP point [-111.12620737799995, 40.57984774500005]. Footprint 235.8 m2,
dist 5.2 m, score 34.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.2 m, total 6.4 m. Eave 3.2/pyramid top 6.4 m one-story 50 ft square; Overture height 4.63 m roof mean.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Stepped central pyramid above gentler porch roof extensions on three sides; screened north/east sections differentiated with posts/glazing band from enclosed south/west solid sections. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001137 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: 50 ft square plan, pyramid roof and screened window rows read, but enclosed porches on three sides with gentler roof extensions are merged into one pyramid-to-wall volume.
footprintProblem: none

Fix instructions: Step central pyramid above lower porch roof extensions on three sides, differentiate screened vs enclosed porch sections.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Stepped central pyramid above gentler porch extensions on three sides and screened window rows read vs photo/Section 7.
footprintProblem: none
Regression check: Windows regular rows; no floating features; porch roof steps clean; silhouette correct.
Justification: Log-brown palette, 50 ft square footprint exact and confident; passes bar.
