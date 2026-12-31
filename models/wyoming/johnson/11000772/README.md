---
nrhp_ref: '11000772'
name: Blue Gables Motel
state: wyoming
county: Johnson
city: Buffalo
address: 662 N. Main St.
gers_id: fdd31aac-a665-4cc7-94e1-be93589a470f
status: held
lon: -106.6992146875
lat: 44.35522245
eave_height_m: 2.7
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000772
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; complex: office modelled only; cabins/multi-unit buildings/residence/pool
    unmodelled'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.6992146875
  lat: 44.35522245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000009000000da35c6f3beac5ac01510a49c792d4640d9469792c0ac5ac0aacf7a9d792d4640a3a60293c0ac5ac02825a9f1772d4640610d6146c2ac5ac0bde47ff2772d4640610d6146c2ac5ac0c950ba99762d46400a78e3eebdac5ac03491e398762d4640401878eebdac5ac08dd6ac8e772d4640a49531f4beac5ac02296838f772d4640da35c6f3beac5ac01510a49c792d4640
  bbox:
  - -106.6993576
  - 44.3551818
  - -106.6990925
  - 44.3552739
publishable: false
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; complex: office modelled only; cabins/multi-unit buildings/residence/pool
  unmodelled'
---

# 11000772 - Blue Gables Motel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Section 7 read; Photos 1 (overview), 2 (office), 6-7 (cabins 5-9) viewed in Text PDF; Photos PDF is a 1.9 KB placeholder image, not digitized separately. Picturesque log motor court: nine 14x18 ft cabins, office cabin same size/design with north shed addition (log siding, high windows), rear board-and-batten addition, flat sheet-metal canopy on slender steel poles with porte-cochere, gabled internally lit sign with blue barge boards, flattened logs without chinking and extensions beyond notching, blue opening trim, brown ribbed metal roofs, pool south of office.

## Match decision

Top candidate fdd31aac-a665-4cc7-94e1-be93589a470f 'Blue Gables Motel & Coffee Bar' v2 accepted (score 50.0, 8.9 m, name-sim 0.76): the office complex on the Main St (east) side. COMPLEX: 13 contributing buildings; cabins 1-9 (separate 35.7 m2 footprints west/south), two 3-unit buildings and residence are NOT modelled in this script and need their own GERS links or a complex flag in the county index. footprintProblem: L-shaped outline (21.1x10.2 m, 134.5 m2) includes canopy/porte-cochere apron south+east of the cabin, so modelled canopy fills the south strip; cabin/addition split inside the north block estimated from Section 7 dimensions. Anchor unverified.

## Stages

1. Massing: office log cabin + steep gable, north shed addition, rear addition, flat canopy slab, sign pole. 2. Openings: east door/window, south picture window, high addition windows, service-window extension. 3. Materials/refinement: log-end corner extensions, blue barge boards/trim, canopy poles + coping, gabled sign panel, stoop. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Dark-brown stained logs, brown ribbed metal roof, blue barge/trim, pale sheet-metal canopy. Cabin eave 2.7 m, ridge 4.7 m, canopy 2.65 m, sign 6.2 m (photo proportion; Overture height 3.45 m).

## Gaps

- Rest of complex unmodelled (see match); pool not modelled; sign lettering not modelled as text; cabin/addition split estimated.
- Anchor unverified (footprint ring vertex-mean).

## Stage 5 fix round (pending re-judge)

Canopy shrunk from the full L-shaped apron slab to the documented narrow sheet-metal strip tucked under the eaves on the south side plus an east porte-cochere, on slender poles with blue coping; the log office cabin, steep gable, east door/flanking window and south picture window are readable again. Sign moved to its own tall pole east of the canopy: front-gabled internally-lit panel with blue roof/barge and lettering ticks, top 6.5 m. Blue barge boards on the road-facing gable rake made bold/stepped, flattened-log courses and corner extensions retained, blue trim line kept. North shed addition (log siding, high horizontal windows, service-window extension) and pale rear board-and-batten addition with battens differentiated from the cabin. Still COMPLEX-INCOMPLETE: office complex only; cabins 1-9, two 3-unit buildings, residence and pool are unmodelled and must be linked/flagged in the index, not presented as the whole property. Regression check: cabin massing/openings unchanged.

Candidate = stage 5 (`rounds/stage-5.gltf`, identical to `candidate.gltf`); render.png re-rendered from the nomination photo viewpoint. Awaiting independent re-judge; stage-3 HELD scores in JUDGE.md stand until then.

## Judge reviews

# Independent Judge — 11000772 Blue Gables Motel (stage 3)

Judge: independent, not sculptor, very critical. Evidence: nomination Section 7 + Photos 1-2 (overview/office) in NPS cache; stage-3 `render.png`. Triangulation/render artifacts not scored as geometry. Pass bar (SKILL.md): mean ≥3.5, no category <3, footprint ≥3.

| Category | Score /5 |
|---|---:|
| Massing/Roof | 2.0 |
| Openings/Bays | 2.0 |
| Features | 2.5 |
| Materials/Color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.4** |

Verdict: HELD

## Largest discrepancy
The canopy. Section 7/photos show a narrow flat sheet-metal canopy tucked under the office eaves on two sides, with a porte-cochère east and a separate tall sign pole east of it. The model is dominated by one enormous pale rectangular slab on poles that swallows the 14×18 ft log office cabin, its steep gable, door/window and picture window; the cabin reads as a dark roof mass behind a carport. The sign is a blank panel on a pole through the canopy, not the tall, separate, front-gabled internally-lit sign in the photos.

Identity flag: PARTIAL / AT RISK — office complex only. The listed property is a 13-building motor court (nine cabins, two 3-unit buildings, residence, pool); none is modelled or linked here, so as shipped this does not identify as Blue Gables Motel, only as an office under an oversized canopy. Blue barge boards — the identity feature — are barely visible.

## Fixes (numbered, in priority order)
1. Shrink/re-shape the canopy to the documented two-sided, eaves-tucked strip + east porte-cochère; do not fill the whole L-shaped footprint apron with slab.
2. Move the sign to its own tall pole east of the canopy, front-gabled panel with blue barge boards, legible at map scale (lettering ticks acceptable).
3. Make the office cabin readable: steep gable with blue rake boards on the road-facing gable end, flattened-log walls with corner extensions, east door + flanking window, south picture window — none hidden by canopy.
4. Differentiate north shed addition (log siding, high horizontal windows, service-window extension) and rear board-and-batten addition from the cabin mass; currently merged into one brown roof/wall mass.
5. Record/model or explicitly link the remaining complex (cabins 1–9, 3-unit buildings, residence, pool south of office) or flag complex-incomplete in index/README quality fields; do not present office-only as the whole property.
6. Re-render from the Photo 1/2 viewpoint (east/southeast) for re-judge.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged against nomination Section 7, README/JUDGE photo evidence (Photos 1-2 office/overview; Photos PDF placeholder), `render.png`, and `sculpt.py` (large roof/wall triangles are render triangulation, discounted; canopy slabs, sign panel/ticks, stepped blue barge blocks, log courses and battens are real geometry). Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 f48781d4...).

Identity flag: **complex-partial** — office complex only; nine cabins, two 3-unit buildings, residence and pool (13 contributing buildings) are unmodelled principal resources, anchor unverified, cabin/addition split estimated. This cannot pass merely because the office component improved.

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: mean 2.8 < 3.5, massing and footprint <3, and independently HELD on complex-partial identity. Ship with quality noted; iterate.

## Largest remaining discrepancy

Even shrunk, the canopy still dominates: south strip plus east porte-cochere form one large pale L-slab on poles that hides the 14x18 ft log office cabin, its door/flanking window and south picture window behind/under it, while the steep brown roof mass and merged additions loom behind. The separate sign is now tall and east of the canopy, but renders as a blank pale board with sparse blue ticks and a blue cap, not a legible front-gabled internally-lit Blue Gables sign; blue barge boards appear as chunky stepped blue blocks at the gable rake rather than boards. As a whole it still reads as a carport/sign in front of a brown roof, not the picturesque log motor court.

Stage-3 comparison / prior fixes: **improved, not regressed** (stage-3 mean 2.4 -> 2.8). Fix 1 (shrink canopy to eaves-tucked strip + porte-cochere) partly addressed in plan dimensions, not in visual dominance. Fix 2 (sign on own tall pole, front-gabled, blue barge, ticks) partly addressed: placement/height right, panel legibility/form wrong. Fix 3 (readable cabin, blue rake, log walls/corner extensions, east door/window, south picture window) partly addressed in code, still obscured in render. Fix 4 (differentiate north shed and rear board-and-batten additions) partly addressed: rear battens/pale addition visible left, north shed still merged into roof mass. Fix 5 (record/link remaining complex or flag incomplete) flagged in README only, not modelled/linked. Fix 6 (re-render Photo 1/2 viewpoint) not convincingly achieved; current view emphasises canopy top.

Regression/detail check: cabin openings remain regular, no overlapping windows; log courses/corner extensions retained. Silhouette/detail errors: stepped blue barge blocks, blank sign board, oversized canopy slab edge with blue coping stripe, no invented chimneys/dormers. Added complexity (battens, ticks, stepped barge) is evidenced in kind but mechanically chunky.

Concrete next fixes if HELD: (1) model/GERS-link cabins 1-9, 3-unit buildings, residence and pool or keep explicit complex-incomplete flag in index quality fields — no pass without this; (2) narrow/thin the canopy further, raise its visual transparency (slimmer edge, poles only where photographed) so cabin walls/openings are the hero; (3) rebuild sign as a smaller front-gabled panel with continuous blue barge trim and denser lettering relief, and replace stepped barge blocks with continuous rake boards; (4) separate addition roofs/walls by tone and setback, and re-render at street-level east/southeast Photo 1/2 viewpoint.
