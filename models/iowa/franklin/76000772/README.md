---
nrhp_ref: '76000772'
name: "Franklin County Courthouse"
state: iowa
county: Franklin
city: Hampton
address: "Central Ave. and 1st St. NW, Hampton"
gers_id: 364fd340-439b-445e-9057-6a091dc8fdcb
status: held
held_reason: "independent re-judge mean 2.90 below pass bar / footprint fit 2.0; largest: Matched polygon is only a 26.3x7.1 m central strip of the 102x76 ft courthouse, so fit fails; stepped dome is oversized/bulbous vs the small domed clock cupola in the NPS photo and Blind Justice remains a tiny finial-like figure, south porch still small."
footprint_problem: too-small
lon: -93.20902915
lat: 42.74137861666667
eave_height_m: 12.0
total_height_m: 40.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000772
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "independent re-judge mean 2.90 below pass bar / footprint fit 2.0; largest: Matched polygon is only a 26.3x7.1 m central strip of the 102x76 ft courthouse, so fit fails; stepped dome is oversized/bulbous vs the small domed clock cupola in the NPS photo and Blind Justice remains a tiny finial-like figure, south porch still small."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.20902915
  lat: 42.74137861666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000070000004b033faa614d57c0447fb273e45e45407d7fdeaf5d4d57c06dfe5f75e45e4540123fb5b05d4d57c0ef32688de65e454099a0866f614d57c072b55f88e65e4540865d6ff6624d57c0b476db85e65e4540bcfd03f6624d57c0afbfdb72e45e45404b033faa614d57c0447fb273e45e4540
  bbox: [-93.2091652, 42.7413467, -93.2088432, 42.7414109]
publishable: false
---

# 76000772 - Franklin County Courthouse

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

1890-91 Romanesque Revival, massive red brick+limestone, 102x76 ft, central tower 133 ft, battered rusticated high stone foundation, two stories+attic, machicolated cornice, circular corner features of four central pavilions with parapeted gables and carved stone, clusters of circular chimneys, 1st-floor rectangular windows with rusticated stone surrounds, 2nd/attic stone circular+segmental arches, stone south porch Richardsonian bulk, hipped slate roof, domed clock tower iron-framed pressed metal with clock faces four sides, four classical figures at tower corners, Blind Justice originally atop dome. Photos viewed: south/east elevations with stone porch, tower, statue.

## Match decision / footprintProblem

Index GERS kept, footprintProblem too-small: matched 26.3x7.1 m / 186.1 m2 polygon is only a central strip segment of the segmented courthouse footprint; full 31.1x23.2 m courthouse modelled centred on that strip. Anchor unverified.

## Stages

1. Massing: evidenced volumes/roof forms as in `sculpt.py` massing().
2. Openings/features: doors/windows/bays at nomination/photo counts, regular
   rectangles/arches/Gothic/discs, no irregular overlap.
3. Materials/refinement: bands/cornices/foundation/trim, palette wall
   [0.5,0.24,0.18,1], roof [0.32,0.34,0.38,1], accent [0.18,0.2,0.24,1], texture
   brick. Eave 12.0 m, total 40.5 m.
   Candidate was stage 3 at the judge gate.
4. Judge gate (JUDGE.md): HELD, scores in front matter.
5. Fix round: stepped-profile dome replacing the conical spire, enlarged four clock faces and belfry arches, Blind Justice modelled as a figure with head, scales beam and pans, enlarged tower corner figures, Richardsonian south porch articulated (wall-material mass, rusticated bands, three arches, corner columns, porch gable). Footprint too-small rematch remains coordinator's; status stays held.
   Candidate = stage 5 (`rounds/stage-5.gltf`), re-rendered (`render.png`),
   held awaiting independent re-judge.

## Gaps

Unseen elevations regularised from text/photo rhythm; exact bay counts,
heights (where nomination gives none) from photo proportion; footprint
problem above limits placement/fit until coordinator rematch/judge.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf == rounds/stage-5.gltf (md5 de5fe862); render.png post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.0
- openings/bays: 3.0
- features: 3.0
- materials/color: 3.5
- footprint fit: 2.0
- mean: 2.90
- verdict: HELD
- footprint_problem: too-small

Largest discrepancy: Matched polygon is only a 26.3x7.1 m central strip of the 102x76 ft courthouse, so fit fails; stepped dome is oversized/bulbous vs the small domed clock cupola in the NPS photo and Blind Justice remains a tiny finial-like figure, south porch still small.

Regression/detail pass: Clock faces/belfry arches, corner turrets, chimneys and rusticated foundation retained; regular window rhythm, no irregular openings.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
