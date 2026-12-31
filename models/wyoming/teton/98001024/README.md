---
nrhp_ref: '98001024'
name: Death Canyon Barn
state: wyoming
county: Teton
city: Moose
address: 5 mi. NW of Phelps Lake near Alaska Basin
gers_id: 2f9e4c4b-9b4b-4a49-a218-12f1d02ae440
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: only candidate 2f9e4c4b-9b4b-4a49-a218-12f1d02ae440 v1 NAMED 'Death
  Canyon Barn' (OpenStreetMap, 69.7 m2, 10.0x6.9 m rectangle, name-sim 1.00) although
  112.3 m from the NRHP point; exact name plus rectangular log-barn plan wins over
  the erroneous point (nomination UTM also falls well south of the named footprint)
lon: -110.8311868
lat: 43.6641107
eave_height_m: 2.9
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001024
sculpt: sculpt.py
anchor:
  lon: -110.8311868
  lat: 43.6641107
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 1
  wkb: 01030000000100000005000000b7d507ed30b55bc088afc0a101d54540939a2ca432b55bc0d5a2f43b03d5454009f9a06733b55bc0edbce88601d545402e347cb031b55bc00c0adeebffd44540b7d507ed30b55bc088afc0a101d54540
  bbox:
  - -110.8312625
  - 43.6640601
  - -110.8311112
  - 43.6641612
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001024 - Death Canyon Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified acda6b657dbc7100d2eeea4e713dddacfb1f220a8eb6c10a91c6ad532b961f54). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheets read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; Text first returned HTTP 500, retry succeeded; no 429). Section 7 read, photos viewed (views to SW/SE/NW/NE, gable end with protruding log ends, corral, 1994 windfall roof damage). One-and-one-half-storey saddle-notched log barn/patrol cabin (1935, converted ca. 1945), rectangular footprint on a substantial granite foundation extending 15 in beyond the corners; dark-brown logs, mortar daubing, chopper-cut log ends extending 15-24 in beyond the eave line; wood-shingle side-gable roof, exposed log rafter/purlin ends, metal chimney low in the west slope; 12-in vertical-plank gable ends, scalloped board ends with six centre boards dropped decoratively. East front: five-panel door sharply offset south, 52-in original barn-door frame with vertical-plank infill, two-step plank stoop. North: two four-light hoppers, board-and-batten hay door under the gable. West and south: centred 6-by-6 sliding sashes; south gable two wood-slat vents. Functional plank shutters throughout.

## Match decision / footprintProblem evidence

Scrutinised as instructed: the 112.3 m distance is the NRHP point's error, not a weak identity -- the sole candidate is named exactly 'Death Canyon Barn' and its 10.0x6.9 m rectangle is the documented rectangular log plan. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified, never the NRHP point. Note the same footprint also appears as a candidate for Moran Bay Patrol Cabin (98001037) because that record carries an identical erroneous point; the name belongs to this building.

## Stages

1 Massing: granite foundation proud of the corners, log rectangle to the outline, steep wood-shingle side gable, metal chimney low in the west slope. 2 Openings/features: front plank infill + offset pedestrian door + stoop, front sash with shutters, north hoppers + hay door, west/south sashes, south gable vents. 3 Materials: log coursing, protruding chopper-cut corner log ends, exposed rafter ends, dropped centre gable boards, foundation band. Render (front/east elevation) viewed: log massing, steep shingle roof, offset door and infill read against the photos. 4 Judge gate: mean 3.30 held (see JUDGE.md). 5 Fix (judge 3.30): ridge lowered 5.4→4.7 m (moderate pitch, rise well under 2.9 m wall), metal chimney raised/capped clear of west slope, east 52-in plank infill (mid-tone, 8-in plank lines, dark frame) separated from offset five-panel door with metal lower-panel patch, 6-by-6 sashes as 3×4 light grids with braced plank shutters on east/west/south, four-light north hoppers + board hay door, granite block relief on foundation proud of corners, dropped-centre gable boards to new ridge. FOOTPRINTS/anchor unchanged; corral still unmodelled.

## Palette / heights

Dark-brown stained logs, brown wood shingles, pale stone foundation/trim, dark sash. Heights: eave 2.9 m, ridge 4.7 m (lowered stage 5 per judge/photos).

## Gaps / unmodelled complex members

The contributing pole corral (structure) is unmodelled; only the barn is modelled. 1994 windfall damage is not modelled (repaired form). No Mapillary needed; NPS text/photos sufficient.

## Judge reviews

# 98001024 — Death Canyon Barn — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and photos in the Wyoming NPS cache, and compared
`render.png` (east/front elevation) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`acda6b657dbc7100d2eeea4e713dddacfb1f220a8eb6c10a91c6ad532b961f54`, both).
footprintProblem: `none` — sole candidate named exactly “Death Canyon Barn”;
112.3 m is the NRHP point's error, not weak identity.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.30** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Roof proportion (largest fix).** Photos show a moderate-pitch wood-shingle
   side gable whose rise is well under the log wall height; the render's roof
   plane dominates and reads substantially steeper/taller (eave 2.9 m to ridge
   5.4 m). Lower the ridge / verify pitch against the gable-end photo before
   adding detail. The metal chimney low in the west slope is only a nub from
   this view — re-render west to verify it.
2. **East front is present but not legible.** Sharply offset five-panel door,
   52-in barn-door frame with vertical-plank infill, stoop and front sash are
   all placed, yet door/infill merge into one dark mass, the sash simplifies
   to four lights, and functional plank shutters do not read. Separate door,
   infill planking and shutters by tone/relief; restore multi-light rhythm.
3. **Identity details are uneven.** Protruding chopper-cut corner log ends and
   dark log coursing read well (photo gable corner confirms them), but the
   foundation is a pale slab rather than substantial granite extending 15 in
   beyond the corners, and scalloped/dropped-centre gable boards, north hay
   door/hoppers and south gable vents are not verifiable from this render.
   Re-render gable ends and north.
4. Materials otherwise correct: dark-brown logs, brown shingles, pale stone.
   Contributing pole corral unmodelled is acceptable for the building model
   but should stay flagged.

---

## Independent Stage-5 Re-judge (2026-12-31)

Independent critical judge (did not sculpt). Read `SKILL.md`, README, prior
JUDGE, NPS cache text/photos, and `render.png` (east/front). Verified
`candidate.gltf` == `rounds/stage-5.gltf` (sha256
`c283a1330e3f795ea133e83e0dad55cb5e4f7bc44e09291e205912c78f9c3695`).
footprintProblem: `none` (exact-name sole candidate; corral unmodelled flagged).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.40** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate stage 6+.**

Regression/detail: no regression vs stage 3; lowered ridge (4.7 m), separated
offset door / 52-in plank infill, 3×4 sash with shutters, stoop and rafter ends
all now read. Largest discrepancy: the east roof is still one blank brown slab
with no wood-shingle coursing and dominates the elevation, while the pale
foundation remains a slab (granite block relief/proud corners barely legible)
and the door reads pale/screen-like rather than a dark five-panel door with a
metal lower patch. Pale chinking stripes are over-regular. Chimney is only a
capped nub behind the ridge from this view — west slope, north hay
door/hoppers, south vents and dropped-centre gable boards remain unverified
in the render; re-render west/north/gables next round.
