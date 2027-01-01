---
nrhp_ref: '15000721'
name: Bloomfield Public Library
state: iowa
county: Davis
city: Bloomfield
address: 107 N. Columbia
gers_id: c83f1b26-f885-494e-bd7a-ed717ef2f95d
status: held
held_reason: "East vestibule/steps, triple windows with herringbone panels, stacked limestone quoins, half-timbered gables with vergeboards legible in cherry-red brick. Held on fit: northern portion only of merged 33.1m outline, split estimated, anchor unverified."
footprint_problem: too-big
lon: -92.41666000
lat: 40.75240310
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000721
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "East vestibule/steps, triple windows with herringbone panels, stacked limestone quoins, half-timbered gables with vergeboards legible in cherry-red brick. Held on fit: northern portion only of merged 33.1m outline, split estimated, anchor unverified."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.41666000
  lat: 40.75240310
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000008093b76da91a57c0da2736d54960444092a2844fa91a57c03ac95697536044401333b1afab1a57c0dbc01da8536044400124e4cdab1a57c07b1ffde5496044408093b76da91a57c0da2736d549604440
publishable: false
---

# 15000721 - Bloomfield Public Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, no stage parameter). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos/drawings where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, stage-5 fix done, pending re-judge** (stage-3 judge scores in
front matter/JUDGE.md; no re-judge scores claimed).

## Evidence (nomination Section 7 read; photos/drawings viewed)

1913, Frank E. Wetherell; single-storey tapestry/cherry-red brick on high brick foundation, 57x35 ft, rectangular, side-gable entry, symmetrical east facade facing Columbia; entrance projects 8 ft as vestibule, stone steps, classical cornice on brackets, Tudor vergeboard/pendant and half-timbered gable; large triple window each side of entrance with multi-light top sash, limestone beltcourse as sill, herringbone brick panel below, three basement windows below each, limestone quoins at corners; north/south gable elevations with Tudor vergeboards/half-timbering, south 3 main windows, north 2, almost-square twin multi-light sash, segmental brick arches with stone keystone/corner blocks/sills; west rear 5 windows each level; red tile originally, now red asphalt shingles, exposed rafter ends; brick chimney on rear roof slope. Photos PDF not digitized; Wetherell elevation drawings in Text PDF viewed.

## Match decision / footprintProblem

Index GERS c83f1b26 point-in-footprint, but outline 12.8x33.1 m / 404.8 m2 vs documented 17.4x10.7 m: too-big, evidently merged with building to south (post office lot is south per nomination). Named candidate c4c0dc95 to south rejected as that southern building despite OSM name. Modelled northern 17.4 m portion centred near NRHP point; anchor is full-ring vertex-mean, unverified.

footprint_problem: **too-big**

## Stages

1. Massing: Northern documented 17.4x10.7m portion of merged footprint; 1 storey on high foundation, N-S gable ridge, east vestibule.
2. Openings/features: doors/windows/porches at nomination bay counts and photo rhythm, regular spacing.
3. Materials/refinement: foundation/beltcourse/cornice/brackets/chimneys/quoins as evidenced; palette below. Candidate was stage 3 at judge gate.
5. Judge fix (stage 5, HELD pending re-judge): east triple windows rebuilt as three lights with multi-light top sash, herringbone panel below each, half-timbered N/S gables with stepped Tudor vergeboards + apex pendants (also vestibule gable), limestone quoins shrunk from full-height piers to stacked beltcourse-to-ground blocks. Merged-footprint split still estimated/documented, not re-matched; footprint_problem too-big unchanged.

## Palette / heights

Wall [0.62, 0.36, 0.26, 1], roof [0.55, 0.22, 0.16, 1], accent [0.18, 0.22, 0.26, 1], texture brick.
Eave 5.4 m, total 8.4 m (documented dimensions where given, else photo proportion).

## Gaps

- Photos not digitized; heights from drawings/photo proportion in nomination; southern merged portion not modelled; NE accessibility ramp (1995, 'ill-designed') omitted; exact split line within merged footprint estimated.
- Stage-5 fix done per JUDGE.md; independent re-judge still owed, status held until then (footprint problem unchanged, publishable: false).

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `too-big`, publishable:
false.

East vestibule/steps, triple windows with herringbone panels, stacked limestone quoins, half-timbered gables with vergeboards legible in cherry-red brick. Held on fit: northern portion only of merged 33.1m outline, split estimated, anchor unverified.
