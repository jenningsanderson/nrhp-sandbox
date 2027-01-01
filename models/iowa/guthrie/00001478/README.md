---
nrhp_ref: '00001478'
name: All Saints Catholic Church
state: iowa
county: Guthrie
city: Stuart
address: 420 N. Fremont
gers_id: 3693c913-a352-40db-a6da-67080d02aa51
status: held
held_reason: "independent re-judge mean 3.30 below bar / footprint none; see JUDGE.md Re-Judge"
footprint_problem: none
lon: -94.3173906
lat: 41.5070536
eave_height_m: 12.8
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001478
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-7 stage-5 HELD; see JUDGE.md Re-Judge"
  footprint_problem: none
  held_reason: "independent re-judge mean 3.30 below bar / footprint none; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.3173906
  lat: 41.5070536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (geometry supplied for wave)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b00000083c30b22529457c0d5b0df13ebc044403ac95697539457c005357c0bebc044409ad18f86539457c0aa6400a8e2c04440efe192e34e9457c04b5cc7b8e2c04440d89fc4e74e9457c03e7ac37de4c044406d37c1374d9457c00ef62686e4c0444056f5f23b4d9457c0124bcadde7c044404feacbd24e9457c042cf66d5e7c044404feacbd24e9457c06571ff91e9c0444083c30b22529457c094f59b89e9c0444083c30b22529457c0d5b0df13ebc04440
  bbox: [-94.3176040649414, 41.50691604614258, -94.31719970703125, 41.50717544555664]
publishable: false
---

# 00001478 - All Saints Catholic Church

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

1908-10, Italian Renaissance/Byzantine, Greek-cross plan, hand-carved Bedford limestone, walls 42 ft (12.8 m) peaking 55 ft (16.8 m) over sanctuary windows, 8,000 sq ft/level. Central copper dome 43 ft diameter/90 ft high destroyed in 1995 arson (roof largely gone, drum/steel frame remained); two circular east front towers 15 ft diameter, 64 ft, sheet-copper domes (north survives, south lost); curved walls behind Mary/Joseph/main altars with copper domes; stylized columns with Grecian capitals at nearly every corner; raised arch over three large stained-glass windows on north and south walls; copper eaves; ceramic tile roof. North/winter chapel 25x34 ft, four green marbleized windows, supporting 45 ft x 10 ft square bell tower; 60 ft chimney at chapel south edge; 1908 cornerstone NE. Photos show historic domed form and post-fire state; model follows post-fire nomination state.

## Match decision / footprintProblem

Index candidate kept: point in footprint, 32.4x28.4 m, 684 m2 vs 8,000 sq ft/level (743 m2) incl. east chapel wing 8.6x11.4 m vs chapel 25x34 ft. No reassignment; footprintProblem none. Anchor vertex-mean, unverified.

## Stages

1. Massing: footprint-locked volumes/roofs/towers/porches as evidenced.
2. Openings/features: regular rectangular/arched openings at documented bay counts.
3. Materials/refinement: bands/cornice/coursing/trim, palette below. Judged HELD (see JUDGE.md).
5. Fix round addressing judge's largest discrepancy (regular windows kept, wall `baseColorFactor` kept): large stained-glass triplet relocated to exposed N/S wall east of curved apse (stage-3 triplet was hidden behind apse) under raised arch band + matching west large window, enlarged rose with spokes, tile roofs shortened to stop at open fire-lost drum (no planes crossing it, lost domes stay lost), square bell tower enlarged with corner columns/belfry arches/cap band. Candidate = stage 5 (`rounds/stage-5.gltf`), held pending independent re-judge; scores above are stage-3 judge scores, not re-judged.

## Palette / heights

Pale Bedford limestone, verdigris copper domes/eaves (trim), reddish ceramic tile roof remnants, blue-green stained glass. Eave 12.8 m, total 19.5 m (surviving north tower dome; lost central dome was 27.4 m). Wall [0.8, 0.76, 0.68, 1] (baseColorFactor set, texture stone), roof [0.45, 0.3, 0.22, 1], accent [0.2, 0.35, 0.45, 1].

## Gaps

- Central dome/roof modelled fire-damaged/open per nomination photos, not restored; interior, statuary, ramp not modelled; apse/tower placement regularised within footprint.
- Independent judge complete 2026-12-31 (see JUDGE.md); footprint verdict confirmed by judge.

## Independent judge (2026-12-31, did not sculpt)

**HELD** mean 3.20 — massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 4.0; footprint_problem `none`. Largest discrepancy: Large stained-glass triplets under raised arches on north/south walls and rose windows are absent/slit-like; brown roof planes cut chaotically across the open central drum and the square bell tower over the north chapel does not read. Full review in `JUDGE.md`.

## Stage-5 fix (2026-12-31, held pending re-judge)

Large stained-glass triplet relocated to exposed N/S wall east of curved apse (stage-3 triplet was hidden behind apse) under raised arch band + matching west large window, enlarged rose with spokes, tile roofs shortened to stop at open fire-lost drum (no planes crossing it, lost domes stay lost), square bell tower enlarged with corner columns/belfry arches/cap band. Regular strip-built windows throughout (no bowtie/X/irregular-overlap regression); wall material carries `baseColorFactor`. Render `render.png` regenerated from stage-5 candidate. Not re-judged yet; verdict/scores remain stage-3 HELD.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.30 (massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0); status `held`, publishable: false, footprint_problem: none. Prior stage-3 mean 3.20. See JUDGE.md Re-Judge for critique/fixes. No sculpt edits made by re-judge.
