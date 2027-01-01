---
nrhp_ref: '77000541'
name: Cedar Valley Seminary
state: iowa
county: Mitchell
city: Osage
address: 200 North 7th St.
gers_id: 1d7246b0-4db6-4924-8085-56aeafe2cd89
status: held
held_reason: "Below bar (mean 3.40, fit 2.5): stage-5 pavilion/pediment/oculus now read and windows regular, but footprint 22.8x12.4 m exceeds documented 72x36 ft and lacks pavilion projection (footprint_problem too-big)."
footprint_problem: too-big
lon: -92.8138155
lat: 43.28604
eave_height_m: 8.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000541
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Below bar (mean 3.40, fit 2.5): stage-5 pavilion/pediment/oculus now read and windows regular, but footprint 22.8x12.4 m exceeds documented 72x36 ft and lacks pavilion projection (footprint_problem too-big)."
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-17/18; agent e1ac48b1-f99a-41bf-b914-a53410eeee92"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.8138155
  lat: 43.28604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008318e8da173457c0f296ab1f9ba44540a9a44e40133457c0f296ab1f9ba44540a9a44e40133457c01ac231cb9ea445408318e8da173457c01ac231cb9ea445408318e8da173457c0f296ab1f9ba44540
  bbox: [-92.813956, 43.285984, -92.813675, 43.286096]
publishable: false
---

# 77000541 - Cedar Valley Seminary

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS embedded, anchor =
footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate, verified byte-identical to a fresh
no-arg run). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination photos; stage package built
(`stages.html`, UNJUDGED). No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status:
**held, pending independent judge** (no scores claimed). Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost
(paced, no 429) into the shared Iowa nps-cache and read/viewed below.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1869 two-storey, 72x36 ft, red brick common bond on cement-covered stone foundation, stuccoed 1922; three bays wide, four deep, central pedimented entrance pavilion at front; nine segmental-arched first-floor windows on south side (five added 1917) with wooden dripmolds/keystones/pendants; taller round-headed second-floor windows; round-arched double door, oculus beneath gable; low-pitched hip roof, paired brackets under wide eaves, paneled frieze with brick corbelling; original cupola and two chimneys long gone (not modelled).
- Photos 1-2 viewed: 1881 view from southeast, 1976 view from northeast -- front is east short end, long sides north/south; stuccoed light walls, dark trim.

## Match decision

Top candidate `1d7246b0` retained: point-in-footprint, score 90, 283.6 m2 rectangle. **footprintProblem: too-big** -- outline exceeds documented dimensions and lacks the pavilion projection, modelled east of the outline. Anchor = footprint ring vertex-mean (closing vertex excluded), unverified.

## Stages

1. Massing: main block on outline, low hip roof wide eaves, pedimented east entrance pavilion projecting past outline, entrance platform.
2. Openings: round-arched double door + oculus, flanking east bays, four tall round-headed upper and nine segmental lower windows per long side, west-end bays, steps.
3. Materials/refinement: stucco walls, stone foundation band, paneled-frieze band, eave brackets. Candidate = stage 3.

## Palette / heights

Light stucco, dark hip roof/trim, dark glass. Eave 8.2 m, ridge 10.2 m, pavilion pediment 10.0 m (photo proportion).

## Gaps

- Heights photo-estimated; no dimensioned elevation in nomination.
- North-side lower-window count mirrored from south documentation + 1976 photo.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5; mean 3.40. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-big. publishable: false. Evidence: fresh render of rounds/stage-5.gltf (candidate md5-identical where present; render.png on disk is stale stage-3) vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

Fresh stage-5 render (candidate = stage-5): two-storey stucco block, low hip roof/wide eaves, tall round-headed upper and nine segmental lower windows in correct rhythm, and the central pedimented east entrance pavilion now projects clearly with pediment, enlarged oculus, round-arched door and corner pilasters reading; bow-tie shards fixed, cupola/chimneys correctly omitted. Held on footprint fit 2.5, footprint_problem too-big (outline exceeds 72x36 ft, no pavilion projection, modelled east beyond it), mean 3.40. Regression/detail: none. Fix: redraw footprint with pavilion.
