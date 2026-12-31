---
nrhp_ref: '75001904'
name: Frewen, Moreton, House
state: wyoming
county: Laramie
city: Cheyenne
address: 506 E. 23rd St.
gers_id: 925d9457-7e7a-44d9-abbb-b2b488ba8221
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: 'point-in-footprint conflict: NRHP point falls in unnamed rectangle
  c31ef381 east of the named house; named footprint 925d9457 used on name + size/plan
  convergence, anchor unverified'
footprint_evidence: candidate 925d9457 v2 named "Moreton Frewen House" (266.1 m2,
  score 42.2, dist 14.0m; name-sim 0.65 "Moreton Frewen House"); see Match decision
  below
lon: -104.8135467
lat: 41.141569
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001904.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001904.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001904
sculpt: sculpt.py
anchor:
  lon: -104.8135467
  lat: 41.141569
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000070000004c7d0f4d0f345ac007962364209244406fc61ffb0f345ac00c1f11532292444025f1a8e713345ac0d26ef4311f924440fcbc4e8f12345ac0c2572a5e1b9244402745d03d10345ac0aa6b48371d9244402d301ae810345ac0b5f9241c1f9244404c7d0f4d0f345ac00796236420924440
  bbox:
  - -104.8137149
  - 41.1414602
  - -104.8134339
  - 41.1416725
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001904 - Frewen, Moreton, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `rounds/stage-1..3.gltf` and `candidate.gltf` beside itself; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 and continuation sheet read, photo viewed (single 1974 view from south on 23rd Street looking northwest: sun porch on front replacing old open porch and west bay window, east bay surviving under east gable). Small one-story early-1880s brick house, walls over a foot thick, stuccoed about 1918-1920, original overall about 55 x 36 ft including full front porch extending a short distance down each side; two large bay windows on the front (south) and two on the west side, 12 ft ceilings, central hall to kitchen at rear; alterations: open porch replaced by multi-windowed sun porch from the southwest corner to beyond the front door enclosing the removed west front bay (French doors), west rear L filled by added bedroom/bath, house set deep in its lot with back against the alley. Lawn/tree are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[75001904] candidate 925d9457-7e7a-44d9-abbb-b2b488ba8221 v2 named "Moreton Frewen House" (14.0 m from NRHP point, name-sim 0.65, 266.1 m2, height 4.22 m), an L-plan whose main block + rear wing fit the documented 55 x 36 ft size and rear-kitchen/L description, is used. footprintProblem: `point-in-footprint conflict` -- the top-scoring candidate c31ef381-a845-4c71-bdad-2484d3e468c1 (unnamed, point-in-footprint, 191.2 m2, about 10 x 19 m rectangle east of the named house) is explicitly rejected on name + size/plan convergence (too narrow/long for 55 x 36 ft, no L); the named footprint is sculpted and the anchor is its ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: main block with twin front gables (west/east, per photo) and centre valley roof, rear northeast wing (kitchen/addition L), low sun porch across the front, surviving east front bay, chimneys. 2 Openings/features: sun-porch multi-window glazing and front door, east bay windows, west side bay windows and side windows, rear-wing and north windows, gable lights. 3 Materials: stucco base/eave bands, sun-porch band and piers, corner boards; cream stucco plain texture, dark shingle roof, dark green/brown accent. Render (SE, south front with sun porch and twin gables, matching the 1974 photo viewpoint) viewed: sun porch, twin gables and east bay read against the photo.

## Palette / heights

Cream stucco over brick walls (plain stucco texture carries the colour), dark shingle roof, dark accent glazing/door, pale trim. Heights: documented one story, 12 ft ceilings, about 55 x 36 ft original plan; eave 3.9 m and gable ridge 7.0 m estimated from the photo.

## Gaps / unmodelled complex members

Only the south front is photographed; west/rear elevations follow the Section 7 room/bay description and are labelled inferred in the script. Named-vs-point footprint conflict unresolved beyond the recorded rejection, see footprintProblem; interior leatherette wallpaper/fireplaces not modelled. No Mapillary used.

## Stage-5 fix (2026-12-31, pending re-judge)
Per JUDGE.md (2.80 HELD, footprintProblem unsure-match/point-in conflict -- unchanged, anchor unverified, identity not independently verified here): surviving east bay modelled projecting clear of the sun porch under the east gable with south/east windows; sun-porch glazing rebuilt to photo rhythm (wide west window, smaller opening, central door, east bay beyond); invented gable windows and unevidenced wing chimney removed; rear wing subordinated within the same named footprint (lower eave/ridge, fenestrated south/east/rear, no blank dominant end); walls lightened to cream stucco. FOOTPRINTS/anchor unchanged. `candidate.gltf` == `rounds/stage-5.gltf`; judged stage-1..3 not rewritten. Rendered south-front vs 1974 photo plus rear view and viewed.

## Judge reviews

# 75001904 Frewen, Moreton, House — Stage 3 Judge

Independent judge (not the sculptor), critical review per SKILL.md against cached nomination Section 7/photo, README and render.png. `candidate.gltf` verified identical to `rounds/stage-3.gltf` (md5 24bd88ede1cacd607414e34a1d093fc2).

Identity: provisional/reassigned-named — named 'Moreton Frewen House' footprint used on name + L-plan/size convergence, but NRHP point falls in an unnamed rectangle east of it; anchor unverified.
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 2.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.80** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean, openings and footprint fail. Ship with quality noted; iterate.

## Largest discrepancy
Identity/footprint trust combined with rear-wing dominance: the point-in unnamed rectangle was rejected for the named L 14 m away, so placement remains unverified; in the SE render that L's rear/NE wing reads as a long, near-blank eastward block with one window and a pale end wall, rivalling the main house and contradicting the compact one-storey ~55x36 ft house (incl. porch) in the single 1974 south photo. The surviving east bay under the east gable — a key photographed feature — is not legible, while the sun porch is a uniform dark multi-pane grid across the front (photo: wide west window, central door, smaller east openings, east bay beyond).

Other: twin front gables, centre valley, sun porch, door and chimneys are present, but gable windows are invented against the blank photographed gables, a second chimney/wing chimney is unevidenced in the photo, west/rear bays are inferred, and cream stucco over brick renders taupe-grey.

## Stage-5 fixes
1. Verify identity/placement independently (imagery/map/address corners): confirm named L vs point-in rectangle, porch/gable orientation and rear-wing extent; record evidence or rematch. Keep footprintProblem=unsure-match and anchor unverified until then.
2. Subordinate/shorten or correctly orient the rear wing per verified plan, add evidenced west/rear bay windows, and remove the blank dominant east wall/pale end.
3. Model surviving east front bay as a projecting bay with windows under the east gable; rebuild sun porch glazing to photo rhythm (wide west window, door, east openings), not a uniform grid.
4. Remove invented gable windows (or cite evidence), check chimney count/positions against Section 7/photo, lighten walls to cream stucco.
5. Re-render south-front 1974 viewpoint and a rear/west view for re-judge.

## Stage-5 re-judge (independent, 2026-12-31)
`candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 3d9fde8ff01bd6feb6c91a3175de1847). Render vs cached NPS single 1974 south photo + Section 7. footprintProblem: unsure-match (named-vs-point conflict, anchor unverified) — provisional component cannot pass footprint fit alone.

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean and footprint fail (was 2.80). Ship with quality noted; identity/placement still needs independent verification.

Largest discrepancy: unverified identity/placement plus rear wing still reading as a long eastward block with pale near-blank end rivalling the compact ~55x36 ft house, despite subordination/fenestration. South front improved (wide west sun-porch window, central door, projecting east bay under east gable, blank gables) but glazing is dark uniform slabs and walls render taupe-grey rather than cream stucco; twin gable roofs read steep/heavy vs photo.

Regression/detail: no regression vs stage 3 — invented gable windows and unevidenced wing chimney removed, uniform porch grid replaced by photo rhythm; no new unevidenced complexity.
