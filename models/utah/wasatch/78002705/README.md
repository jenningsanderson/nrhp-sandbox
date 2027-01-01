---
nrhp_ref: 78002705
name: Crook, John, House
state: utah
county: wasatch
city: Heber City
address: 188 W. 3rd North
gers_id: 87e4263e-971f-4377-815e-f42c47b6bea4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.41663034999999
lat: 40.51190176666667
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002705
anchor:
  lon: -111.41663034999999
  lat: 40.51190176666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001b892bc2a8da5bc0a51bbc0a8441444098ef2ab5a8da5bc038b57dd9874144405b728170aada5bc085aee9e687414440380fcc76aada5bc08c5dec078641444079889004abda5bc0741b1e0c864144405525db0aabda5bc0dad2591c844144401b892bc2a8da5bc0a51bbc0a84414440
  bbox:
  - -111.4166896
  - 40.5118421
  - -111.4165471
  - 40.5119599
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002705 — Crook, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1866/1870 John Crook House: Gothic Revival brick cottage, three steeply-raked dormer gables with bargeboard like end gables, pendants at gable peaks, center gable pointed-arch door, Gothic hood moulds over door/windows, upper 6/6 and lower 2/2 windows, smooth ashlar quoins at four corners of original house, stone addition without quoins. Photos p.1 viewed (east side facing west). Section 7 read.

## Match decision

Top candidate score 39.7, margin 11.8, 134 m2, 0.3 m; size convergence. Confident.
Anchor = footprint ring vertex-mean (-111.41663034999999, 40.51190176666667),
never the NRHP point [-111.41669175899995, 40.511875254000074]. Footprint 133.6 m2,
dist 0.3 m, score 39.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 8.6 m. Eave 5.4/ridge 8.6 m steep Gothic cottage; Overture height 5.75 m corroborates wall height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Steepened/emphasised front cross gable with bargeboard, pendants and finial; Gothic hood moulds over front/south windows; quoin-less stone addition volume distinguished in trim/stone tone; dormer finials. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 78002705 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Three dormer gables and quoins present, but steep front gable, pendants, Gothic hood moulds and quoin-less stone addition do not read as in photo.
footprintProblem: none

Fix instructions: Steepen/emphasise front and dormer gables with pendants/bargeboard, Gothic hood moulds, distinguish stone addition material.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Dormer gables and front windows present, but steep front gable, pendants, Gothic hood moulds, quoins and stone addition are muted vs photo.
footprintProblem: none
Regression check: Windows regular; dormer/roof overlaps; no floating features; silhouette acceptable.
Justification: Brick palette correct, footprint confident; detail too weak to pass.
