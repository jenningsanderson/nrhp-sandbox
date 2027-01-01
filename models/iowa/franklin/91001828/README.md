---
nrhp_ref: '91001828'
name: "Franklin County G. A. R. Soldiers' Memorial Hall"
state: iowa
county: Franklin
city: Hampton
address: "3 Federal St. N., Hampton"
gers_id: 6170cb81-00ea-4da4-ab69-53b2ed4e8695
status: held
held_reason: "independent re-judge mean 2.90 below pass bar / footprint fit 1.5; largest: Wrong-building footprint VERIFIED: matched bbox 32.3x32.1 m / 882 m2 is a large neighbouring mass, not the small octagonal hall (model extent 14.1x13.3 m) centred on the NRHP point offset from anchor, so fit fails. Octagon reads as cross-gable house in render; Union soldier still small, west cross/'1889 Memorial Hall' inset not legible from render view."
footprint_problem: wrong-building
lon: -93.20705959
lat: 42.74118174
eave_height_m: 4.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001828
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 1.5}
  footprint_fit: 1.5
  footprint_problem: wrong-building
  held_reason: "independent re-judge mean 2.90 below pass bar / footprint fit 1.5; largest: Wrong-building footprint VERIFIED: matched bbox 32.3x32.1 m / 882 m2 is a large neighbouring mass, not the small octagonal hall (model extent 14.1x13.3 m) centred on the NRHP point offset from anchor, so fit fails. Octagon reads as cross-gable house in render; Union soldier still small, west cross/'1889 Memorial Hall' inset not legible from render view."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.20705959
  lat: 42.74118174
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b0000002ef53d343d4d57c0382adc97d85e45403a1625323d4d57c0bce9961de25e45401b2554153f4d57c051a96d1ee25e4540e684bf153f4d57c05d29159ee15e45405cf40478414d57c0f2e8eb9ee15e45405cf40478414d57c052256f25e05e4540c77ce5e6404d57c052256f25e05e454091dc50e7404d57c029da0bbbde5e454019fca2a9434d57c05359b9bcde5e4540437b50ab434d57c08b28379bd85e45402ef53d343d4d57c0382adc97d85e4540
  bbox: [-93.2072552, 42.7409849, -93.2068601, 42.7412756]
publishable: false
---

# 91001828 - Franklin County G. A. R. Soldiers' Memorial Hall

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

1889 single-story brick Gothic Revival/Octagon Mode hall on limestone foundation, octagonal shape with four projecting crossed gables on alternating sides, steeply pitched shingled roof, white zinc painted Union soldier statue on octagonal pedestal where eight sides meet, decorative white wooden roof cresting, broad simple white gable trim/cornices, east+south gable ends tall Gothic-arch windows with foil windows above, west vestibule entry Gothic arch over door with stone cross + '1889 Memorial Hall' inset, north gable chimney no windows, entrance faces west toward courthouse. Photos: exterior views + Gothic stained-glass details viewed.

## Match decision / footprintProblem

Index GERS kept, footprintProblem wrong-building: matched 32.3x32.1 m / 882.3 m2 polygon south of NRHP point is a large neighbouring/commercial mass, not the small octagonal hall; hall modelled centred on NRHP point offset north of vertex-mean anchor. Anchor unverified, rematch needed.

## Stages

1. Massing: evidenced volumes/roof forms as in `sculpt.py` massing().
2. Openings/features: doors/windows/bays at nomination/photo counts, regular
   rectangles/arches/Gothic/discs, no irregular overlap.
3. Materials/refinement: bands/cornices/foundation/trim, palette wall
   [0.48,0.22,0.17,1], roof [0.28,0.27,0.26,1], accent [0.2,0.24,0.3,1], texture
   brick. Eave 4.6 m, total 11.2 m (stage-5; stage-3 total 10.2 m).
   Candidate was stage 3 at the judge gate.
4. Judge gate (JUDGE.md): HELD, scores in front matter.
5. Fix round: Union soldier enlarged/modelled as a figure (legs/coat, torso, head/cap, rifle) on a larger octagonal pedestal, white cresting with finials along both cross-gable ridges, stone cross + inset panel on west gable, wider west Gothic entry, larger foil windows. Footprint wrong-building rematch/re-anchor remains coordinator's; status stays held.
   Candidate = stage 5 (`rounds/stage-5.gltf`), re-rendered (`render.png`),
   held awaiting independent re-judge.

## Gaps

Unseen elevations regularised from text/photo rhythm; exact bay counts,
heights (where nomination gives none) from photo proportion; footprint
problem above limits placement/fit until coordinator rematch/judge.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf == rounds/stage-5.gltf (md5 a121850c); render.png post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.0
- openings/bays: 3.0
- features: 3.5
- materials/color: 3.5
- footprint fit: 1.5
- mean: 2.90
- verdict: HELD
- footprint_problem: wrong-building

Largest discrepancy: Wrong-building footprint VERIFIED: matched bbox 32.3x32.1 m / 882 m2 is a large neighbouring mass, not the small octagonal hall (model extent 14.1x13.3 m) centred on the NRHP point offset from anchor, so fit fails. Octagon reads as cross-gable house in render; Union soldier still small, west cross/'1889 Memorial Hall' inset not legible from render view.

Regression/detail pass: White cresting/finials, foil windows, Gothic-arch windows and octagonal pedestal retained; regular Gothic openings.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
