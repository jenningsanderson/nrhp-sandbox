---
nrhp_ref: '82000227'
name: Neal, Halbert F. and Grace, House
state: idaho
county: ada
city: Meridian
address: 101 W. Pine St.
gers_id: bda20a00-ef45-4dc6-a0c1-4ed606c19b4e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.39389299999999
lat: 43.611735
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000227
sculpt: sculpt.py
anchor:
  lon: -116.39389299999999
  lat: 43.611735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000909f8d5c37195dc027a5a0db4bce454039f06ab933195dc027a5a0db4bce454039f06ab933195dc0672c9ace4ece4540909f8d5c37195dc0672c9ace4ece4540909f8d5c37195dc027a5a0db4bce4540
  bbox:
  - -116.394004
  - 43.61169
  - -116.393782
  - 43.61178
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000227 — Neal, Halbert F. and Grace, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story rectangular building of cast stone or concrete blocks ... up to the eaves line with shaped shingle work covering the upper wall surfaces" "corner turret in semi-octagonal mode capped by a hipped roof" "front-facing wall dormer with a hipped roof and a triplet" porch around turret corner; 1923 two-story gabled rear addition. Photo view from northeast.

## Match decision

Chosen bda20a00 v2 dist12.6 area178m2 17.9x10.0m west of NRHP point, consistent with 101 W. Pine west of Meridian Road and NE turret corner; similar 210e8226 east alternative rejected on address side, hence unsure-match.
Anchor = footprint ring vertex-mean (-116.39389299999999, 43.611735), never the NRHP point
(-116.39362611199999, 43.611765508000076).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 6.4 m / total 10.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.66, 0.58, 0.48, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear addition and garage simplified; turret is round not semi-octagonal in plan detail.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.60 HELD, cap unsure-match): shingled upper story and gables changed from dark roof material to wall material with shingle-course bands and a lighter roof tone; turret rebuilt as an 8-segment (semi-octagonal read) volume with flared 8-segment hip cap and diagonal windows; front fenestration de-regularised. Match uncertainty unchanged. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000227 Neal, Halbert F. and Grace, House (stage-3)
Scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Match remains unsure (chosen outline west of NRHP point vs similar east alternative), and shingled upper walls/dormer render dark while turret is full-height ashlar.
footprintProblem: unsure-match
Evidence: NPS/photo: two-story cast-stone to eaves, shaped-shingle upper walls, semi-octagonal corner turret with flared hip cap, front wall dormer with triplet, porch around turret corner, 1923 rear addition. Render has round turret/cone, wrap porch and triplet, but upper story is dark roof material, turret material/plan wrong, front fenestration regularised. Cap: unsure-match. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Semi-octagonal corner turret renders as a round cone-capped tower and the hipped front wall dormer shrinks to a small roof dormer
footprintProblem: unsure-match
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.65,0.57,0.47]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Two-story rectangular block, corner turret, corner porch and rear addition are present and the triplet dormer lights read. Upper shaped-shingle walls render in the same cast-stone texture as the lower ashlar, the porch does not wrap the turret convincingly, and the unsure match caps footprint fit at 2.
