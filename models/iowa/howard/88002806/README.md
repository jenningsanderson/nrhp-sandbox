---
nrhp_ref: '88002806'
name: Bohemian Savings Bank
state: iowa
county: Howard
city: Protivin
address: Main St.
gers_id: c2e327bc-8cdc-4418-a412-f9053a3e54b1
status: held
held_reason: "Independent re-judge stage 5 below bar: outline merges east later bank/addition (too-big); side sash present but sharded/slit-like, porch columns/balustrade and sign barely read"
footprint_problem: too-big
lon: -92.09045762
lat: 43.21810645
eave_height_m: 6.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002806
  nomination_digitized: digitized (judge fetched paced 2026-12-31)
quality:
  verdict: HELD
  mean_score: 2.80
  scores: {massing_roof: 4, openings_bays: 2, features: 3, materials_color: 3, footprint_fit: 2}
  footprint_problem: too-big
  held_reason: "Independent re-judge stage 5 below bar: outline merges east later bank/addition (too-big); side sash present but sharded/slit-like, porch columns/balustrade and sign barely read"
  review_status: "independent re-judge stage 5 2026-12-31 (Iowa W2-9, not sculptor); see JUDGE.md"
  evidence_gap: "Photo-reviewed: NPS Text+Photos digitized/viewed (front/side elevation, sign front). Rear porch undocumented in viewed photos."
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.09045762
  lat: 43.21810645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b0000003a8f2f46c90557c0106734a8ec9b45404ccc0e4cc90557c0aaf7af07ee9b45406e23545fcc0557c07a4501eced9b4540926f0047cc0557c012d5004ae89b4540ce48ced3ca0557c0cb0e9656e89b4540c227e7d5ca0557c0d6d0bcd2e89b45406f46cd57c90557c024ca28e0e89b45407562c55fc90557c0c91ccbbbea9b4540c935aa78c80557c09a982ec4ea9b454099b10d81c80557c04b23c1afec9b45403a8f2f46c90557c0106734a8ec9b4540
  bbox: [-92.0905989, 43.2180264, -92.0903608, 43.2182016]
publishable: false
---

# 88002806 - Bohemian Savings Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with evidence.
No generic generator, no photo textures. County index not edited by the
sculptor; coordinator folds status/GERS reassignment in. Status: **held** (independent re-judge stage 5, mean 2.80, HELD; see below).

## Evidence

1910 Classical Revival, 1-storey concrete block simulating stone, raised rusticated basement, balustraded front/rear porches with Roman Doric columns, cornices, crenellated parapets/finials W/N, large sash, 25x75 ft lot, community building south (nomination via NPS search index; pdfhost 503). Wikimedia photo viewed: south sign front, 4 tall west windows.

## Match decision

Index match c2e327bc kept; west strip 7.5x19.1 m matches lot width and is modelled, east arm is later bank/addition. footprintProblem: too-big. Anchor is the footprint ring vertex-mean
(-92.09045762, 43.21810645), embedded in
`sculpt.py` as FOOTPRINTS + WKB. Geometry from
`hidden_files/iowa-2026-12-31/overture-iowa-w123.json`.

## Stages

1 massing: basement + main floor + parapet/flat roof + porches. 2 openings: tall west/east sash, large front sash, doors, basement windows. 3 materials: ashlar concrete, sign panel, balustrades, crenellation/finials, steps; wall baseColorFactor written.

## Independent judge (2026-12-31, Iowa W2-9)

Mean 2.80 (massing 4, openings 2, features 3, materials 3, footprint 2), verdict **HELD**, status `held`, footprintProblem `too-big`. Full review in `JUDGE.md`. Photo-reviewed: NPS Text+Photos digitized/viewed (front/side elevation, sign front). Rear porch undocumented in viewed photos.

## Stage-5 fix (2026-12-31, held pending re-judge)

Regular tall sash retained/regularised with sculpt-centre correction (windows offset outward); porch Doric columns thickened to 3 per porch, balustrades completed front/rear/sides, sign panel lightened, parapet band thinned (cached NPS photo viewed). Candidate = stage 5. Wall `baseColorFactor` written (wall_color_from_stage=3); extras stage 5 / held-pending-re-judge; `rounds/stage-5.gltf` = `candidate.gltf`; `render.png` re-rendered. Prior judge scores/verdict above unchanged until independent re-judge.

## Independent re-judge — stage 5 (2026-12-31, Iowa W2-9)

Mean 2.80 (massing 4, openings 2, features 3, materials 3, footprint 2), verdict **HELD**, status `held`, footprintProblem `too-big`, publishable false. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 — not met. Full review in `JUDGE.md`. No sculpt edits by judge; county index not edited by judge (coordinator folds status/quality/footprint in).
