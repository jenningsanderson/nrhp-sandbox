---
nrhp_ref: '98001536'
name: Casper Federal Building
state: wyoming
county: Natrona
city: Casper
address: 111 S. Wolcott St.
gers_id: 88750eb2-8a4d-4e2b-b61b-a0cc3476e6a8
status: finished
footprint_problem: too-big
lon: -106.3233857
lat: 42.8497543
eave_height_m: 14.6
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001536
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3233857
  lat: 42.8497543
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000d6390664af945ac0dff53efacb6c4540b57e445db5945ac027bca9edcb6c45409d256d4fb5945ac0346d5a84bd6c4540bee02e56af945ac0eca6ef90bd6c4540d6390664af945ac0dff53efacb6c4540
  bbox:
  - -106.3235696
  - 42.8495336
  - -106.3232017
  - 42.8499749
publishable: true
held_reason: null
---

# 98001536 - Casper Federal Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NW view (west front + north side), matching nomination corner photos) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched sequentially (paced) to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, exterior photos viewed. 1932 Classical Revival three-story rectangle 158x87 ft (48.2x26.5 m), slate hip roof, red pressed brick + Wyoming sandstone, raised sandstone-veneer basement. West facade five bays: projecting sandstone frontispiece, three tall semicircular entrance arches with keystones/recessed glazed double doors/transoms/medallions, raised platform, lettering cornice, four two-story engaged pilasters supporting dentilled entablature + pediment, 8/8 windows between; flanking bays 4 windows/story, quoined projecting end bays 1/story, first-story 10/10 with arched transoms, upper 8/8 flat-arched, basement windows in wells. North/south: quoined outer bays, centre 5 upper / 4 + arched entrance first (south ramp, north stairs), belt course/cornice/frieze, north dormer. East rear: quoined 3-story end bays, 2-story inside bays/light wells, taller central 2-story bay, mezzanine windows, blind arch, 1-story loading dock. Photos viewed: west front, NW corner, frontispiece, north, east rear/dock, south (1998).

## Match decision / footprintProblem evidence

Top candidate accepted: Overture-named "Ewing T. Kerr Federal Building", point-in-footprint at 111 S. Wolcott, length 48.8 m vs documented 158 ft (48.2 m) exact, but solid rectangle 29.9 m wide vs documented 87 ft (26.5 m) -- platform/loading dock merged in and rear light wells not cut. Main block modelled at documented width inside footprint. footprintProblem: too-big (single value). Anchor unverified.

## Stages

1 Massing: main block at documented width, slate hip roof, frontispiece, rear central bay + loading dock. 2 Openings: 3-arch arcade+doors, pilaster-bay windows, west flanking/end bays all stories + basement, north/south centre+end bays and entrances, east rear end/inside/centre windows, dock doors, north dormer. 3 Materials: sandstone basement, belt course, frieze/cornice, quoin stacks, pilasters, entablature+dentils, pediment, lettering panel (unlettered), medallions, platform. Render viewed against nomination photos: massing, bay rhythm and signature features read correctly at stage 3.

## Palette / heights

Red pressed brick, pale Wyoming sandstone trim, dark sash, blue-grey slate hip roof. Heights photo-estimated: cornice 14.6 m, hip ridge 17.6 m, pediment 16.3 m.

## Gaps / unmodelled complex members

Lettering, keystone/patterned-panel carving and gauged-brick lintels not modelled; rear light wells not cut (solid footprint); south ramp approximated by entrance only; flagpole omitted. No Mapillary needed.

## Judge reviews

# Judge review — 98001536 Casper Federal Building (Natrona County, WY)

Independent judge (did not sculpt), 2026-12-30, stage 3. Evidence: README
Section 7 summary + nomination photo list (west front, NW corner,
frontispiece, north, east rear/dock, south, 1998), `render.png` (NW view),
`sculpt.py` palette/geometry. Cream wall wash in render is a render
artifact; glTF wall factor [0.36,0.19,0.15] red pressed brick scored as such.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
candidate.gltf == rounds/stage-3.gltf verified (sha256 6b0df919…, cmp identical).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

Verdict: **PASS** (mean 3.50 >= 3.5 exactly, no category < 3, footprint 3.0 >= 3).

Identity: confirmed — Overture-named "Ewing T. Kerr Federal Building",
point-in-footprint at 111 S. Wolcott, length 48.8 m vs documented 158 ft
(48.2 m). Anchor unverified only.
footprintProblem: `too-big` (single value; solid rectangle 29.9 m wide vs
documented 87 ft / 26.5 m — platform/loading dock merged in, rear light
wells not cut; main block correctly modelled at documented width inside it).

## Largest discrepancy

The slate hip roof reads as a near-flat dark slab in the NW render — ridge
height (17.6 m vs 14.6 m cornice) is in the geometry but the hip planes,
eaves and north dormer barely register, weakening the Classical Revival
silhouette; frontispiece pilasters/entablature are present but low-contrast,
lettering panel unlettered, keystones/patterned panels absent.

## Regression / detail check

Stage 1->2->3: main block at documented width, hip roof, frontispiece, rear
centre bay + dock retained; stage 2 adds 3-arch arcade, full bay rhythm all
elevations, basement windows; stage 3 adds sandstone basement, belt course,
frieze/cornice, quoins, pilasters, dentils, pediment, platform. No
regression; regular windows stay regular, quoin stacks slightly mechanical
but documented. Rear light wells remain uncut (footprint limitation, noted).

## Specific fixes (optional polish; not required for pass)

1. Steepen/contrast hip roof planes and eave shadow; enlarge north dormer.
2. Raise pilaster/entablature contrast against brick; add keystones.
3. Cut rear light wells if footprint is ever split/corrected.
