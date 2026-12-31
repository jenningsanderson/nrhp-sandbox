---
nrhp_ref: '82001862'
name: George Farmhouse
state: delaware
county: kent
city: Smyrna
address: E of Smyrna off DE 6
gers_id: 7c045d4c-5f19-433e-b93d-3551175b47f7
overture_version: 2
status: held
lon: -75.54915097777777
lat: 39.31133778888889
eave_height_m: 6.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001862
anchor:
  lon: -75.54915097777777
  lat: 39.31133778888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fe05274726e352c0cbc39d66dca74340f87365ab26e352c0c2e50c20d7a74340941051f124e352c01b8d32d1d6a7434035c3fccb24e352c085515ac9d8a74340dc076a4224e352c014de2fb0d8a743408ef7f42224e352c05bcc7454daa743409a71642f25e352c07e744584daa743408201840f25e352c06c5f402fdca74340fe05274726e352c0cbc39d66dca74340
  bbox:
  - -75.5492352
  - 39.3112432
  - -75.5490806
  - 39.3114136
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8cef21f3-8062-4999-8e89-2f3534248f0f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001862 — George Farmhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

George Farmhouse (Route 6, Smyrna vicinity). Evidence: NPS Text Sec.7 + Photos 1-6 viewed (south oblique, side porch detail, stair diamond light; barn NOT modelled). Ca.1915-20 Queen Anne remodelling of earlier 5-bay Delaware farmhouse facing south: 3-story offset hexagonal tent-roofed tower left front cantilevered over porch, flared eaves/base, mitred-arch upper windows, 1/1 2nd-story tower sash, stained glass square front/diamond side below tower, 2-story front-facing gable projection from middle bays, side gables/eave returns/interior end chimneys of older block, small rear kitchen wing standing-seam + cross-gable, running porch flush with older block on Ionic terra-cotta-capital columns, denticulated entablature, aluminium clapboard over weatherboard. MATCH REASSIGNED: top candidate 1dbf0da9 score 35.1 dist 4.9m area 582.6 is the barn (Photo 5, boundary links house+barn); chosen named candidate 7c045d4c 'George Farmhouse' score 25.0 dist 40.2m area 165.2 house - index chosen GERS needs correction. Frame u east, v north; front south v=-10.18. Anchor unverified.

Identity confidence: confident by exact name + house size/plan after rejecting barn top candidate; NRHP point sits nearer barn. Chosen GERS 7c045d4c-5f19-433e-b93d-3551175b47f7 v2,
score 25.0, dist 40.2 m, area 165.2 m2,
Overture height 4.254482269287109, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'George Farmhouse',
evidence ["name-sim 1.00 'George Farmhouse'"]. NRHP point [-75.54967706199994, 39.311426605000065] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54915097777777, 39.31133778888889), unverified.
No Mapillary used; NPS photos sufficient. Cache: cache-K5 (Text/Photos PDFs, extracted text, photo sheets).

Form modelled: Queen Anne towered farmhouse: hexagonal tent tower over wraparound porch, front gable projection, older 5-bay block, rear kitchen wing.
Footprint problem: stepped 165m2 outline; porch/tower/projection splits inferred within it.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 12.4 m. Main eave 6.2/ridge 8.8m, tower tent top 12.4m from Photo 2 proportions; Overture height 4.25m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

- stepped 165m2 outline; porch/tower/projection splits inferred within it.
- Anchor unverified; heights from photo proportions, not measured.
- Judge review pending (held).

## Stage 5 fix (2026-12-30)
Judge's largest discrepancy addressed: running porch is now continuous —
deck, lower railing panel, screened upper band, transom band and evenly
spaced columns (corners included) wrap the Queen Anne projection on the
front and both returns flush with the older block, continuing down the east
side with its own entablature. Related: invented finial removed (text says
lost), flared corbel table at the upper tower room and flared tent eaves
added, chimneys now dark/brick not wall-coloured, east ground floor windows
added behind the porch. Render checked: screened wraparound, tower flare and
finial-free silhouette legible, openings regular. Candidate copied to
`rounds/stage-5.gltf`; held status unchanged pending re-judge.

## Judge reviews

# Judge — 82001862 George Farmhouse (separate critical judge KJ11, did not sculpt)
Final scores: 3.5/3.0/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Running porch is reduced to sparse-column front and east strips with no screening/railing or continuous wraparound, against the photographed porch surrounding the Queen Anne section and squaring the plan.
footprintProblem: unsure-match

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Evidence: README+sculpt.py, cache-K5 nomination Text Sec.7 + Photos (south oblique viewed), fresh render of candidate.gltf via pipeline/render_gltf_png.py.
Justification: Massing/roof 3.5 — hexagonal tent-roofed tower at left front, front-facing gable projection, older side-gabled block with end chimneys and rear kitchen wing are the right Queen Anne composition, but tower sits as a plain prism without flared base/corbel table or flared tent eaves and a finial is restored although the text says it is lost. Openings/bays 3.0 — tower 1/1 and mitred-arch lights, front gable light and flanking older-block bays are present and regular, but the five-bay older facade is not legible, east ground floor is largely blank behind the porch strip, and the diamond stained-glass side light is approximated as a disc. Features 3.0 — porch columns/entablature band, chimneys, steps and kitchen cross-gable dormer present; Ionic terra-cotta capitals, denticulation, pressed-tin shingle, porch screening/railing and the west kitchen porch are absent/simplified. Materials/color 3.5 — pale narrow clapboard and dark roof match the aluminium-clad photo; chimneys are wall-coloured rather than brick. Footprint fit 3.0 — stepped 165.2 m2 outline contains the modelled splits only inferentially; porch/tower/projection divisions are inferred within it and the anchor is unverified. Regularity/regression: openings are regular, no irregular overlap; silhouette error is the invented finial and unflared tower.
Identity: confident as the house, not the barn — chosen GERS is exact-named 'George Farmhouse' at house scale after rejecting the nearer 582.6 m2 barn top candidate; NRHP point sits nearer the barn, so footprint identity remains flagged unsure-match despite confident building identity.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Continuous screened porch now wraps the plan but renders as a dark solid band in front of the columns, against the light screened porch with visible Ionic columns in Photo 2.
footprintProblem: unsure-match
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match); rendered and compared with cache-K5 text/Photos (south oblique, side-porch detail; barn excluded). Stage-5 fix addressed the prior largest discrepancy structurally: porch deck/railing/screen/transom/columns now wrap the Queen Anne projection front and both returns flush with the older block and continue down the east side; invented finial removed (text says lost), flared corbel table and flared tent eaves added, chimneys now dark/brick, east ground-floor windows added. Massing/roof 3.5 (hexagonal tent tower, front gable projection, older side-gabled block, rear kitchen wing), openings/bays 3.0 (regular and east side no longer blank, but five-bay older facade still not legible behind projection/porch and diamond stained-glass light still a disc approximation), features 3.5 (wraparound porch, flare, entablature; Ionic capitals/denticulation simplified and screen band too dark/solid), materials/color 3.5, footprint fit 3.0 (stepped 165.2 m2 outline, splits inferred, anchor unverified). Identity: confident as the house, not the barn — exact-named GERS at house scale after rejecting the nearer 582.6 m2 barn candidate; NRHP point nearer the barn keeps footprint flagged unsure-match. No irregular-window regression; finial silhouette error corrected.
