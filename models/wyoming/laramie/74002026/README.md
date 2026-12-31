---
nrhp_ref: '74002026'
name: St. Mary's Catholic Cathedral
state: wyoming
county: Laramie
city: Cheyenne
address: 2107 Capitol Ave.
gers_id: c0b7fe96-b585-47e9-94d1-8ea2eef6f288
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged/oversize east footprint (1962 addition merged with rectory/garage-side
  structures); cathedral + simplified low east addition modelled inside it, merged
  remainder unmodelled
footprint_evidence: candidate c0b7fe96 v2 named "Cathedral of Saint Mary" (1806.6
  m2, score 90.0, point-in-footprint; dist 0.0m); see Match decision below
lon: -104.817812
lat: 41.1376785
eave_height_m: 11.0
total_height_m: 32.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002026
sculpt: sculpt.py
anchor:
  lon: -104.817812
  lat: 41.1376785
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000011000000b4e32b265b345ac055a69883a091444076a565a45e345ac00971e5ec9d914440187552045d345ac0e7acaaf298914440d7b672405c345ac07c24ca83999144408f6335a75c345ac0168733bf9a91444031ac87d459345ac003fc64d69c914440d84c199359345ac00f20e80d9c914440870442a154345ac00eccc0b79f914440ab819ce653345ac0f7a9cf7a9d914440a7576f7951345ac0268458479f914440895869f750345ac0684b0cb89d914440de488f954e345ac0c6a9317c9f914440d6f2148351345ac009f02774a8914440b2ce424c53345ac0bc581822a7914440acf7657a53345ac0691206afa7914440e3f1fe895b345ac08acdc7b5a1914440b4e32b265b345ac055a69883a0914440
  bbox:
  - -104.8182765
  - 41.1374801
  - -104.8172964
  - 41.1379533
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002026 - St. Mary's Catholic Cathedral

Bespoke sculpting script `sculpt.py` (no arguments, writes `rounds/stage-1..3.gltf` and `candidate.gltf` beside itself; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 and continuation sheets read, photos viewed (west front looking east, west portal detail, 1915 southwest view, interior nave, delineation of proposed east extension). White sandstone Early English Gothic cathedral, cross plan, original about 70 x 135 ft, lengthened to about 210 ft by the 1962 one-and-a-half-story white brick/stone east addition (parish rooms, two-car garage); massive square 106 ft tower on the southwest corner, west main entrance with narthex, pointed-arch openings, large stained-glass windows with modest tracery (four in each nave side wall, great west window), abbreviated transepts, hexagonal sanctuary/apse, plain buttress piers/pilasters, steep slate gabled roof, crosses/finials on roof gables, south double-door entrances. Rectory south of the apse is a separate building, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[74002026] top candidate c0b7fe96-b585-47e9-94d1-8ea2eef6f288 v2 named "Cathedral of Saint Mary" (1806.6 m2, height 8.21 m, score 90.0, point-in-footprint) -- identity firm by name/point/west-front plan; uv outline about 76 x 36 m, well past the documented 210 ft (64 m) total length and far south-east. footprintProblem: `merged/oversize east footprint` -- the outline evidently merges the 1962 addition with rectory/garage/parking-side structures; the cathedral plus a simplified low east addition are modelled inside it and the merged remainder is left unmodelled rather than sculpted around. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: nave/aisles with steep slate gable, abbreviated transepts, hexagonal apse with pyramidal roof, square southwest tower with crenellated parapet to the documented 106 ft, gable crosses, simplified low 1962 east addition with hip roof. 2 Openings/features: west portal with steps and great west window, four large stained-glass windows in each nave side wall, transept and apse windows, south/north side doors, paired tower belfry lancets with slit lights, plain addition windows and garage doors. 3 Materials: buttress piers with pinnacles, string courses and eave bands, tower stage bands and corner strips; white sandstone stone texture, slate roof, blue stained-glass accent. Render (SW, west front + tower + south nave, matching the 1915/1974 viewpoints) viewed: tower, west gable/great window and steep nave roof read against the photos.

## Palette / heights

White sandstone ashlar walls (stone texture carries the colour), dark slate steep roof, blue stained-glass accent, pale trim. Heights: documented tower 106 ft = 32.3 m; nave eave 11.0 m and ridge 19.6 m estimated from photos (nave ceiling about 70 ft in text).

## Gaps / unmodelled complex members

Merged east footprint remainder (rectory/garage-side structures) unmodelled, see footprintProblem; 1962 addition simplified to a low hip-roofed block; tracery, portal carving and interior not modelled. No Mapillary needed; NPS photos were sufficient.

## Stage-5 fix (2026-12-31, pending re-judge)
Per JUDGE.md (2.90 HELD, footprintProblem merged/oversize -- unchanged, remainder unmodelled, cathedral not stretched): 1962 east addition reconnected to transept/apse at documented position as a 1.5-2-storey hip-roofed block with two window rows and three south garage doors (delineation photo); west front rebuilt with one tall pointed tracery-mullioned great window, projecting gabled portal/steps and flanking buttress piers; walls lightened to white sandstone; tower belfry lancets smaller/higher, chunky crenellation replaced by parapet + slender pinnacles, buttress pinnacles shortened. FOOTPRINTS/anchor unchanged. `candidate.gltf` == `rounds/stage-5.gltf`; judged stage-1..3 not rewritten. Rendered SW/west-front and south elevation vs 1915/1974 photos and viewed.

## Judge reviews

# 74002026 St. Mary's Catholic Cathedral — Stage 3 Judge

Independent judge (not the sculptor), critical review per SKILL.md against cached nomination Section 7/photos, README and render.png. `candidate.gltf` verified identical to `rounds/stage-3.gltf` (md5 60df1273ac53421baaaea19cb9c59718).

Identity: firm — named 'Cathedral of Saint Mary', point-in, west front/SW tower plan converges; east remainder is the caveat, not identity.
footprintProblem: merged

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 2.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean, materials and footprint fail. Ship with quality noted; iterate. Do not stretch the cathedral to fill the merged outline.

## Largest discrepancy
Footprint/rooting plus west-front character: the ~76x36 m outline merges the 1962 east addition with rectory/garage-side structures (documented total ~210 ft/64 m), the modelled low east block sits detached-looking and blank at the far east, and the merged remainder is empty, so the model does not root in its GERS footprint and the vertex-mean anchor is shifted. On the photographed west front, the great window is two stacked navy slabs and the portal is a small dark door, losing the single tall pointed traceried window, arched/gabled portal, flanking buttresses and rusticated white sandstone of the 1915/1974 photos; walls render grey-taupe, not white.

Other: SW square tower, steep slate nave roof, four south nave lancets, transept/apse intent and gable crosses are present, but tower belfry lancets are oversize/low, crenellation is chunky, buttress pinnacles are spiky tokens, and stained glass has no tracery division.

## Stage-5 fixes
1. Coordinator/index: keep footprintProblem=merged prominent; verify cathedral/addition placement within the outline against imagery/survey corners and label rectory/garage remainder unmodelled — geometry alone cannot pass footprint fit until rematch/split or verified placement is recorded.
2. Connect and subordinate the 1962 east addition at documented position/size with its 1.5-storey white brick/stone walls, garage doors and regular windows; do not leave it as a detached blank hip-roof block.
3. Rebuild west front: one tall pointed great window with mullion/tracery division, arched portal with gablet/steps, flanking buttress piers; lighten walls to white sandstone ashlar.
4. Tower: paired louvered belfry lancets higher/smaller, stage bands, parapet/pinnacles per photo; regularise nave/transept/apse lancets and buttresses.
5. Re-render SW/west-front photo viewpoint and south elevation for re-judge.

## Stage-5 re-judge (independent, 2026-12-31)
`candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 ad98552c122317bb64e78387f20e77a8). Render vs cached NPS 1915/1974 west/SW photos, delineation + Section 7. footprintProblem: merged/oversize east footprint, remainder unmodelled — partial component cannot pass footprint fit alone.

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.20** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean and footprint fail (was 2.90). Ship with quality noted; do not stretch cathedral to fill merged outline.

Largest discrepancy: footprint/rooting unchanged — ~76x36 m merged outline's rectory/garage-side remainder is still empty/unmodelled and anchor unverified, so the (now connected, fenestrated, garage-doored) 1962 east addition does not root the model in its GERS footprint. West front improved (single tall traceried great window, gabled portal/steps, flanking buttresses) but walls still render grey-taupe, not white sandstone ashlar, and tower belfry lancets remain tall.

Regression/detail: no regression vs stage 3 — stacked-slab great window and chunky crenellation replaced, nave lancets regular, addition no longer detached/blank; pinnacles/crosses read correctly.
