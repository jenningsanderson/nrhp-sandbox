---
nrhp_ref: '78001271'
name: Thompson, Charles J., House
state: iowa
county: Winnebago
city: Forest City
address: 336 N. Clark St.
gers_id: 749b0bda-942a-47a9-b120-42ddfe8b5da5
status: finished
held_reason: null
footprint_problem: too-big
lon: -93.63858572
lat: 43.26624980
eave_height_m: 8.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001271
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "Giant pedimented portico is too narrow/low in render, with effectively two main columns and token fanlight, versus photographed pairs of fluted Corinthian columns carrying a full-height pediment over a symmetrical three-stage front. East rectangular bay + smaller polygonal bay and kitchen infill read muddled; dormers are sparse/token against two pedimented dormers each side."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.63858572
  lat: 43.26624980
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000004660ac6fe06857c0b3124e6617a2454051ddb7b5e06857c0560850f811a24540773870bddc6857c0567e198c11a24540361bd077dc6857c0b38817fa16a245404660ac6fe06857c0b3124e6617a24540
  bbox: [-93.6387152, 43.2661605, -93.6384563, 43.2663391]
publishable: true
---

# 78001271 - Thompson, Charles J., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429)
and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed)

- Section 7: 1900 Georgian Revival by Beauley & Peabody; rectangular, symmetrical front, tiled hipped roof with deck; east-side first-storey rectangular bay surmounted by much smaller polygonal bay, kitchen-pantry filling the angle; pedimented dormers two each side with corner pilasters; frame with narrow clapboards, fluted corner pilasters; front windows in three-stage composition with broad spandrel panels, entablatures and short pilasters; pedimented portico on pairs of fluted Corinthian columns, aedicular entrance with sidelights and six-light transom, small oval windows between paired entrance pilasters, fanlight in portico tympanum; roof-deck balustrade and entrance balcony lost; long one-storey 1950 addition west side.
- Photos 1-8 viewed: east front/portico, south side with bay, north side, west addition, entrance and dormer details.

## Match decision

Top candidate `749b0bda` accepted: point-in-footprint, score 90.0, 363.7 m2. **footprintProblem: skewed rectangle 21.0x19.7 m merging main block, east portico and 1950 west addition; main/portico/addition split estimated from photos, model axis-aligned inside the skewed outline. Front east to Clark St. Anchor unverified.**

## Stages

1. Massing: main block, tiled hip roof/deck, giant east portico, SE rectangular+polygonal bays, kitchen infill, west addition, pedimented dormers, chimneys.
2. Openings/features: symmetrical three-stage front windows with spandrels/entablatures, entrance/sidelights/transom/oval windows, tympanum fanlight, side/rear/addition windows.
3. Materials/refinement: plinth, main cornice, fluted corner and entrance pilasters; pale clapboard, tile-red roof. Candidate = stage 3, HELD.

## Palette / heights

Pale clapboard (nomination frame construction; secondary summaries say brick -- nomination/photos followed), white trim, tile-red hip roof. Eave 8.2 m, deck 11.1 m, chimneys 11.4 m; portico pediment 10.05 m, addition 5.0 m (photo proportion).

## Gaps

- Main/addition split inside merged skewed outline is photo-estimated.
- Lost roof-deck balustrade and entrance balcony not modelled, per nomination alterations.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held. Largest discrepancy: Giant pedimented portico is too narrow/low in render, with effectively two main columns and token fanlight, versus photographed pairs of fluted Corinthian columns carrying a full-height pediment over a symmetrical three-stage front. East rectangular bay + smaller polygonal bay and kitchen infill read muddled; dormers are sparse/token against two pedimented dormers each side. Fixes: Widen/raise portico to giant order with paired fluted columns, pediment fanlight, aedicular entrance/sidelights/transom and oval windows; clarify SE bay stack and kitchen infill; model two pedimented dormers per side with corner pilasters and three-stage spandrel/entablature front windows; keep lost deck balustrade/balcony absent. Regression/detail: Symmetrical front rhythm, hip-with-deck silhouette and pale clapboard/tile roof are correct; no invented tower. Detail errors are portico order/column pairing and dormer count, not window irregularity. Full review in `JUDGE.md`.

## Stage 5 fix (held pending re-judge)

Portico widened and raised to giant order: paired fluted columns (with capitals/bases) at each corner carrying a higher entablature and full pediment, enlarged tympanum fanlight, wider podium/steps; two enlarged pedimented dormers per side with corner pilasters (lost deck balustrade/balcony kept absent). SE bay stack and three-stage front retained (footprint_problem normalised merged -> too-big). Rebuilt `sculpt.py` (clean, no arguments) to `candidate.gltf`, saved as `rounds/stage-5.gltf`, and re-rendered `render.png`. Status remains **held** with the stage-3 judge scores above unchanged; this round addresses the judge's largest discrepancy and awaits independent re-judge (no new score claimed).

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **PASS**, mean 3.50 (massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: finished; publishable: true. Prior mean 3.20 (+0.30). Largest discrepancy: Borderline pass: stage-5 portico is now giant-order in render, with paired fluted columns at each corner, higher entablature/full pediment and enlarged tympanum fanlight matching photos 1/3; two pedimented dormers per side, symmetrical three-stage front, east bay stack, pale clapboard and tile hip/deck read clearly, and lost deck balustrade/balcony are correctly absent. Remaining limits are the photo-estimated main/portico/1950-addition split inside the merged skewed outline (footprint fit at gate minimum) and token spandrel/oval-window detail. Fixes: Optional: sharpen three-stage spandrel/entablature and oval windows, clarify SE rectangular/polygonal bay stack; verify split inside merged outline if a better footprint appears. Regression/detail: No regression: symmetrical front rhythm, hip-with-deck silhouette, dormer count and bay stack retained/improved; windows regular, no invented tower, lost features not reintroduced. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
