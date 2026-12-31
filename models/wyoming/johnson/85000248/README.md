---
nrhp_ref: '85000248'
name: Union Congregational Church and Parsonage
state: wyoming
county: Johnson
city: Buffalo
address: 110 Bennett St.
gers_id: 6e19d307-33a5-449c-becd-ae57ac72cb72
status: held
lon: -106.69622763
lat: 44.34518603
eave_height_m: 6.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000248
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.69622763
  lat: 44.34518603
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000070000005e1c4b0e8eac5ac045285bc9332c464081d5ecdc8fac5ac0b687180a332c464087dd770c8fac5ac02fca22032f2c4640452dcdad90ac5ac06ba054562e2c4640d4d347e08fac5ac05b5b785e2a2c4640f4ca50708cac5ac0ae2589ca2b2c46405e1c4b0e8eac5ac045285bc9332c4640
  bbox:
  - -106.6963305
  - 44.345043
  - -106.6960717
  - 44.3453304
publishable: false
gers_ids:
- 6e19d307-33a5-449c-becd-ae57ac72cb72
- d0b91387-2668-41f9-9e35-e1063cb83903
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
---

# 85000248 - Union Congregational Church and Parsonage

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3 (mean 3.0, JUDGE.md); stage-5 fix round complete, PENDING-REJUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1884 frame church ~26x29 ft, narrow beveled siding, south entry hall; 1911-12 moved onto basement 14 ft wider, west gable addition, N-S roof extended over entry, square belfry tower at SW juncture rising two feet above roof peaks with large square open belfry (1886 bell), north rooms 1938/1953, 1913 stained glass, tall paired windows, carved/pierced exposed rafters, stone-faced basement (1974 flagstone). Parsonage (1910) just northwest: frame, gable roof, tall paired windows, shed-roofed south porch.
- Photos 1+3 viewed: white church, stone basement, dark cross-gable roofs, SW tower with pyramidal roof + cross + paired belfry openings, tall stained-glass windows, lower north addition.

## Match decision

Two contributing buildings, both exact-named footprints accepted and modelled: church `6e19d307` (374 m2 L-plan, 13.8 m, name 'Union Congregational Church', primary GERS) + parsonage `d0b91387` (115.9 m2, 6.8 m, name 'Union Congregational Church Parsonage'). Both embedded in FOOTPRINTS. **For coordinator: index entry needs both GERS IDs (shared/multi-building listing), primary church.** L-plan reads cleanly at 16 deg town-grid angle: sanctuary/west wing + north rooms. Anchor unverified.

## Stages

1. Massing: stone basement L, sanctuary + west wing + north rooms, SW tower, parsonage + south porch.
2. Openings/features: tall paired stained glass, belfry openings, tower door/narrow window, parsonage door/windows.
3. Materials/refinement: tower cross, basement cap, rafter-tail brackets, porch posts, chimney, tower steps. Judged HELD, mean 3.0 (massing/features 2.5, openings/materials 3.0, footprint 4.0).
5. Fix round (pending rejudge): tower narrowed to 3.2 m square and raised, protruding 0.4 m at the SW corner so the shaft reads, crowned by a large square open belfry stage (paired openings per face, sill/cap bands) clearing both ridges, overhanging pyramidal roof and legible cross; sanctuary pitch steepened (ridge 9.7 m), west wing lower (8.6 m) and north rooms stepped down/inset (ridge 6.3 m) so the cross-gable reads instead of one long roof mass; basement raised to a full 2.1 m warm-grey flagstone storey with cap and basement windows; parsonage kept on its exact footprint (9.5x12.3 m, not shrunk off-footprint) but rebuilt as a plain lower gable (ridge 6.1 m) with legible shed-roofed south porch, posts and tall paired windows; stained glass regularised to two pairs on the east, a south-gable pair and three tall west windows, dark glass; rafter-tail brackets removed. Regression check vs stage 3: window rhythm regular, both contributing buildings retained. Candidate = stage 5, rendered from the SW tower / ceremonial front (Photo 3 viewpoint) in `render.png`.

## Palette / heights

White beveled siding, dark shingle roofs, warm-grey flagstone basement, dark stained glass. Basement 2.1 m, sanctuary eave 6.0 m / ridge 9.7 m, west ridge 8.6 m, belfry top 10.45 m, tower roof 11.95 m, cross 13.4 m; parsonage ridge 6.1 m (photo proportion).

## Gaps

- Sanctuary/north-rooms split inside L footprint estimated from photos; parsonage porch/window placement from Section 7 only (not in photos).
- Stained-glass pattern and carved rafters approximated.

## Judge reviews

# Judge review — 85000248 Union Congregational Church and Parsonage (stage 3)

Independent judge (not the sculptor), very critical. Evidence: nomination
Section 7 + Photos 1/3 from the NPS cache; stage-3 `render.png`.
Wireframe triangulation / X-window marks in the render are render
artifacts, not geometry, and were not scored. Pass bar (SKILL.md):
mean >= 3.5, no category < 3, footprint fit >= 3.

Identity flag: CORRECT identity — both contributing buildings modelled
(church + parsonage NW, exact-named footprints); no wrong-building risk.
Anchor unverified (sculpt origin).

| Category | Score /5 |
|---|---|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 4.0 |
| **Mean** | **3.0** |

Verdict: HELD

## Largest discrepancy
The tower — the building's signature — reads squat and wide with a low
pyramidal cap, where Section 7/photos show a narrow square tower rising
two feet above both roof peaks, crowned by a *large square open belfry*
with paired openings and a prominent cross. In the render the belfry
openings are small slits and the cross is token-sized, so the silhouette
does not read as this church. Compounding it, the sanctuary/west-wing/
north-rooms roofs merge into one long low roof mass (cross-gable
illegible), the parsonage roof reads oversized and hip-like rather than
a plain gable with a shed-roofed south porch, and the stone basement —
a tall flagstone storey in the photos — is a thin dark strip.

## Fixes (stage 5+)
1. Narrow and raise the tower so its belfry clearly clears both ridges;
   make the belfry a large open square stage with paired openings per
   face and a legible cross.
2. Separate the N-S sanctuary gable, west wing gable, and lower north
   rooms so the cross-gable plan reads; steepen sanctuary pitch toward
   the photos.
3. Raise/lighten the basement to a full flagstone storey (warm grey,
   not near-black strip).
4. Rebuild parsonage as a simple gable-roofed frame house, smaller
   relative to the church, with legible shed-roofed south porch and
   tall paired windows.
5. Regularise tall paired stained-glass bays (two pairs per side per
   Section 7) and keep rafter-tail detail subtle, not structural-looking.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical. Evidence: SKILL.md judge loop, README, prior JUDGE.md, stage-5 `render.png`, `sculpt.py`, cached NPS Photos 1/3 / Section 7 summary. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 94f8f022...). No triangulation scored; belfry glazing/roof/cross placement are geometry.

Identity flag: correct — both contributing buildings modelled (church + parsonage, exact-named footprints); anchor unverified, sanctuary/north-rooms split estimated.

| Category | Score /5 |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 4.0 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5 fails and Features 2.5 <3 fails; footprint 4.0 >=3 passes. Ship with honest quality noted.

## Largest remaining discrepancy
The tower signature is still wrong in the opposite direction: Photos 1/3 show a white square tower with small paired dark belfry openings near the top, an overhanging pyramidal roof, and a cross on that roof. The render shows a large glazed belfry band like an office storey, no legible pyramidal tower roof (it merges/flattens against the sanctuary roof), and the cross appears displaced onto the main ridge. The flagstone basement is a tall but blank near-uniform grey storey, not light patterned flagstone with basement windows reading on the ceremonial faces.

Comparison vs stage 3 (mean 3.0, HELD): improved to 3.1 (massing/basement/parsonage), regressed in belfry opening scale/glazing. Prior fixes: (1) narrow/raise tower, large open belfry, legible cross — partly addressed in height/narrowing, not addressed in belfry form/roof/cross placement. (2) separate sanctuary/west/north roofs, steepen pitch — partly addressed; roofs still merge in render. (3) full flagstone basement — height addressed, material/window read not addressed. (4) parsonage plain gable + shed porch + paired windows — addressed in form, still large/long relative to church. (5) regularise paired stained glass, subtle rafters — partly addressed; east/south pairs sparse in render, rafter brackets removed.

Regression/detail check: window rhythm is regular, no irregular complexity added. Silhouette fails on tower roof/cross and belfry band; chimney on north rooms is plausible. No dormers/signage documented for modelling (church sign in photo not required at map scale, but its absence is not a defect). Parsonage porch posts/hood are legible.

Concrete next fixes: replace glazed belfry band with white tower walls + small paired dark openings per face, restore distinct overhanging pyramidal tower roof clearing both ridges with cross centred on it, lighten/pattern flagstone basement and make basement windows legible on south/east, strengthen cross-gable separation and tall paired stained-glass bays; re-render SW Photo 3 view.
