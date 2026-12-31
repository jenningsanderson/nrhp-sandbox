---
nrhp_ref: '82002650'
name: Shelley-Tipton House
state: kansas
county: anderson
city: Garnett
address: 812 W. 4th St.
gers_id: 716dd33c-ff05-4c9f-ad1c-139ec1cb1bd6
overture_version: 1
status: finished
held_reason: null
lon: -95.25661107
lat: 38.28072667
eave_height_m: 6.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002650
sculpt: sculpt.py
anchor:
  lon: -95.25661107
  lat: 38.28072667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000094347f4c6bd057c07b794b83ec2343408e1887446bd057c050786407f023434040ee6cd96bd057c0a376bf0af0234340e1ce2ad86bd057c0f0f96184f02343402276018a6cd057c043f8bc87f02343408195438b6cd057c0cdf56c0cf02343408164952d6dd057c020f4c70ff023434093a174336dd057c00aec7b1eed23434087df4db76cd057c0e06cce1ced2343401c9f24b86cd057c0b735d88aec23434094347f4c6bd057c07b794b83ec234340
  bbox:
  - -95.2566651
  - 38.2806553
  - -95.2565471
  - 38.2807779
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002650 — Shelley-Tipton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
Two-story Italianate lap-sided house ~40 ft square, stone foundation, low hipped roof, central cupola with metal pyramid roof and louvered arched openings, three-bay north facade with projecting central bay/double doors, full-front porch with brackets, arched windows, east bay window, west chimney, rear porch. Outbuildings not modelled. Section 7 read, Photos viewed. Mapillary not used — NPS text/photos sufficient.

## Match decision
Chosen 716dd33c v1, score 58.8, dist 6.2 m, area 122.5 m2, name-sim 1.00 "Shelley-Tipton House", span 10.3x13.6 m, roof_shape hipped. Margin 25.8 over next candidate. Identity confidence high.
Anchor = footprint ring vertex-mean (-95.25661107, 38.28072667), never the NRHP point [-95.25647710999999, 38.280706991000045].

## Model / stages / palette / heights
1. Massing: footprint-rooted documented dimensions, roof form per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: foundation/cornice bands, porch/pavilion/cupola, chimneys, steps/rails as documented.
Heights eave 6.8 m / total 11.8 m from documented form and photo proportion (see sculpt.py).
Gaps/inference: unseen elevations follow documented rhythm; ornamental detail simplified; colors from nomination text (photos B/W).

## Judge reviews

# Judge — 82002650 Shelley-Tipton House

Independent judge (ks2), not the sculptor. Evidence: nomination Section 7 and Photos
(cache-ks2-5) vs render of candidate.gltf. Two-story Italianate lap-sided house about
40 ft square, low hipped roof, central cupola with metal pyramid roof and louvered arched
openings, three-bay north facade with projecting central bay and double doors, full-front
porch with brackets, arched windows, east bay window, west chimney, rear porch.

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: the projecting central bay lacks the pedimented gable treatment visible in the photo, and the cupola is broader and lower than the tall louvered cupola in the photograph.
footprintProblem: none

Critique: massing/roof 4 — square two-story block, low hip, central bay, cupola, east bay
and both porches read correctly. Openings/bays 3 — arched windows are regular on all
elevations and in the cupola; the east bay light sits approximately on the wall line
rather than clearly on the bay faces, and front lower openings are partly hidden by the
porch. Features 3 — porch columns, brackets, rails, steps, dentil cornice band and west
chimney are present; jigsaw porch ornament and hood moldings are simplified. Materials/
color 4 — cream lap siding, dark asphalt hip and darker cupola roof are appropriate.
Footprint fit 4 — named candidate, score 58.8, 6.2 m, 10.3x13.6 m span fits the documented
house plus porches.

Regression/detail check: arched openings are evenly spaced with no overlapping-window
regression; cupola (not a spire) and chimney silhouettes are correct in kind, no signage
expected, no dormers documented. Remaining central-bay pediment/cupola proportion issue
does not drop any category below the pass bar.
