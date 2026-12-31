---
nrhp_ref: '86000387'
name: Meisch House
state: nebraska
county: dakota
city: South Sioux City
address: 213 Seventeenth St.
gers_id: 84698ccb-9a03-4833-8bff-20860ef5db68
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive/low-margin match, see README
lon: -96.4150798
lat: 42.473861175
eave_height_m: 4.3
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000387
sculpt: sculpt.py
anchor:
  lon: -96.4150798
  lat: 42.473861175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074aecd6b911a58c005c99640a53c45406f980dd78f1a58c0e781d94ea53c4540046fede98f1a58c0df0e1eb7a93c45400985ad7e911a58c0689604a8a93c454074aecd6b911a58c005c99640a53c4540
  bbox:
  - -96.4151303
  - 42.4737931
  - -96.4150293
  - 42.4739293
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; assumptive/low-margin match, see README
  sculptor_agent: 8f7d9644-1f9c-4599-9eb8-f3b908dd0a9e
  judge_agent: 0f4302f1-42c9-4618-b3d5-a6311682af88
  fix_agent: a2898091-4603-4475-b2e2-42f3322acf05
  rejudge_agent: 283667b5-eb97-420c-98e0-08333359f396
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000387 — Meisch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD stage-3 (2/3/2/3/2 = 2.4); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7/HABS description + Photo 1: square brick (painted light in photo), truncated hip, large dormers, Eastlake south porch, east bay, north addition. Porch/bay protrude beyond ML footprint per photo; footprint width narrower than nomination square - flagged.

## Match decision

Chosen GERS `84698ccb-9a03-4833-8bff-20860ef5db68` v4. score 34.7, dist 5.3m, area 118.6m2 chosen over nearer 49.1m2 candidate (score 35.5, dist 4.5m, 5.5x9.6m) explicitly rejected as too small for 38ft-square house+addition; chosen 8.3x15.1m depth matches house+north addition (~16.2m) though width under nomination 11.6m. Margin only 0.8: identity_held flag. Mapillary nearest pano 102m away, not used.
Anchor = footprint ring vertex-mean (-96.4150798, 42.473861175), never the NRHP point [-96.41519111199995, 42.47381216400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/entry/steps as documented; lettering not modelled.
4. Judge gate (HELD, 2/3/2/3/2 = 2.4): largest discrepancy — documented ~38 ft square
   (11.6x11.6 m) main house modelled as a narrow 8.3x11.1 m rectangle, losing the square/cubic
   massing and shrinking the dormers; footprintProblem: too-small.
5. Fix: rematch checked first — no square candidate exists (next candidate score 16.9, 23.1 m,
   15.7x20.2 m bbox), so the chosen GERS/anchor is retained and the model width-corrected to the
   documented dimensions, centred on the footprint anchor: 11.6x11.6 m main house + 9.75x4.6 m
   (32x15 ft) north addition. The ML footprint (8.3x15.1 m) remains too small for the documented
   house and is flagged as such; identity_held unchanged. Large two-window gabled dormers
   (south/east/west, gables approaching the 7.9 m ridge) replace the single-window dormers;
   east bay glazed on three faces with the occluded east wall window removed; rear east side
   porch and west exterior staircase (Section 7, Photos 1-3) added; corner/wall pilasters in
   brick relief; prominent invented ridge chimney replaced by a small finial/chimney.
   Regression vs stage-3 render: square massing and dormer scale restored, no occluded
   openings, window spacing regular, no undocumented features added.

Heights: eave 4.3/total 8.25m incl. small finial (ridge 7.9m, dormer gables 7.7m) from photo proportion; Overture height 4.18m approx eave only. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm. Mapillary not used for form (NPS text/photos sufficient; nearest pano 102 m away checked for Meisch identity, not usable).

## Judge reviews

# Judge — 86000387 Meisch House (independent judge, did not sculpt)

Evidence: nomination Section 7/HABS description + Photos 1/3 from cache-ne1-3;
candidate.gltf render (wall texture not shown by renderer, palette judged from sculpt.py).
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: the documented ~38 ft square (11.6x11.6 m) main house is modelled as a narrow 8.3x11.1 m rectangle on the chosen footprint, so the defining "square/cubic" massing is lost and the dormers shrink to small single-window dormers instead of the large two-window gabled dormers in the photos.
footprintProblem: too-small

Critique: Chosen footprint (8.3x15.1 m, score 34.7, margin only 0.8 over a rejected nearer
candidate, identity_held) matches house-plus-north-addition depth but is ~28% narrower than
the nomination square; that deficit propagates into the elongated plan, cramped two-bay
elevations and undersized dormers. South porch position, tall segmentally-arched windows,
two-bay rhythm, north addition with lower hip, and light painted-brick palette are correct
in intent. However the east bay window is a blank box with no windows (and the east wall
window behind it is swallowed by the bay), the rear east side porch and the documented west
exterior staircase are absent, brick pilasters/corbelling are reduced to corner trim boxes
and two bands, and dormer gables do not approach the ridge as in Photos 1/3. A rematch or
width correction against the nomination dimensions should precede any detail fix; do not
simply stretch openings onto this plan.

Regression/detail check: window spacing itself is regular, but one east opening is occluded
by the bay box (overlap defect); silhouette details checked — a prominent ridge chimney is
invented (not documented; photos show at most a small finial/chimney), dormers undersized,
no signage in evidence.

## Re-judge — stage-5 fix (independent judge, did not sculpt/fix)

Evidence: nomination Section 7/HABS description + Photos 1-3 from cache-ne1-3;
stage-5 and stage-3 renders compared (candidate.gltf = stage-5.gltf; palette
from sculpt.py).
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: the width-corrected 11.6 m square house now overhangs the chosen 8.3 m-wide ML footprint on both sides, so although the documented massing is restored, placement/identity on that footprint (margin only 0.8, identity_held) remains unproven and footprint fit stays below the pass bar.
footprintProblem: too-small

Critique: The stage-5 fix addresses the prior largest discrepancy in form — the
documented ~38 ft square (11.6x11.6 m) main house plus 32x15 ft north addition
replace the narrow 8.3x11.1 m rectangle, large two-window gabled dormers
(south/east/west, gables approaching the ridge) replace the single-window
dormers, the east bay is glazed on three faces with the occluded wall window
removed, and the rear east side porch, west exterior staircase, and brick-relief
pilasters are added. Still held: the model deliberately exceeds its footprint
(no square rematch candidate exists, per the fix report), so footprint fit is 2
and the pass bar (mean >=3.5, none <3, footprint >=3) is not met; Eastlake/lattice
porch work remains simplified posts/rail, corbelling is reduced to bands, the
north addition shares the painted-brick material rather than reading as embossed
tin siding, and west northern-bay entry at the stair is not modelled. Light
painted-brick palette and two-bay rhythm match Photos 1-3.

Regression/detail check vs stage-3: clear improvement in form, no detail
regression — square/cubic massing and dormer scale restored, no occluded or
overlapping openings, window spacing regular, added porch/stair/bay glazing are
all documented in Section 7/Photos 1-3 with no undocumented complexity. The one
trade-off is footprint fit: width correction improves fidelity to the nomination
while worsening fit to the ML footprint, which is flagged too-small rather than
hidden. Silhouette details checked: prominent invented ridge chimney replaced by
the small finial/chimney seen in Photos 2-3; dormers now approach the ridge; no
signage in evidence and none modelled.
