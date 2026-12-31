---
nrhp_ref: '69000195'
name: Miller Cabin
state: wyoming
county: Teton
city: Jackson
address: 1 mi. NE of Jackson
gers_id: 957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
lon: -110.73777405
lat: 43.48887261666667
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/69000195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/69000195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/69000195
sculpt: sculpt.py
anchor:
  lon: -110.73777405
  lat: 43.48887261666667
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json)
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000070000007313b53437af5bc01310ee2994be4540f695ac2f37af5bc0a811442795be45407dfdb56139af5bc0ef05c13e95be454066d2f07739af5bc04b77d7d990be4540c00fbd7b36af5bc09e4720b990be45408b581f6a36af5bc043948a2194be45407313b53437af5bc01310ee2994be4540
  bbox:
  - -110.7378826
  - 43.4887916
  - -110.7376962
  - 43.4889296
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
gers_ids:
- 957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2
- 76fb44b7-7354-4dca-a348-c4497d3b97b1
---

# 69000195 - Miller Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 `64b4c9bd1740c71c0e4795103842cd10e542b662ec7bd90b865e39c39e14b9c3`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE (az 40/el 16; south-elevation check render also viewed)) and visually compared with the evidence below. No generic generator, no photo textures, no Mapillary, never Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.20 held), publishable false.

## Evidence

1969 nomination description read (two log cabins, only a few feet apart, single homesite; original cabin first home of Robert Miller during Forest Service employment; larger two-storied home built later, at one time National Elk Refuge headquarters) and its single photo viewed: larger log house in foreground with hip roof, two dormers, three wide south windows plus two narrower, small east porch, brick chimney at west end, stone foundation; small gabled log cabin behind to the left with one gable-end window. Later Grace and Robert Miller Ranch context (substitute, search-result level): house, barn and a Forest Service cabin also stand on the site, which explains a second small cabin footprint north of the house.

## Match decision / footprintProblem evidence

Two contributing buildings modelled with two footprints. Larger house: candidate 957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2 v2, 207.7 m2, 15.1x15.3 m L south-west of the NRHP point, height 4.28 m — size/form converge with the photographed two-storied house (south long facade, NE north block). Original cabin: candidate 76fb44b7-7354-4dca-a348-c4497d3b97b1 v1, 42.9 m2 rotated square 9.9 m NE of the point, chosen over 39656c10-9ec9-49a9-8a25-22219c705a14 (29.6 m2, 12.1 m N) as the larger/top-ranked small cabin; the other is likely the Forest Service cabin, not one of the 1969 pair, and is unmodelled. That choice is not certain: footprintProblem single value `one-of-several`. Anchor is the house footprint ring vertex-mean, never the NRHP point; cabin placed by its own footprint about that anchor.

## Stages

1 Massing: house footprint prism + hip roof over south block + NE gable; original cabin prism + gable roof on its rotated footprint; east porch roof. 2 Openings: house south 3 wide + 2 windows and 2 dormers per photo, east porch door, north/west windows; cabin door/windows. 3 Materials: log coursing, stone foundation, porch columns/rail/steps, brick chimneys. Rendered SE and viewed: dormered log house with east porch and small cabin behind reads against the nomination photo (cabin NE in plan, so viewpoint differs).
 5 Fix (judge mean 2.20): see Judge reviews. Correction: footprint north block is NW with empty NE notch (stage-3 text said NE block).

## Palette / heights

Lighter log walls with pale coursing, grey-brown shingle roofs, pale stone foundation/white trim, dark glazing. Heights photo-estimated: house eave 3.8 m, ridge 6.4 m; cabin eave 2.6 m, ridge 4.25 m.

## Gaps / unmodelled

Original-cabin identity among the two small north footprints is provisional (see match evidence); barn and Forest Service cabin unmodelled. House north/west openings inferred — only the south/east photo elevation is documented. Interior not modelled.

## Judge reviews

# 69000195 — Miller Cabin — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`/`README.md`, building
`README.md`, the 1969 nomination description and its single photo in the Wyoming NPS cache (larger two-storied log house: two prominent dormers, three wide + two narrower south windows, small east porch, brick chimney at west end, stone foundation; small gabled log cabin a few feet away), and compared `render.png` against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`b68294b600055ff6851efcb5816dbb3e71655a1ad597aad50a89198f7b317d00`, both).
`sculpt.py` `FOOTPRINTS` carries `957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2` v2 (house) + `76fb44b7-7354-4dca-a348-c4497d3b97b1` v1 (cabin).
footprintProblem: `one-of-several`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 2.0 |
| Features | 2.0 |
| Materials / color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.20** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Separation contradicts the nomination (largest fix).** Text: two cabins
   "only a few feet apart", photo shows the small cabin immediately behind/left
   of the house. Render places the cabin far to the right, isolated — and its
   identity among two small north footprints is admittedly provisional
   (one-of-several). Verify which footprint is the original cabin and its true
   distance/position before any pass; if the NE footprint is correct, state
   plainly that present spacing differs from the 1969 homesite.
2. **Dormers/windows — the photo identity — are lost.** Photo dormers are large,
   white-trimmed, gabled, breaking the eave; render dormers are tiny dark
   triangles on a vast flat hip plane. South 3-wide + 2 windows become small
   grey openings on the side wall. Enlarge dormers to photo scale, white trim,
   regular south bay rhythm.
3. **Defects:** two pale floating panels east of the house, NE gable block roof
   reads detached, east porch is a flat slab on thin posts, cabin is a plain
   dark box with one small window and no log coursing/door legibility.
   Remove floating geometry (regression/detail check).
4. **Materials:** log coursing faint, stone foundation a dark band, brick
   chimney tiny/dark. Strengthen log/stone/brick contrast; house height
   (ridge 6.4 m vs Overture 4.28 m) is photo-estimated, unverified.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical judge (did not sculpt). Read SKILL.md, README, prior JUDGE, cached nomination text (69000195.txt: two log cabins "only a few feet apart", single homesite; larger two-storied house) and photo description, render.png. Verified candidate.gltf == rounds/stage-5.gltf (sha256 64b4c9bd1740c71c0e4795103842cd10e542b662ec7bd90b865e39c39e14b9c3). FOOTPRINTS 957e28a4-bf4c-4ea8-a4b6-e39cfcba0fe2 v2 + 76fb44b7-7354-4dca-a348-c4497d3b97b1 v1. footprintProblem: one-of-several (provisional cabin identity).

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.70** |

**Verdict: HELD — FAIL pass bar (mean ≥3.5, no category <3, footprint ≥3); provisional gate also bars PASS. Ship with quality noted, iterate.**

Improvements: floating NW geometry gone, dormers enlarged with trim, south windows regular/enlarged, porch posts/deck, cabin coursing/window, brick chimney and lighter logs read; no new floating/irregular regression seen. Largest remaining: (1) provisional gate — original-cabin identity among two small north footprints unverified, and modelled ~28 m separation still contradicts 1969 "only a few feet apart" homesite/photo; verify identity/distance before any pass, footprint stays 2. (2) House hip roof still a vast flat dark plane, dormers small relative to photo, east porch slab-like. (3) Cabin remains plain box, door not legible in render, north/west openings inferred. Height photo-estimated vs Overture 4.28 m.
