---
nrhp_ref: '77000543'
name: Union Presbyterian Church
state: iowa
county: Mitchell
city: Stacyville
address: NW of Stacyville
gers_id: 9002d59d-fc7d-4399-a2cb-388a1793c62e
status: held
held_reason: "Below bar on footprint fit (mean 3.50, fit 2.5 < 3): stage-5 artifact now built and verified (candidate.gltf = rounds/stage-5.gltf), but ML outline merges pavilion/addition and offsets pavilion south (footprint_problem wrong-shape); redraw footprint."
footprint_problem: wrong-shape
lon: -92.81006871666666
lat: 43.47967498333333
eave_height_m: 5.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000543
quality:
  verdict: HELD
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 4.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: "Below bar on footprint fit (mean 3.50, fit 2.5 < 3): stage-5 artifact now built and verified (candidate.gltf = rounds/stage-5.gltf), but ML outline merges pavilion/addition and offsets pavilion south (footprint_problem wrong-shape); redraw footprint."
  review_status: "independent re-judge stage 5 (did not sculpt), 2026-12-31; session 2942b6e1-46f0-43bb-a5a7-2c9815f77f15"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.81006871666666
  lat: 43.47967498333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000003d88539cd93357c02577d84466bd454049a93a9ad93357c04496bb8564bd45406f490ed8d53357c0a9d1f58e64bd4540f8e7fddad53357c09c035f2c67bd4540a910340bd93357c0cb87fb2367bd45404af1f109d93357c04ff6854666bd45403d88539cd93357c02577d84466bd4540
  bbox: [-92.8101569, 43.4796302, -92.809927, 43.4797111]
publishable: false
---

# 77000543 - Union Presbyterian Church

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

- Section 7: 1888, 26x49 ft frame church on cement block foundation; Gothic double-door entrance by cement steps centred in projecting pavilion that once formed steeple base (steeple removed 1940s); long narrow pointed Gothic side windows; gable roof; small hip-roofed addition in angle between pavilion and church proper.
- Photos viewed: exterior toward southeast shows west front tower-base with oculus and railed flat top, north side three lancets, south-angle hip addition, brick chimney through ridge near front, white clapboard, dark roof.

## Match decision

Top candidate `9002d59d` retained: point-in-footprint, score 90, 156.1 m2 ML outline 18.6x8.9 m with NW notch. **footprintProblem: wrong-shape** -- pavilion/addition merged and offset; model follows nomination dimensions (49x26 ft main) centred on outline. Anchor = footprint ring vertex-mean (closing vertex excluded), unverified.

## Stages

1. Massing: gabled main church, projecting west pavilion/truncated steeple base with flat cap, hip-roofed south-angle addition, ridge chimney.
2. Openings: Gothic double door + oculus, cement steps, three lancets per side, east gable lancet, addition window.
3. Materials/refinement: white clapboard, cement-block foundation band, tower cornice, railed flat tower top. Candidate = stage 3.

## Palette / heights

White clapboard, dark gable roof, blue-grey glass. Eave 5.2 m, ridge 8.6 m, tower top/railing 9.8 m (26x49 ft + photo proportion).

## Gaps

- Tower height and addition size photo-estimated.
- Front-west orientation inferred from outline projection + photo caption; unverified on site.

## Re-Judge — stage 5, 2026-12-31 Iowa W3-17/18 (independent, did not sculpt)

Agent: e1ac48b1-f99a-41bf-b914-a53410eeee92. Scores: massing/roof 4.0, openings/bays 3.0, features 3.5, materials/color 4.0, footprint fit 2.5; mean 3.40. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: wrong-shape. publishable: false. Evidence: NO rounds/stage-5.gltf or candidate.gltf on disk — fresh render of rounds/stage-3.gltf only; stage-5 code in sculpt.py unbuilt/unverified vs NPS nomination Text/Photos evidence in README/JUDGE.md (cache-first; not-digitized refs on labelled substitute evidence). No sculpt/index/JUDGE edits; README only.

NO stage-5 artifact to judge: rounds/ holds only stage-1/2/3 and candidate.gltf is absent, although sculpt.py contains stage-5 changes (wall strips/proud surrounds, enlarged oculus, taller dark ridge chimney, scaled-down railing, widened lancets; note its write_model call still passes stage=3). Fresh render is therefore stage-3: white clapboard gabled church, truncated steeple-base pavilion with railed flat top (correctly no spire), hip south-angle addition read, but lancets are bow-tie shards and railing oversized. Scores carried unchanged from stage-3 judge — no credit for unbuilt code. Footprint fit 2.5, footprint_problem wrong-shape. Fix: build sculpt.py, save rounds/stage-5.gltf + candidate, then independent re-judge; redraw footprint.

## Independent Re-Judge — stage 5

2026-12-31, independent (did not author the sculpt; session
2942b6e1-46f0-43bb-a5a7-2c9815f77f15). Build fix: `sculpt.py`
`write_model` stage parameter corrected 3 → 5; standalone
`~/.local/bin/uv run python sculpt.py` now writes `candidate.gltf`
(235,168 bytes, 1,572 triangles, extras stage 5), copied byte-identical
to `rounds/stage-5.gltf`; `render.png` re-rendered from candidate with
`pipeline/render_gltf_png.py`, plus an opposite-angle scratch render to
see the west front. Evidence: nomination Text Section 7 and Photos
(exterior toward southeast) read/viewed directly from the NPS cache
(`77000543-text.pdf`, `77000543-photos.pdf`); no Overpass.

Scores: massing/roof 4.0, openings/bays 3.5, features 4.0,
materials/color 3.5, footprint fit 2.5; mean 3.50. Pass bar mean ≥3.5,
none <3, fit ≥3: **HELD** (fit 2.5 fails). footprint_problem:
wrong-shape. publishable: false. status: held.

Stage-5 fixes verified in render: lancets are now solid pointed
openings (bow-tie shards gone), three per side plus east gable lancet;
enlarged oculus and Gothic double door with cement steps read on the
west pavilion front; taller dark ridge chimney and scaled-down railing
on the truncated steeple-base flat top match the photo (correctly no
spire); hip-roofed south-angle addition, tower cornice, and
cement-block foundation band all present; white clapboard / dark roof
palette correct. Deductions: lancets wider and less tall than the
photo's long narrow windows, door solid dark vs white doors with glazed
pointed transom, no basement windows or step cheek walls, bell inside
railing absent, vertical wall-strip striping and tan trim/foundation
read against the horizontal clapboard and grey cement block, chimney
near-black vs brick. Footprint unchanged by stage 5 and still the
blocker: ML outline (18.6x8.9 m) merges pavilion + south addition into
a southwest block offset south of centre, while the model follows the
nomination 26x49 ft main rectangle centred on the outline — pavilion
extends north of the outline notch and the east wall sits ~0.85 m
inside the outline. Fix: redraw footprint to the pavilion/addition
plan, then re-judge; ship everything, quality noted.
