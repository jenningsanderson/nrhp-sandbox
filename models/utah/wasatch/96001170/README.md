---
nrhp_ref: 96001170
name: Clyde, James William, House
state: utah
county: wasatch
city: Heber City
address: 312 S. Main St.
gers_id: 0d548ee1-3c85-4a8f-91b4-be86b173c666
overture_version: 2
status: finished
held_reason: null
lon: -111.413938125
lat: 40.503303200000005
eave_height_m: 4.3
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001170
anchor:
  lon: -111.413938125
  lat: 40.503303200000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d2e693707cda5bc09a25016a6a4044406dab59677cda5bc0b61897056e404440e200fa7d7fda5bc045d37e106e4044402ade6d837fda5bc029e0e8746a404440d2e693707cda5bc09a25016a6a404440
  bbox:
  - -111.4140328
  - 40.5032475
  - -111.413843
  - 40.5033589
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 96001170 — Clyde, James William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1884 James William Clyde House: one-story red brick modified cross-wing, Victorian Eclectic, raised coursed ashlar red sandstone foundation with belt course, rear wooden additions c.1920s, east facade dominated by bay window on gable end with three bowed sashes, bracketed wooden cornice across gable and around brick portion, two windows on south wing, arched hood moldings, covered porch across north wing on two Doric + two engaged columns, sandstone steps, two entryways from porch with transoms. Photos p.1 viewed (east front). Section 7 read.

## Match decision

Point-in-footprint top candidate score 90.0, 194 m2, occupant name 'Northland Professional USA'; margin 58. Confident.
Anchor = footprint ring vertex-mean (-111.413938125, 40.503303200000005),
never the NRHP point [-111.41392388399998, 40.50332671100006]. Footprint 193.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Northland Professional USA'. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.3 m, total 7.2 m. Eave 4.3/ridge 7.2 m one-story cross-wing; Overture height 4.83 m corroborates.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Bowed three-sash bay glazing on curved chords, bracketed cornice around gable/brick portion, Doric porch columns with capitals plus engaged columns, raised ashlar foundation with belt course. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 96001170 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Modified cross-wing, east bay and north porch read, but bowed bay sashes, bracketed cornice, Doric/engaged columns and raised ashlar foundation/belt course are weak.
footprintProblem: none

Fix instructions: Bowed three-sash bay, bracketed cornice around gable/brick portion, Doric plus engaged porch columns, ashlar foundation with belt course.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Modified cross-wing, bowed three-sash east bay, north porch with columns and raised foundation read vs photo; bracketed cornice simplified.
footprintProblem: none
Regression check: Windows regular; bay chords clean, no overlaps/floating features; silhouette correct.
Justification: Red brick/white trim palette correct, footprint confident; passes bar.
