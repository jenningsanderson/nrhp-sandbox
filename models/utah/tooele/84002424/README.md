---
nrhp_ref: '84002424'
name: Sharp, John C., House
state: utah
county: tooele
city: Vernon
address: Off UT 36
gers_id: 6bc9de25-7a4e-47ba-a30b-6b294ebb9d20
overture_version: 2
status: held
lon: -112.4349858
lat: 40.0878426125
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002424
anchor:
  lon: -112.4349858
  lat: 40.0878426125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002ea23726d51b5cc0e12f1cbe3b0b444046e40522d51b5cc01b7edc23400b444003d8367bd61b5cc06e7c3727400b444098970d7cd61b5cc098e777503f0b44400331bf89d71b5cc0c26625523f0b444098f0958ad71b5cc081913c7c3e0b44403e8e8b0fd81b5cc01651137d3e0b4440fdcc0f12d81b5cc0882cd2c43b0b44402ea23726d51b5cc0e12f1cbe3b0b4440
  bbox:
  - -112.4350629
  - 40.0877607
  - -112.4348836
  - 40.0878953
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 84002424 — Sharp, John C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1888 two-story brick Italianate side-passage, truncated hip overhang brackets, raised sandstone foundation quoins, long rectangular three projecting bays facade/north/south, facade bay + porch truncated hips cast-iron balustrades, tent-roof three-part south bay chimney, long narrow hood-header windows, one-story rear extension + north addition. Photos viewed: west facade bay/porch, south tent bay.

## Match decision

Score 36.6 margin, 3.4m, 194.5m2; strong match.
Anchor = footprint ring vertex-mean (-112.4349858, 40.0878426125), never the NRHP point [-112.43485359399995, 40.08776887200003].
Footprint 194.5 m2, dist 3.4 m, score 36.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.6 m, total 8.8 m. Eave 6.6m, truncated hip 8.8 from photos; Overture ML 5.1 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Facade/north/south projecting bays rebuilt two-story with truncated-hip/tent roofs (not awning slabs), cast-iron balustrade rail, bracketed eaves, quoins, regular hood-header windows, brick tone.

## Judge reviews

# Independent judge — 84002424 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Italianate box/hip reads but three projecting bays become awning slabs, cast-iron balustrades/hood headers absent and brick reads beige.
footprintProblem: none

Fix instructions: Build facade/north/south projecting bays with truncated-hip/tent roofs, porch balustrades, bracketed eaves, quoins and regular hood-header windows; brick tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Italianate hip/brick read but three projecting bays/hood headers/balustrades weak
footprintProblem: none
Regression check / justification: Regression: bowtie windows, bay roofs overlap walls, no float. Features/openings below bar.
