---
nrhp_ref: '77000545'
name: Ormsby-Kelly House
state: iowa
county: Palo Alto
city: Emmetsburg
address: 2403 W. 7th St.
gers_id: 98587d09-acaa-4d8d-bc90-e3658930e16a
status: held
held_reason: "Identity/orientation gate still unverified (assumptive-nearest; photo caption looking-northwest conflicts with front-taken-as-north) and footprint is main-block-only, with porch/solarium/kitchen/rear wings modelled beyond the outline. Candidate geometry now contains the deeper square-pier porch and flat-slab long-glazed solarium with stained-glass band, but the supplied render viewpoint hides the front composition, so that fix is not visually verified against photos 1/3 in render.png; rear/kitchen wings and chimneys read in render."
footprint_problem: too-small
lon: -94.68425548
lat: 43.11271415
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000545
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-small
  held_reason: "Front composition does not read as photographed: square-pier porch is barely visible in render and solarium is a small hipped block with small blue windows, not long rectangular glazing topped by square stained-glass panels beside the porch; east kitchen wing and 1890 rear wing protrude beyond a main-block-only outline. Photo caption 'looking north' also conflicts with README front-taken-as-north, so orientation/solarium-kitchen handedness needs verification. Identity is assumptive-nearest, unverified."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.68425548
  lat: 43.11271415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000009e1dbaeacbab57c03ae97de36b8e45404b5645b8c9ab57c00460f2f56b8e45403a306fc4c9ab57c0a92226f26e8e4540c19778f6cbab57c0dfabb1df6e8e45409e1dbaeacbab57c03ae97de36b8e4540
  bbox: [-94.6843239, 43.1126675, -94.684187, 43.1127608]
publishable: false
---

# 77000545 - Ormsby-Kelly House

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

- Section 7: 1876 two-storey vernacular Italianate, red brick stretcher bond, shallow hip roof, wide eaves above wide wood cornice; double-hung sash and front entrances with heavy stone drip moulding/keystones; exterior brick chimney west, two interior brick chimneys; square wood piers, one-storey almost flat-roofed front porch; rectangular main block, smaller screened porch west rear; original one-storey kitchen/servants' quarters east side with modern windows; 1890 two-storey rear wing at right angles conforming in brick/windows/cornice, and solarium right of front porch with long rectangular windows topped by square stained-glass panels.
- Photos 1-4 viewed: front elevation porch centre, solarium to its right, kitchen wing opposite; NW view. Mapillary: no coverage within 250 m.

## Match decision

Top candidate `98587d09` retained, not reassigned: 8.4 m from NRHP point, 110.4 m2 rectangle 11.1x10.3 m, in the house row; next candidates are neighbouring houses (20.8 m south across the street, 32 m east) with no name/address/size convergence to justify reassignment. **footprintProblem: outline captures the main block only -- porch, solarium, east kitchen wing, 1890 rear wing and screened porch are absent from the polygon and are modelled protruding beyond it from nomination/photos; identity is assumptive-nearest and unverified. Front taken as north (solarium west/right looking south, kitchen east, NRHP point in the street north-east of the outline). Anchor unverified.**

## Stages

1. Massing: main block on outline, shallow hip roof; rear wing, east kitchen wing, front porch on square piers, solarium, screened west-rear porch, chimneys.
2. Openings/features: arched/drip-moulded sash, front entrance, solarium long windows + stained-glass panels, kitchen modern windows, rear-wing windows, screens.
3. Materials/refinement: plinth, wide wood cornice + brackets, porch rail/frieze; red brick texture. Candidate = stage 3, HELD.

## Palette / heights

Red brick, pale stone/wood trim, dark shallow hip roof, blue-green solarium glass. Eave 7.4 m, ridge 9.6 m; porch/solarium ~3.8 m, kitchen 5.1 m, rear wing 8.8 m (photo proportion).

## Gaps

- Identity unverified (assumptive nearest); a named/address-verified footprint would supersede.
- Wing/porch/solarium extents beyond the outline are photo-estimated, not surveyed.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.00 (massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 2.5); footprint_problem: too-small; status: held. Largest discrepancy: Front composition does not read as photographed: square-pier porch is barely visible in render and solarium is a small hipped block with small blue windows, not long rectangular glazing topped by square stained-glass panels beside the porch; east kitchen wing and 1890 rear wing protrude beyond a main-block-only outline. Photo caption 'looking north' also conflicts with README front-taken-as-north, so orientation/solarium-kitchen handedness needs verification. Identity is assumptive-nearest, unverified. Fixes: Verify orientation/identity against address/site plan and caption; rebuild front porch on square piers with almost-flat roof, solarium long windows + stained-glass panel band, kitchen modern windows; rematch or record wings beyond outline; remove token roof chimney stub, keep documented west exterior + two interior chimneys. Regression/detail: Main-block hip, wide cornice and arched sash rhythm are regular; no invented dormers/tower. Detail failure is porch/solarium identity features and chimney stub, not bay irregularity. Full review in `JUDGE.md`.

## Stage 5 fix (held pending re-judge)

Front composition rebuilt to read as photographed: deeper almost-flat porch roof on stout square piers with capitals and frieze beam; solarium changed from a small hipped block to a flat-slab-roofed long glazed box with continuous glazing, long rectangular windows and an enlarged square stained-glass panel band above; interior chimneys rebuilt as full stacks rooted in the roof (no token stub), documented west exterior chimney kept. Orientation/handedness and assumptive identity remain unverified (footprint_problem: too-small, wings beyond main-block outline). Rebuilt `sculpt.py` (clean, no arguments) to `candidate.gltf`, saved as `rounds/stage-5.gltf`, and re-rendered `render.png`. Status remains **held** with the stage-3 judge scores above unchanged; this round addresses the judge's largest discrepancy and awaits independent re-judge (no new score claimed).

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.5); footprint_problem: too-small; status: held; publishable: false. Prior mean 3.00 (+0.10). Largest discrepancy: Identity/orientation gate still unverified (assumptive-nearest; photo caption looking-northwest conflicts with front-taken-as-north) and footprint is main-block-only, with porch/solarium/kitchen/rear wings modelled beyond the outline. Candidate geometry now contains the deeper square-pier porch and flat-slab long-glazed solarium with stained-glass band, but the supplied render viewpoint hides the front composition, so that fix is not visually verified against photos 1/3 in render.png; rear/kitchen wings and chimneys read in render. Fixes: Verify identity/orientation against address/site plan and caption; re-render from the photographed front (porch centre, solarium beside it) for visual confirmation; rematch or keep wings-beyond-outline recorded. Front fix alone cannot pass while fp/identity gates fail. Regression/detail: Main-block shallow hip, wide cornice, arched sash rhythm and full chimney stacks retained, token stub gone; no invented dormers/tower. Detail risk is unverified front handedness, not bay irregularity. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
