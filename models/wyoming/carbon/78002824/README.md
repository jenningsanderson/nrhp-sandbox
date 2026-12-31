---
nrhp_ref: '78002824'
name: Saratoga Masonic Hall
state: wyoming
county: Carbon
city: Saratoga
address: 1st and Main Sts.
gers_id: 1844b3eb-31f8-463c-ae2a-a06a188ebb57
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: 'nearest candidate 1844b3eb 17.1m, 842.7 m2 merged block bbox
  53.7x28.4 m vs documented 18.36x7.72 m (142 m2): footprint too-big/merged; hall
  modelled as documented-size western slice of merged footprint (u -30.3..-22.6, v
  -2.4..16.2 in anchor frame), north face aligned to footprint north edge; slice position
  inferred, unverified'
lon: -106.8072362
lat: 41.455483
eave_height_m: 8.2
total_height_m: 8.52
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002824.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002824.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002824
sculpt: sculpt.py
anchor:
  lon: -106.8072362
  lat: 41.455483
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000d0000001152b7b3afb35ac0fa0d130d52ba444041d653abafb35ac06e5166834cba444085950a2aaab35ac00e492d944cba44409dd7d825aab35ac06fb9fab149ba444015562aa8a8b35ac03f355eba49ba444015562aa8a8b35ac027d9ea724aba4440ff959526a5b35ac0f8544e7b4aba4440e753c72aa5b35ac085798f334dba4440745e6397a8b35ac0e481c8224dba44405c1c959ba8b35ac0bf4351a04fba4440dec66647aab35ac0bf4351a04fba4440c784984baab35ac09a05da1d52ba44401152b7b3afb35ac0fa0d130d52ba4440
  bbox:
  - -106.807599
  - 41.455374
  - -106.806955
  - 41.455631
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002824 - Saratoga Masonic Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 2.60, footprintProblem `too-big`), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed. Two-story red brick flat-roofed lodge hall 60 ft 3 in x 25 ft 4 in (18.36x7.72 m). North main face: 3 second-story windows separated by brick pilasters, corbelled arches, two rows brick corbels below cornice, first-story storefront windows in wood framework flanking recessed double-door entry, colored-glass transoms. East face: 4 second-story double-hung windows with segmental brick arches, single door at south end with Masonic emblem above, filled former opening. West face plain brick no openings; south rear stuccoed. Frame fire escape on north/west. Photo: north front; interior second floor.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[78002824] candidate 1844b3eb-31f8-463c-ae2a-a06a188ebb57 v2 (842.7 m2, score 22.9, dist 17.1 m, name None): nearest candidate 1844b3eb 17.1m, 842.7 m2 merged block bbox 53.7x28.4 m vs documented 18.36x7.72 m (142 m2): footprint too-big/merged; hall modelled as documented-size western slice of merged footprint (u -30.3..-22.6, v -2.4..16.2 in anchor frame), north face aligned to footprint north edge; slice position inferred, unverified. footprintProblem: `too-big`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

5 (judge fix): north/east upper windows rectangular with shallow segmental brick arch caps (pointed-arch profile removed); pilasters, two corbel rows, cornice and string band recoloured to brick (mat wall, subtle projection), cream kept to window sills; fire escape rebuilt at photo scale — timber platform across east half of north front on log poles with braces/rails and a full eastward stair with stringers, rail posts and handrail (floating treads deleted); storefronts in wood framework with boarded lower panels and colored-glass transom row; double door recessed deeper behind projecting jambs; south rear face stuccoed; roof slab thinned to a parapet cap. FOOTPRINTS/anchor and slice position unchanged — slice position within merged footprint still inferred/unverified (judge fix 5 not resolved from cache evidence; verify by imagery/address before any publishable claim).

1 documented-size western slice of merged footprint, flat parapet roof. 2 north 3 arched upper windows, storefronts, recessed double door, east 4 arched windows + south door/emblem disc, frame fire-escape platform/stair. 3 pilasters, corbel/string bands, transom band, brackets. Render viewed against the nomination photos; texture carries the wall colour.

## Palette / heights

Wall [0.52, 0.27, 0.21, 1] (brick texture carries wall colour), roof [0.3, 0.28, 0.27, 1], accent [0.17, 0.15, 0.14, 1]. Heights (stage 5): eave 8.2 m, total 8.52 m, estimated from nomination dimensions/photos where not documented.

## Gaps / unmodelled complex members

Slice position within merged footprint inferred from north/west edges and documented dimensions - unverified; east face may now be internal to merged block; west/south plain per text (no openings modelled); emblem abstracted as disc. No Mapillary needed; NPS photos were sufficient for form (identity caveats above are footprint/record issues, not form).

## Judge reviews

# Independent stage-3 judge — 78002824 Saratoga Masonic Hall

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`956839b35095a02829e43e928df8ccdb3137ef6879724bd1e2f2a82dace35b30`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/78002824.txt`
  (Text/Photos PDFs alongside): two-story red brick flat-roofed hall,
  60'3" x 25'4" (18.36 x 7.72 m). North face: 3 second-story rectangular
  windows separated by brick pilasters, corbelled brick arches, two rows of
  brick corbels below the cornice, first-story storefront windows in wood
  framework flanking a recessed double-door entry, colored-glass transoms.
  East face: 4 second-story double-hung windows with segmental brick
  arches, single door at south end with metal Masonic emblem above, filled
  former opening. West face plain brick, no openings; south rear stuccoed.
  Frame fire escape on north/west, supported by log poles.
- Nomination photos `78002824-sheet.jpg` (north front; second-floor
  interior): rectangular (not pointed) upper windows, brick pilasters and
  corbelling in brick, boarded storefront lower panels, and a large timber
  fire-escape platform occupying the east half of the north front with a
  full stair.
- `README.md`, `sculpt.py` (documented-size 7.7 x 18.6 m western slice of
  the merged footprint, flat roof slab, "arch" windows north/east,
  storefronts, recessed door, small platform + stair treads, cream
  pilasters/bands), and `render.png` viewed against the photo.

## Identity / footprint

Identity is plausible but the footprint is a merged block: nearest
candidate 17.1 m, 842.7 m2, bbox 53.7 x 28.4 m vs documented
18.36 x 7.72 m (142 m2). The hall is modelled as a documented-size western
slice with north face on the footprint's north edge; slice position is
inferred and unverified, and the east face may now be internal.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 2.5 |
| Features | 2.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.6** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Window and trim language is wrong: upper windows render as tall pointed
(Gothic) arches where the nomination and photo show rectangular windows
with segmental/corbelled brick arches, and the brick pilasters, corbels
and string bands render in cream trim, inventing a light-coloured
classical frame the brick hall does not have. The fire escape is a small
platform with detached floating stair treads against the east wall,
versus the photo's large log-pole timber platform and stair on the north
front.

## Fixes, in order

1. Make north/east upper windows rectangular with shallow segmental brick
   arch caps; remove the pointed-arch profile.
2. Recolour pilasters, corbel rows and bands to brick (subtle projection
   only); keep cream, if any, to window sills.
3. Rebuild the fire escape at photo scale: timber platform across the
   east half of the north front on log poles, full stair with stringers
   and rails; delete the floating treads.
4. Storefronts: wood framework with boarded lower panels and a
   colored-glass transom row; recess the double door further. Stucco the
   south rear face; thin the black roof slab to a parapet cap.
5. Footprint: verify the slice position within the merged footprint
   (imagery/address) before any publishable claim.

---

# Independent re-judge stage 5 — 78002824 Saratoga Masonic Hall

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (sha256
`a54beeabd5f1007a6c413da7316d623e77e3385348161007a4cbe6f8ecd133aa` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged.

## Evidence viewed

- Nomination text/photos from the shared Wyoming NPS cache
  (`78002824.txt`, `78002824-sheet.jpg`): two-story red brick flat-roofed
  hall, 60'3" x 25'4" (18.36 x 7.72 m); north face 3 second-story windows
  between brick pilasters with corbelled arches and two corbel rows below
  the cornice, storefronts in wood framework flanking recessed double
  door, colored-glass transoms; east 4 segmental-arch windows, south door
  with Masonic emblem; west plain, south stuccoed; large timber
  fire-escape platform on log poles across the east half of the north
  front with a full stair (north-front photo; interior not modelled).
- Stage-5 `README.md` and `render.png` against that photo: rectangular
  upper windows with shallow segmental brick caps (pointed arches gone),
  pilasters/corbels/bands recoloured to brick, storefronts with boarded
  lower panels and transom row, deeper recessed door, stuccoed south,
  thinned parapet cap, fire escape rebuilt at larger scale with platform,
  poles, braces, rails and a full stair.

## Identity / footprint

Identity plausible but footprint is a merged block: nearest candidate
17.1 m, 842.7 m2, bbox 53.7 x 28.4 m vs documented 18.36 x 7.72 m
(142 m2). The hall remains a documented-size western slice with its north
face on the footprint's north edge; slice position is still inferred and
unverified (stage-3 fix 5 unresolved from cache evidence), and the east
face may now be internal to the merged block.

footprintProblem: `too-big`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 2.5 |
| Materials/color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.90** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).
Improved from stage-3 mean 2.60; footprint fit and features hold it back.

## Largest discrepancy

The fire escape still does not match the photo: in the render the stair
descends away from the building on pale posts and reads detached, where
the photo shows a large timber platform occupying the east half of the
north front with the stair contained against it; platform scale/position
remain off. The dark roof cap also reads as a pitched slab from this
angle rather than a flat parapet, and brick corbelling is barely legible.

## Regression check

Stage 3 -> 5: accessor bbox widened (9.94 -> 12.7 m) from the rebuilt
fire-escape stair, height essentially unchanged (8.7 -> 8.61 m);
pointed-arch windows correctly became regular rectangles, cream trim
regression removed, no openings lost. No geometry regression beyond the
fire-escape placement noted above; the unverified slice position is
unchanged, not worsened.
