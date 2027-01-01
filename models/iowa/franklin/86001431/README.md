---
nrhp_ref: '86001431'
name: "Wood, Herman, Round Barn"
state: iowa
county: Franklin
city: Iowa Falls vicinity
address: "US 65, Iowa Falls vicinity"
gers_id: 9b5b33ed-bd27-4676-b756-bf5850bfcdb2
status: held
held_reason: "independent re-judge mean 2.90 below pass bar / footprint fit 1.0; largest: Wrong-building footprint VERIFIED: matched bbox 4.4x3.7 m is a small outbuilding, not the 122 ft (37.2 m) diameter round barn in the nomination (90 ft is the VBD circle); barn modelled centred on NRHP point offset from anchor, fit fails outright. Roof disc overhangs/two-tone radial shading and silo is saturated red vs pale clay tile in NPS north photo."
footprint_problem: wrong-building
lon: -93.25051275
lat: 42.557576275
eave_height_m: 5.8
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001431
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 1.0}
  footprint_fit: 1.0
  footprint_problem: wrong-building
  held_reason: "independent re-judge mean 2.90 below pass bar / footprint fit 1.0; largest: Wrong-building footprint VERIFIED: matched bbox 4.4x3.7 m is a small outbuilding, not the 122 ft (37.2 m) diameter round barn in the nomination (90 ft is the VBD circle); barn modelled centred on NRHP point offset from anchor, fit fails outright. Roof disc overhangs/two-tone radial shading and silo is saturated red vs pale clay tile in NPS north photo."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.25051275
  lat: 42.557576275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000005b4645f7075057c07041b62c5f47454084d95fd1085057c0acfd42345f47454037f7fcd5085057c0e2444f255e4745400e64e2fb075057c011c9eb1c5e4745405b4645f7075057c07041b62c5f474540
  bbox: [-93.2505393, 42.5575596, -93.2504862, 42.5575929]
publishable: false
---

# 86001431 - Wood, Herman, Round Barn

Bespoke sculpting script `sculpt.py` (clean, no arguments, writes
`candidate.gltf` beside itself; candidate = stage 5). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf`
(judge fix round; stage 4 was the judge gate, no geometry). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held — stage-5 fix done, awaiting independent re-judge**
(quality scores in front matter are the stage-3 judge's; not re-scored here).
NPS Text+Photos fetched cache-first into iowa-2026-12-31/nps-cache,
sequential paced, no 429; Section 7 read, photos viewed.

## Evidence

1916 true-round Iowa/King barn, vitrified clay-tile exterior wall, 122 ft diameter rolled-asphalt flat roof suspended by cables from central silo, roof under 20 ft high, central 20 ft diameter clay-tile silo 60 ft high rising above roof, flat-roofed variation. Photo (north view): very low wide disc roof, small square windows around tile wall, large north door + pedestrian door, tall pale silo with flat top.

## Match decision / footprintProblem

Index GERS kept, footprintProblem wrong-building: matched 4.4x3.7 m / 15.3 m2 polygon 16.4 m from NRHP point is a small outbuilding, not the 37.2 m diameter round barn; barn modelled centred on NRHP point offset NW of vertex-mean anchor. Anchor unverified, rematch needed.

## Stages

1. Massing: evidenced volumes/roof forms as in `sculpt.py` massing().
2. Openings/features: doors/windows/bays at nomination/photo counts, regular
   rectangles/arches/Gothic/discs, no irregular overlap.
3. Materials/refinement: bands/cornices/foundation/trim, palette wall
   [0.55,0.32,0.22,1], roof [0.25,0.24,0.23,1], accent [0.15,0.16,0.18,1], texture
   brick. Eave 5.8 m, total 18.3 m.
   Candidate was stage 3 at the judge gate.
4. Judge gate (JUDGE.md): HELD, scores in front matter.
5. Fix round: roof flattened to a single flat disc plane (5.4-5.68 m), silo in wall clay-tile material with trim coursing rings, 12 suspension cables from silo (15.8 m) to roof edge added. Footprint wrong-building rematch/re-anchor remains coordinator's; status stays held.
   Candidate = stage 5 (`rounds/stage-5.gltf`), re-rendered (`render.png`),
   held awaiting independent re-judge.

## Gaps

Unseen elevations regularised from text/photo rhythm; exact bay counts,
heights (where nomination gives none) from photo proportion; footprint
problem above limits placement/fit until coordinator rematch/judge.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf == rounds/stage-5.gltf (md5 aa6bbfbb); render.png post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.0
- footprint fit: 1.0
- mean: 2.90
- verdict: HELD
- footprint_problem: wrong-building

Largest discrepancy: Wrong-building footprint VERIFIED: matched bbox 4.4x3.7 m is a small outbuilding, not the 122 ft (37.2 m) diameter round barn in the nomination (90 ft is the VBD circle); barn modelled centred on NRHP point offset from anchor, fit fails outright. Roof disc overhangs/two-tone radial shading and silo is saturated red vs pale clay tile in NPS north photo.

Regression/detail pass: Flat disc roof, 12 suspension cables, small square windows, large door and 20 ft dia./60 ft silo retained; regular openings.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
