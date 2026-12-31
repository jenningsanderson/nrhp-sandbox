---
nrhp_ref: '99000224'
name: Davis-Adams House
state: arkansas
county: bradley
city: Warren
address: 509 N. Myrtle St.
gers_id: c5959ffd-3a6d-4d06-a723-19df01793d37
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.0639936
lat: 33.6189895
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000224
sculpt: sculpt.py
anchor:
  lon: -92.0639936
  lat: 33.6189895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000017ec2bb4180457c0bb5285f535cf4040ee5bad13170457c091d3d7f335cf4040d0fde60f170457c056aafa4b41cf4040e8dd5850180457c0ea69d14c41cf4040dcbc7152180457c0cf4e61003ccf4040e7c017cb190457c0f9cd0e023ccf404046e059cc190457c0a1d634ef38cf4040b8cce9b2180457c00d175eee38cf404017ec2bb4180457c0bb5285f535cf4040
  bbox:
  - -92.0640746
  - 33.618834
  - -92.0639076
  - 33.6191803
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000224 — Davis-Adams House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

c.1860 two-storey I-house / Plain Traditional, Folk Victorian 1890s facelift, weatherboard, brick piers/log sills, side-gabled asphalt roof (ex wood shingle), 6/1 windows two-storey section, 2/2 ell. Two-storey gabled front (south) portico return cornice centred between two 6/1 windows both storeys, four square columns capitals/bases + turned spindle pilasters/jigsawn brackets first, turned-spindle balustrade + four turned columns second, trefoils/saw-tooth trim, semicircular attic window in portico gable, French glass door + transom below, 5-panel second door + 3-pane sidelights. East/west near-identical: exterior brick chimneys centred between pairs of 6/1 both storeys, cornice returns gable ends, jigsawn eave dentils. Rear ell: side portico boxed eaves, infilled breezeway door + 8-pane sidelights, pairs of 2/2 + single, rear 2-beside-2 casement + louvered gable vent, L-shaped shed porch rear partly enclosed. Interior photo only viewed; exterior from text.

## Match decision

Chosen GERS c5959ffd-3a6d-4d06-a723-19df01793d37 v4, score 36.5, dist 3.5 m, area 378.7 m2, sources Microsoft ML Buildings. score 36.5, dist 3.5 m, margin 20.3 over 268.0 m2 neighbour east; 378.7 m2 ML outline elongated N-S (15.5x38.3 m bbox) - main block + rear ell merged, possibly vegetation. Identity moderate, footprint complex, flagged. Ell modelled on footprint's north-east strip although text places ell at west facade - discrepancy flagged for judge.
Anchor = footprint ring vertex-mean (-92.06399360, 33.61898950), never the NRHP point (-92.06387055499994, 33.61899611300004).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east v=north; main I-house x=-7.5..7.5 y=-7..3 side-gable ridge u, ell x=0.8..8 y=3..21 one storey gable, two-storey south portico centre, end chimneys stage 3.
Heights eave 6.8 m / total 9.0 m inferred from storeys/photo proportion (Overture height: 3.1437363624572754). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 99000224 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3.5/3.5/4/2 = 3.2
Verdict: HELD
Largest discrepancy: 18 m rear ell runs north-east from the footprint strip while the text places the ell at the west facade; ell length/orientation is footprint-driven, not evidence-driven
footprintProblem: merged

Two-storey I-house, centred two-storey gabled portico with four columns per storey, semicircular attic window, paired 6/1 windows and exterior end chimneys between window pairs match Section 7 (exterior photo not available; interior only). Ell side portico/breezeway, L-shaped shed porch and jigsawn detail are missing, and the elongated ML outline merges main block + ell/vegetation. Identity_held in README. Regression/detail: main-block windows regular and symmetrical as documented; portico silhouette correct.
