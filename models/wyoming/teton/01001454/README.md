---
nrhp_ref: '01001454'
name: Miller, Grace and Robert, Ranch (Boundary Increase)
state: wyoming
county: Teton
city: Jackson
address: 1 mi. NE of Jackson
gers_id: 0a41e532-c8c8-491f-b238-55c1ca34e8c1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: Top candidate 0a41e532-c8c8-491f-b238-55c1ca34e8c1 v2 (OSM+ML,
  20.1 m, score 19.9, 176.9 m2, height 3.88 m) is the northernmost footprint, ~200ft
  north of the house per Section 7 — the barn. Outline 16.1x10.8 m is oversize vs
  documented 12.2x9.1 m; barn modelled inset at documented size. House (957e28a4)
  and FS cabin (76fb44b7; 39656c10 west of it is the non-contributing garage) belong
  to 69000195 and are not remodelled here, hence one-of-several.
lon: -110.7371689
lat: 43.4894899
eave_height_m: 5.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001454
sculpt: sculpt.py
anchor:
  lon: -110.7371689
  lat: 43.4894899
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000005000000b33b495f2daf5bc0c982d3cca4be45405b9a5b212caf5bc06e11bd31a9be454083b4102e2eaf5bc0b575cb69aabe4540dc55fe6b2faf5bc010e7e104a6be4540b33b495f2daf5bc0c982d3cca4be4540
  bbox:
  - -110.7372694
  - 43.4894043
  - -110.7370685
  - 43.4895756
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001454 - Miller, Grace and Robert, Ranch (Boundary Increase)

Bespoke sculpting script `sculpt.py` (no arguments; writes `candidate.gltf`, copied byte-identical to `rounds/stage-5.gltf`; stages 1-3 preserved in `rounds/`). Rendered with `pipeline/manual/render_fit.py` and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/JUDGE are the coordinator's; not touched by the stage-5 fixer. Status: **pending-rejudge** (stage-3 held), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos cache-first 2026-12-31; pdfhost returned HTTP 500 for both, then NPS GetAsset text/photos returned 200 (paced sequential, no 429); Section 7 read, barn photos viewed (NW side with FS cabin/garage in distance, east foundation doors, west+south, north+west). Three contributing: cross-plan 1.5-storey log main house, 16x20ft Forest Service cabin (both already listed 1969 as Miller Cabin, 69000195) and the Miller barn added by this boundary increase after unintentional oversight. Barn: ~40ft east elevation x 30ft south, board-and-batten light brown over partially coursed rubble foundation becoming a wall on the west slope, wood-shingle gable on N-S ridge, main sliding door east onto upper plank floor with covered door rail, two lower east entries (paired plank doors north, boarded south), one boarded west window, three small boarded foundation windows in each gable end.

## Match decision / footprintProblem

Top candidate 0a41e532-c8c8-491f-b238-55c1ca34e8c1 v2 (OSM+ML, 20.1 m, score 19.9, 176.9 m2, height 3.88 m) is the northernmost footprint, ~200ft north of the house per Section 7 — the barn. Outline 16.1x10.8 m is oversize vs documented 12.2x9.1 m; barn modelled inset at documented size. House (957e28a4) and FS cabin (76fb44b7; 39656c10 west of it is the non-contributing garage) belong to 69000195 and are not remodelled here, hence one-of-several.

footprint_problem: `one-of-several` (single value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: rubble foundation storey + board-and-batten upper barn at documented 12.2x9.1 m, N-S gable. 2 Openings: east sliding door + rail cover, lower paired/boarded east entries, boarded west window, foundation windows both ends. 3 Materials: vertical battens, foundation coursing, eave trim; solid wood texture carries light-brown colour. Render NW viewed against barn photos: tall B&B barn on stone base reads correctly.

## Palette / heights

Light-brown board-and-batten, grey-brown rubble foundation, weathered wood-shingle roof. Eave 5.3 m, ridge 7.9 m estimated from photos (ML height 3.88 m is eave-ish/under-read).

## Gaps / unmodelled complex members

Main house + Forest Service cabin unmodelled here (69000195 listing); non-contributing garage, split-log fence, aspens unmodelled.

## Stage 5 fix (pending re-judge; partial retained)

Stage-3 independent judge: mean 2.8, HELD, partial (massing 3.5, openings 2.5, features 2.5, materials 3.0, footprint 2.5). Only the barn is modelled here; house/Forest Service cabin belong to 69000195 and were not remodelled or given invented footprints, so the partial verdict is retained. Stage 5: foundation is now grey-brown coursed rubble (staggered stone blocks on all faces) with a stepped slope-following west skirt and lower west plank doors/boarded window as photographed, not a black plinth; the sole west window and the three foundation windows per gable end are boarded plank panels, not glazed; east sliding door with plank lines and covered rail, paired lower plank doors and boarded south entry are modelled and shown in `render-east.png` (main `render.png` is west/south); roof is darker shingle tone with eave shadow board and ridge cap. `candidate.gltf` == `rounds/stage-5.gltf`. FOOTPRINTS/anchor unchanged; JUDGE.md and county index untouched by the fixer.

## Judge reviews

# 01001454 — Miller Ranch (Boundary Increase) — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and barn photos in the Wyoming NPS cache, and compared
`render.png` (west + gable end) against them. footprintProblem:
`one-of-several`. **Partial: only the barn is modelled here; the main house
and Forest Service cabin (69000195) are absent — cannot pass on the barn
component alone.**

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`ead82cf17037db023f807789951177df563ac92c843985db1f5c873027ba6613`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.80** |

**Verdict: FAIL — partial complex and below pass bar (mean ≥3.5, no category
<3, footprint ≥3); ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **Partial listing (largest).** This nomination has three contributing
   buildings; the model is the barn only. Even a perfect barn cannot pass
   this record alone — link/include house + FS cabin from 69000195 or retain
   the partial/held verdict explicitly.
2. **Foundation reads as a black plinth.** Photos show partially coursed
   rubble becoming a wall on the west slope, with lower-level doors/windows.
   Render foundation is a flat near-black band with no coursing, slope, or
   west lower openings. Model rubble texture/colour, slope-following height,
   and foundation openings; verify east paired-plank/boarded entries in an
   east render (not shown).
3. **West window is glazed, should be boarded.** The sole main-level west
   window is boarded in text/photos; render shows a framed four-pane window.
   Make it a small boarded panel. Likewise check the three small boarded
   foundation windows per gable end read as boarded, not glazed.
4. **Roof/eave finish:** wood-shingle gable renders as a flat dark slab with a
   pale eave line; add shingle tone/overhang shadow and confirm the east
   sliding door + covered rail (the barn's distinguishing feature) in an east
   render. Keep: 12.2×9.1 m documented size inset in the oversize outline,
   N–S ridge, light-brown board-and-batten with vertical battens.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical judge (did not sculpt/fix). Read `SKILL.md`, README,
prior JUDGE, nomination text/photos in Wyoming NPS cache, and
`render.png`/`render-east.png`.
footprintProblem: `one-of-several`. **Partial: barn only; main house and
Forest Service cabin (69000195) absent, barn not explicitly labelled
principal — cannot pass on the barn component alone.**
Verified `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 `ad3e3c35004d6d2c4dbddc4847057f014e1515c9c19ad4112ba9a504fc1ceb28`, both).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.10** |

**Verdict: HELD — partial, mean <3.5 and footprint <3; ship with quality
noted, iterate.**

Improvements land: coursed rubble foundation (no longer black plinth), east
sliding door with covered rail and lower entries shown, boarded (not glazed)
openings. Remaining: foundation blocks protrude as a regular brick-like band
rather than partially coursed rubble becoming a west-slope wall; west boarded
window and lower west doors are tiny/illegible hashes; gable triangles read
roof-coloured without board-and-batten, weakening the N–S gable identity;
documented 12.2×9.1 m barn inset in oversize 16.1×10.8 m outline keeps
footprint fit at 2.5 despite firm identity.
