---
nrhp_ref: '13000924'
name: Sexton Hotel
state: iowa
county: Guthrie
city: Stuart
address: 203 E. Front St.
gers_id: e845638d-d5b8-47bc-b116-a67b52ac60f5
status: held
held_reason: "independent re-judge mean 2.90 below bar / footprint too-small; see JUDGE.md Re-Judge"
footprint_problem: too-small
lon: -94.31725
lat: 41.505717
eave_height_m: 7.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000924
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-7 stage-5 HELD; see JUDGE.md Re-Judge"
  footprint_problem: too-small
  held_reason: "independent re-judge mean 2.90 below bar / footprint too-small; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.31725
  lat: 41.505717
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (geometry supplied for wave)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000005038bbb54c9457c00b7e1b62bcc04440a81b28f04e9457c00b7e1b62bcc04440a81b28f04e9457c0f4893c49bac044405038bbb54c9457c0f4893c49bac044405038bbb54c9457c00b7e1b62bcc04440
  bbox: [-94.31732177734375, 41.50568389892578, -94.31716918945312, 41.50575256347656]
publishable: false
---

# 13000924 - Sexton Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement, judged HELD), `stage-5.gltf` (fix round =
candidate, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. Regular strip-built windows throughout (no bowtie/X openings); wall
material carries `baseColorFactor`. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, independent-judged HELD at stage 3; stage-5 fix done, held pending re-judge**. Nomination fetched cache-first (not in iowa nps-cache;
sequential paced fetch, no 429) and Section 7 read, photos viewed as noted
below; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

L-shaped two-storey Classical Revival hotel at NE corner of E. Front/N. Fremont. South block 1906-07 solid brick along Front St; north wing 1893 frame restaurant building moved back and brick-veneered, along Fremont, extending 69 ft north from intersection; small one-storey kitchen wing inside the L (vinyl siding/concrete block, flattened hip). Heavily decorated two-storey canted SW corner entrance: recessed temple surround, brick pilasters on cast-stone plinths, cast-stone lintel/pediment, rounded wall above with large curved second-floor window, rounded concrete steps. Dark-red iron-spot brick, modified common bond, decorative header bands, diamond header designs, bead-and-reel cast-stone band, wide ornate pressed-metal cornice; cast-stone water table/sills painted dark green; yellow paint wearing off public facades. South ground floor: large lobby plate glass, secondary door with transom/bracketed lintel, three-part bay, narrow window, three-part window, narrow window; upper uniform smaller double-hung with 3-light upper sash. West: lobby windows then taller/narrower north-wing windows. East end: 3 upper windows. North end: concrete-block wall, 4 windows. Embedded exterior photos viewed; Photos PDF not digitized.

## Match decision / footprintProblem

REASSIGNED/EXPANDED, documented: index top candidate e845638d is only the SW-corner fragment (11.3x7.1 m, 80 m2, assumptive 12.5 m) of the L; second candidate 2bee35c8 (10.1x9.7 m) is the aligned north-end fragment of the north wing (same west wall line x=-94.31732). Neither alone is the hotel; east candidates a856a04c/87e36e9f are across the parking lot (modern fire-department building per nomination) and were rejected. Model uses BOTH e845+2bee as FOOTPRINTS, fills the missing middle/east south block from nomination bay evidence/photos (south facade ~21 m, 6 upper bays) and 69-ft north wing. footprintProblem too-small (fragmented/incomplete). Coordinator must add 2bee35c8 to index overture list. Anchor = e845 vertex-mean, unverified.

## Stages

1. Massing: footprint-locked volumes/roofs/towers/porches as evidenced.
2. Openings/features: regular rectangular/arched openings at documented bay counts.
3. Materials/refinement: bands/cornice/coursing/trim, palette below. Judged HELD (see JUDGE.md).
5. Fix round addressing judge's largest discrepancy (regular windows kept, wall `baseColorFactor` kept): canted SW corner made focal: larger temple entry + curved upper window, plinths/pilasters/entablature/larger pediment, deep pressed-metal cornice with explicit flat roofs behind it (no hip), three-light mullions in large south windows, wall lightened to worn yellow-over-dark-red [0.62, 0.42, 0.3, 1]; fragmented footprint kept too-small. Candidate = stage 5 (`rounds/stage-5.gltf`), held pending independent re-judge; scores above are stage-3 judge scores, not re-judged.

## Palette / heights

Dark-red iron-spot brick with worn yellow paint (muted red-tan wall), dark-green cast stone (trim darkened), pale kitchen vinyl, pressed-metal cornice. Eave 7.9 m, total 8.6 m (photo proportion). Wall [0.62, 0.42, 0.3, 1] (baseColorFactor set, texture brick), roof [0.32, 0.3, 0.28, 1], accent [0.2, 0.24, 0.28, 1].

## Gaps

- South-block east extent and L infill estimated from bays/photos because footprint is fragmented; neon Hotel Stuart sign not installed at nomination, not modelled; interior not modelled.
- Independent judge complete 2026-12-31 (see JUDGE.md); footprint verdict confirmed by judge.

## Independent judge (2026-12-31, did not sculpt)

**HELD** mean 2.70 — massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.0; footprint_problem `too-small`. Largest discrepancy: Identity feature — heavily decorated two-storey canted SW corner entrance with temple surround, pilasters, pediment and curved upper window — barely reads in render; hipped dark roof replaces flat roof behind wide ornate pressed-metal cornice, and footprint is fragmented (two fragments + estimated infill). Full review in `JUDGE.md`.

## Stage-5 fix (2026-12-31, held pending re-judge)

Canted SW corner made focal: larger temple entry + curved upper window, plinths/pilasters/entablature/larger pediment, deep pressed-metal cornice with explicit flat roofs behind it (no hip), three-light mullions in large south windows, wall lightened to worn yellow-over-dark-red [0.62, 0.42, 0.3, 1]; fragmented footprint kept too-small. Regular strip-built windows throughout (no bowtie/X/irregular-overlap regression); wall material carries `baseColorFactor`. Render `render.png` regenerated from stage-5 candidate. Not re-judged yet; verdict/scores remain stage-3 HELD.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.90 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.0); status `held`, publishable: false, footprint_problem: too-small. Prior stage-3 mean 2.70. See JUDGE.md Re-Judge for critique/fixes. No sculpt edits made by re-judge.
