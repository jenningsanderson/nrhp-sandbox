---
nrhp_ref: 97000217
name: Piper's Opera House
state: nevada
county: storey
city: Virginia City
address: 1, 3, and 5 N. B St.
gers_id: c2954d54-383c-43ca-a0d1-788bbb862553
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.650416675
lat: 39.31109255
eave_height_m: 7.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000217
sculpt: sculpt.py
anchor:
  lon: -119.650416675
  lat: 39.31109255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000396ee7b19ce95dc097299c93cda74340c2e160ca9be95dc094731882d2a74340d6d46828a4e95dc0e61d4c2fd6a7434017c15a10a5e95dc0e8d3cf40d1a74340396ee7b19ce95dc097299c93cda74340
  bbox:
  - -119.6506997
  - 39.3109612
  - -119.6501337
  - 39.3112239
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000217 — Piper's Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: footprint larger than 50x125ft text rectangle; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1885 opera house incorporating 1862 two-story arched masonry office, rectangular 50x125ft staggered three-story into slope, stone foundation masonry facade wood side/rear clipped gable roof, primary B St facade six-part arched masonry arcade + wood addition cast-iron pilasters Egyptian Revival lotus capitals wood arch north end, second story six masonry arched 4/4 windows divided transoms, wood addition two rectangular windows bracketed lintels, third level rear three windows signage below clipped gable, shiplap sides board-batten rear, three 6/6 second-level side windows fire doors, originally buff/white later gray/white red doors. Photo 1 viewed.

## Match decision

Chosen GERS `c2954d54-383c-43ca-a0d1-788bbb862553` v4, score 114.3, dist 0.0 m,
area 795.8 m², sources OpenStreetMap, Microsoft ML Buildings. score114.3 name-sim0.97 point-in-footprint; 17.3x45.7m vs text 15.2x38.1m - footprint includes full complex/slope extent, model rooted to footprint, proportions flagged. Same GERS rejected for Piper-Beebe 93000684.
Anchor = footprint ring vertex-mean (-119.650416675, 39.31109255), never the NRHP point
(-119.65043339799996, 39.311106067000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.3×45.7 m block on footprint axes
   (u at -106.0°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 11.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): auditorium recolored from dark red-brown accent to gray/buff shiplap (trim) with dark glass, clipped gable built (full slopes between clip lines, sloped clip ends), plan shrunk 17.3x45.7 m -> 15.4x38.6 m toward the nomination 50x125 ft rectangle anchored at the B-St front line (oversize footprint documented as complex/slope extent), side windows/fire doors respaced on the auditorium depth only, front-block shed replaced by low roof/cornice cap, signage board in trim below the clipped gable, pilaster capitals and north-end wood arch/windows added. Regression vs stage 3: six-bay arcade/upper rhythm remains regular, no signage lettering or unevidenced ornament invented.

## Judge reviews

# Judge review — 97000217 Piper's Opera House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Auditorium block is dark red-brown (accent material) instead of weathered gray/buff shiplap, the clipped gable is a plain gable, and the 17.3x45.7 m model follows an oversize 795.8 m2 footprint vs the nomination's 50x125 ft (15.2x38.1 m) rectangle.
footprintProblem: too-big

## Assessment
Six-part arched arcade with pilasters and six arched upper windows on the masonry front are correct in count, but side windows are spread along the full oversize depth, the front-block shed roof and red signage board misread Photo 1, and Egyptian Revival capitals/wood arch are absent.

## Regression / detail checks
Window regularity: front six-bay rhythm regular; side windows misplaced by oversize depth. Silhouette: no clipped gable, signage board present but wrong color/placement emphasis.

## Fix instructions
Recolor auditorium to gray/buff shiplap (not accent red), clip the gable, shrink/reconcile plan toward 50x125 ft or document complex extent, fix side-window spacing and front roof.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Third-level front facade has no three windows above the 1862 block/signage as Section 7 and Photo 1 document, side fire doors are doubled (two per side vs one centred steel door per side), and rear windows are invented; plan is now the nomination 50x125 ft rectangle inside an oversize 795.8 m2 complex footprint.
footprintProblem: too-big

Assessment: Six-part arched arcade with pilasters/flared capitals and six arched upper windows, north-end wood arch with two rectangular windows, three second-level side windows respaced on the auditorium depth, clipped gable, low front-block roof/cornice cap and signage board below the clip match Section 7/Photo 1 in count and placement. Auditorium is now pale buff/cream rather than dark red-brown, but it is plain trim material, not gray shiplap texture, and arcade doors are dark rather than New England barn red; signage lettering absent.
Regression/detail check vs stage-3: six-bay arcade/upper rhythm remains regular, red auditorium and plain gable removed without irregular openings; clipped-gable silhouette now present, no unevidenced ornament except a rear chimney and the rear windows noted above.
