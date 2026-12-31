---
nrhp_ref: "84000201"
name: Dickey, C. W., House
state: hawaii
county: Honolulu
city: Honolulu
address: 3030 Kalakaua Ave.
gers_id: 3c7da0e2-d088-45e4-9321-ee062c46c6dc
status: held
held_reason: "independent re-judge HELD mean 2.80; roof slabs overwhelm facade; small score margin, wing identity inferred"
footprint_problem: unsure-match
lon: -157.81857603
lat: 21.258795040000003
eave_height_m: 2.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000201
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 3.0, materials_color: 2.5, footprint_fit: 3.0}
  footprint_problem: unsure-match
  held_reason: "independent re-judge HELD mean 2.80; roof slabs overwhelm facade; small score margin, wing identity inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.81857603
  lat: 21.258795040000003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000b0000003d4c56a031ba63c01e6beb4c4642354019fd0d7f32ba63c00d688e51434235409002fa3332ba63c0ecd1657b3e423540f806150b32ba63c0ec89ae0b3f423540662728ea31ba63c0c98bf1063d423540c3f352b131ba63c0daae2bc13d4235405ea10f9631ba63c03a47d38f3c4235401c565d2c31ba63c0e6142ef53d4235402bf86d8831ba63c05abd1ea743423540f94ecc7a31ba63c06c2810d1434235403d4c56a031ba63c01e6beb4c46423540
  bbox: [-157.8186641, 21.2587366, -157.8185026, 21.2588852]
publishable: false
---

# 84000201 - Dickey, C. W., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE,
held pending independent judge. No JUDGE.md (judge is a separate agent).

## Evidence

One-story board-and-batten cottage (1926), prominent double-pitched hipped (Dickey) roof, overhanging eaves, exposed rafters, main body three bays with centred entry and pairs of six-light casements either side, shed-roofed wing (pantry/maid/garage, garage later enclosed) on Diamond Head side, shed-roofed ventilator midway up front roof, roof extending over front stoop on brackets, rear lanai, L-shaped bedroom wing. Front photo viewed; B/W, colours assumed.

## Match decision

Top candidate 3c7da0e2 score 37.6, 2.4 m, 154 m2; margin over next candidates (34.6/32.8, neighbouring houses) is small, so flagged. Its L plan (main block + SE wing) and area match the documented cottage; nearest<=25 m convergence.

Footprint problem: small score margin over two neighbouring footprints; footprint split/identity of wing unverified.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

## Palette / heights

Eave 2.9 m, total 5.6 m. Wall [0.94, 0.92, 0.86, 1], roof [0.5, 0.44, 0.38, 1],
accent [0.25, 0.32, 0.28, 1], texture clapboard. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Which footprint lobe is the shed wing vs bedroom wing is inferred from plan; rear lanai screened opening approximated; colours assumed.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.60, verdict
HELD. Double-pitched Dickey hip rebuilt: flared lower tier (eave 2.5 m, overhang 1.05 m) with pitch break to steep upper tier on inset rect (ridge 5.6 m); exposed rafter-tail brackets under eaves; entry centred with paired six-light casements (fine muntins) either side; stoop roof extension on brackets; shed ventilator louvered and centred on front slope; board-and-batten battens on all elevations; rear lanai shed roof on posts with rail.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
