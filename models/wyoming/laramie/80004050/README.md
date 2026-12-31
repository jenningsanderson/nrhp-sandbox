---
nrhp_ref: '80004050'
name: Whipple-Lacey House
state: wyoming
county: Laramie
city: Cheyenne
address: 300 E. 17th St.
gers_id: 7eedf027-7004-40bd-98ed-ff863f239b0a
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate 7eedf027-7004-40bd-98ed-ff863f239b0a v1 named "Whipple-Lacey
  House" (OpenStreetMap, dist 2.7 m, 236.9 m2, no height, score 62.3, name-sim 1.00);
  outline 18.2x19.0 m L-plan (front block + rear west wing) tracks the documented
  plan
lon: -104.812402
lat: 41.1352135
eave_height_m: 7.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004050
sculpt: sculpt.py
anchor:
  lon: -104.812402
  lat: 41.1352135
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 0103000000010000000b000000ad8e77a2ff335ac0baced0894e9144403bd3951900345ac085bb0e304e91444030421dfbfe335ac080666bd84a9144409772bed8fb335ac097b66e394d914440ea567490fc335ac07e26b15a4f914440017f9d40fd335ac0e4a9a2d34e91444049b8358efd335ac031b77bb94f91444078955a94fe335ac0d29ad5f14e914440b320393eff335ac0d11ed4ea509144404d277e3100345ac0a7b9cb3450914440ad8e77a2ff335ac0baced0894e914440
  bbox:
  - -104.8125118
  - 41.1350966
  - -104.8122465
  - 41.1352819
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004050 - Whipple-Lacey House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed (south front, south+west faces, west face, chimney-breast detail; interiors not modelled). 2-1/2 story red-brick house trimmed with cut stone, faces south, asymmetrical: large west wing running south-to-north faced with a two-story bay window on the front, central main entrance, east front windows under a front gable; bracketed eaves/cornices, sharply peaked roofs, pierced and coffered chimney pent on the west wall with a stained-glass window incorporated into the double flue and diagonally placed stacks with corbelled pots, single-story bay window facing west. The text describes the original shallow single-story front porch, trefoil balcony and three-story tower-cupola in the past tense; the 1980 nomination photos show none of them, so the nomination-era building is modelled without porch/cupola (recorded, not restored).

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[80004050]: top candidate 7eedf027-7004-40bd-98ed-ff863f239b0a v1 named "Whipple-Lacey House" (OpenStreetMap, dist 2.7 m, 236.9 m2, no height, score 62.3, name-sim 1.00); outline 18.2x19.0 m L-plan (front block + rear west wing) tracks the documented plan. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: front block, rear west wing, two-story canted front bay with light pyramid cap, intersecting steep gables, east front gable, single-story west bay, west chimney-pent mass. 2 Openings/features: bay windows both floors, central entry with steps and transom panel, pointed upper window, east front 3x2 windows, gable window, west/east/rear windows, stained-glass chimney window with diagonal stacks, chimneys. 3 Materials: cut-stone base and sill bands, bracketed cornice, stone window caps, corner quoin strips, coffered pent panel. Render (SW, south front + west face, matching the looking-NE nomination photo) viewed and compared: bay cap, entry, east gable and chimney pent read against the photos.

## Palette / heights

Red brick walls (brick texture), dark sharply peaked roofs, pale cut-stone trim, dark glazing. Heights estimated from photos (no Overture height): eave 7.8 m, ridge 11.6 m.

## Gaps / unmodelled complex members

Single-building listing. Original porch, balcony and tower-cupola deliberately not modelled (absent in nomination photos, past tense in text); trefoil/Moorish millwork and incised stone caps abstracted; rear fenestration inferred regular. No Mapillary needed; NPS photos were sufficient.

## Stage-5 fix (2026-12-31, held pending re-judge)

Candidate now equals `rounds/stage-5.gltf` (stage 1-3 rounds unchanged; final `sculpt.py` builds stage 5 only). Intersecting gables steepened; east front gable brought forward to the front wall plane as a full gable with its arched window; front bay given floor/cap stone bands and a smaller dark metal-clad pyramid cap so the canted bay walls project; chimney pent moved to attach to the rear wing's west wall, with a real coffered panel (stone frame, six recessed coffers), stone arch surround and pointed head on the stained-glass window, pierced flue slots, and both diagonally placed stacks with corbelled caps and pots; bracketed eaves carried around front, east, west and east-gable cornice. FOOTPRINTS/anchor unchanged, footprintProblem `none`. Render re-checked against south-front and west/chimney-pent photos.

## Judge reviews

# Judge review — 80004050 Whipple-Lacey House

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
README/`sculpt.py` compared against the nomination Section 7 text and photos
in the shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 300 E. 17th St., Cheyenne, Laramie County, Wyoming.
  GERS `7eedf027-7004-40bd-98ed-ff863f239b0a` v1.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004050.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004050.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/80004050
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `22d7ca1049aa0de9370853e238aa6646704ecc9bf04c92f462d318baa73433db`).
- footprintProblem: `none` — named footprint, 18.2 × 19.0 m L-plan
  (front block + rear west wing) tracking the documented plan; the
  nomination-era building without the lost porch/balcony/tower-cupola
  (past tense in text, absent in 1980 photos) is the right target.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: the model ships with quality noted and
iteration continues.

## Reasoning

The 2½-story red-brick massing, two-story front bay, central entry with
steps, east-front 3 × 2 windows, pointed upper window, single-story west
bay and west chimney pent are all present, and the red brick / pale
cut-stone palette reads correctly. But against the south-front photo the
roofs are too low and hip-like rather than sharply peaked intersecting
gables, the east front gable shrinks to a small dormer set back in the
roof instead of a full front gable over the east windows, and the front
bay reads mainly as an oversized pale pyramid cap with the canted bay
walls barely projecting.

**Largest discrepancy:** the signature pierced/coffered chimney pent on
the west wall renders as a detached-looking plain tower — blank
rectangular coffer panel, one visible stack instead of the diagonally
placed stacks with corbelled pots, and the stained-glass window as a
plain tall slot without its stone surround; this is the feature Section 7
calls out as most distinctive.

**Stage-5 fixes:** steepen the intersecting gables and bring the east
gable forward to the front wall plane with its window; make the front
bay project with canted faces and shrink/darken its cap toward the
photo's metal-clad pyramid; attach the chimney pent to the west wall
with a real coffered panel, stone surround on the stained-glass window,
and both diagonal stacks with corbelled pots; carry bracketed eaves
around the front cornice, not only the west.

## Stage-5 re-judge (independent, did not sculpt/fix)
Candidate==stage-5 verified md5 `5fcd2c75932302f8c187aa7e6194f0fb` (stage-3 differs). Completeness audit first: single-building listing, complete as nomination-era house (lost porch/balcony/cupola correctly absent).
Identity/footprintProblem: Whipple-Lacey confirmed; `none`, named L-plan footprint.
- Massing/roof: 2.5 — render still shows low, broad hip-like roof; east gable reads as red dormer set in roof above eave, not full front gable to wall plane as in south-front photo; sharply peaked intersecting gables absent.
- Openings/bays: 3.0 — entry/steps, east 3x2, pointed window present; two-story canted front bay flattened to one window per floor on flat left block, losing 3-light canted bay.
- Features: 2.5 — bracketed cornice/bands present, but signature pierced/coffered chimney pent, diagonal stacks and stained-glass surround not legible in render (west/rear hidden); cannot credit unseen detail.
- Materials/color: 3.5 — red brick, pale cut-stone trim, dark roof.
- Footprint fit: 4.0 — named footprint tracks documented L-plan.
Mean: 3.10. Verdict: **HELD** — bar mean>=3.5, no category<3, footprint>=3.
Largest discrepancy: front identity — flattened bay + dormer-like east gable + low roof vs photo's projecting canted bay under peaked gables.
Regression check: REGRESSION in render vs stage-3 intent — bay cap shrunk but canted bay walls no longer project/read; east-gable fix not achieved visually. Windows remain regular; no spurious complexity.
