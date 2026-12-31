---
nrhp_ref: '72000296'
name: Walker's Mill and Walker's Bank
state: delaware
county: new_castle
city: Wilmington
address: N of Wilmington on E bank of Brandywine Creek at Rising Sun Lane Bridge
gers_id: 8cb16613-3f9b-4410-b22c-bdcf8c583633
overture_version: 2
status: finished
lon: -75.5783761
lat: 39.770684010000004
eave_height_m: 8.6
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000296
anchor:
  lon: -75.5783761
  lat: 39.770684010000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a323b9fc07e552c0b3f391efade243404229b5720ae552c0fb07ecc5abe24340757d7ac704e552c014d7e7209ee243406a7c708802e552c090be49d3a0e243408173ebda03e552c0b85f9912a4e24340bd4cb96702e552c016629a8ea5e24340942f682101e552c01840f850a2e24340bf277bf0ffe452c0d61c2098a3e243400b8b40ab02e552c02631adf2a9e24340f7cec36405e552c0f89edb95a7e24340a323b9fc07e552c0b3f391efade24340
  bbox:
  - -75.5787627
  - 39.7704507
  - -75.5781213
  - 39.7709331
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000296 — Walker's Mill and Walker's Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + Photos viewed (mill south/west and north/west elevations; Walker's Bank separate, NOT modelled). Walker's Mill: large rectangular whitewash-stone building, two-and-a-half stories, T-shape, main masonry approx. 100 by 225 feet, handsome tower on south end (lower stone with pent eave, upper brick with bullseye windows in each side, cupola with curved arched head, railing, hipped roof and weathervane), half-lunettes flanking tower in south gable, wide lunette in north gable (originally three windows per floor), west/river elevation long series of equally spaced rectangular windows, large brick archway for race, numerous sheds on east side, stuccoed white c.1859. Walker's Bank (44x75 ft stone workers' housing) is a separate footprint east, flagged not modelled.

## Match decision

Top candidate chosen: name 'Walker's Mill', score 104.8, point-in-footprint, dist 0.0 m, area 1118.7 m2. Main mill u-16.9..-2.1, v-19.8..34.9 (14.8 x 54.7 m); east block u-2..14.3, v-18..8.8 is the east sheds (T-shape, total width 31.2 m approx. text 100 ft), modelled lower. Walker's Bank candidate e7d1628d (110.7 m, 277 m2) not modelled. Anchor unverified.
Chosen GERS 8cb16613-3f9b-4410-b22c-bdcf8c583633 v2, score 104.8, dist 0.0 m,
area 1118.7 m2, Overture height 5.5965166091918945, name "Walker's Mill",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.59 'Walker's Mill'"]. NRHP point [-75.57853331599995, 39.77064767300004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5783761, 39.770684010000004), unverified.
No Mapillary used; NPS nomination photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   pent eaves/cornices/chimneys/dormers as documented; lettering not modelled.

Heights: eave 8.6 m, total 17.5 m. Mill eave 8.6 m, ridge 12.6 m, tower to 15.2 m, cupola top 17.5 m (2.5 stories + tower, Photos; Overture height 5.60 m too low, not used). East sheds 4.8-6.2 m.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Complexes: only the matched building
is modelled; other contributing buildings are flagged above, not modelled.

## Uncertainties

Anchor unverified; footprint is Overture 2026-12-16.0 as matched. Heights
from photo proportions/storey counts where Overture height is absent or
implausible. Judge review pending (status held).

## Stage 5 fix (HELD rework)

Largest discrepancy fixed: the south tower is now slender (stone lower 4.2x4.2 m, narrower 3.4x3.4 m dark-brick upper stage with trim bullseyes on all four sides) rising from the south gable/roof, topped by an open arched cupola — platform, corner/mid posts, recessed bell core with arched heads, four-sided railing, entablature, overhanging hipped (pyramid) roof and weathervane to the stated 17.5 m — instead of a massive full-height block with a tiny pyramid cap. Related: east shed walls are whitewashed (not roof-dark), and the race archway moved to t=0.022 so it no longer overlaps the first river-elevation window bay; the regular 12-bay river series is unchanged. Footprint/GERS/anchor unchanged (text-vs-footprint length question left flagged, not modelled over). Render checked vs south/west photo: tower/cupola silhouette now matches the slender brick tower with open cupola.

## Judge reviews

# Judge review — 72000296 Walker's Mill and Walker's Bank (NJ5, separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.5/3.0/3.0 = 3.30
Verdict: HELD
Largest discrepancy: South tower is a massive full-height block with a tiny pyramid cap, not the slender brick tower with open arched cupola rising from the roof in the photos.
footprintProblem: too-small

Justification: Massing/roof 3.0 — long gabled mill, lower east sheds (T-plan) and south tower present, but tower bulk and the single shed block coarsen the silhouette. Openings/bays 3.5 — twelve-bay regular river-elevation series, north three-per-floor plus wide lunette, half-lunettes and bullseyes all documented and regular; race archway at t=0.035 overlaps the first river window bay. Features 3.5 — tower pent eave, cupola railing and weathervane attempted; cupola is a small pyramid, not the curved arched-head bell cupola. Materials/color 3.0 — whitewashed stone main block correct, but brick upper tower uses the same wall tone and east sheds are roof-dark on their walls. Footprint fit 3.0 — name/point-in-footprint identity is sound and Walker's Bank correctly excluded, but modelled plan (main 14.8 x 54.7 m, 31.2 m overall width) falls well short of the text's approx. 100 x 225 ft (30.5 x 68.6 m) main masonry, so length is under-modelled.
Identity confidence: high for the mill footprint (exact name, point-in, tower/lunette evidence); size reconciliation with text dimensions is the open issue, not identity.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4.0/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Modelled plan length (main 54.7 m) still falls well short of the nomination text's approx. 225 ft (68.6 m) main masonry, and the east sheds remain one coarse block.
footprintProblem: too-small
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match) and rendered. Stage-5 fix addressed the largest discrepancy: south tower is now slender stone lower with narrower dark-brick upper stage, bullseyes on all sides, and an open arched cupola (posts, recessed bell core, railing, entablature, overhanging hipped roof, weathervane to 17.5 m) instead of a massive block with tiny cap. Massing/roof 3.5 — long gabled whitewashed mill, lower east sheds/T-plan and slender tower silhouette match south/west photo; shed block and steep main roof coarsen it. Openings/bays 3.5 — regular 12-bay river series unchanged (no regression), north three-per-floor plus wide lunette, half-lunettes flanking tower; race archway moved clear of first river bay. Features 4.0 — pent eave, bullseyes, open cupola/railing/weathervane now present. Materials/color 3.5 — whitewashed stone, dark-brick upper tower distinct, east shed walls now whitewashed not roof-dark. Footprint fit 3.0 — identity sound but text-vs-footprint length shortfall left flagged, hence too-small. Identity confidence: high for the mill footprint (exact name 'Walker's Mill', point-in-footprint, tower/lunette evidence; Walker's Bank correctly excluded as separate footprint) — size reconciliation, not identity, is the open issue.
