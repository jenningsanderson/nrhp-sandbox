---
nrhp_ref: '91001829'
name: "Boehmler, H. E., House"
state: iowa
county: Franklin
city: Hampton
address: "105 2nd St. SE., Hampton"
gers_id: 952f5429-f2c3-470b-b7db-d02dce74c3d2
status: held
held_reason: "independent re-judge mean 3.30 below pass bar / footprint fit 2.5; largest: Footprint 15.8x32.4 m merges house, south wing, arbor/screen wall and garage, so fit is below bar though point-in-footprint; low hipped clay-tile roof still dominates the massing vs NPS photos and garage/screen-wall connection is simplified."
footprint_problem: too-big
lon: -93.20526808333334
lat: 42.74057452777778
eave_height_m: 7.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001829
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "independent re-judge mean 3.30 below pass bar / footprint fit 2.5; largest: Footprint 15.8x32.4 m merges house, south wing, arbor/screen wall and garage, so fit is below bar though point-in-footprint; low hipped clay-tile roof still dominates the massing vs NPS photos and garage/screen-wall connection is simplified."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.20526808333334
  lat: 42.74057452777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000130000005fd218ad234d57c01816ed3bd05e4540ca1242ac234d57c0c58d5bcccf5e454011d61066244d57c0728f00c9cf5e4540d619845e244d57c0df09acd2cc5e454070c74043244d57c073c982d3cc5e4540a04bdd3a244d57c0633cef6bc95e4540f97c3958244d57c0cf7c186bc95e45403b3eb555244d57c017010462c85e4540e8fa3e1c244d57c0abc0da62c85e4540ca9c7818244d57c09a5b21acc65e4540b9c49107224d57c000975bb5c65e4540a182c30b224d57c005f23680c85e45404204c188224d57c0db72897ec85e4540bf81c98d224d57c04565c39aca5e45408a71a36d214d57c057a2a2a0ca5e454013109370214d57c02189a8d3cb5e45407e0ba139214d57c04a0856d5cb5e4540d725f444214d57c0660f5949d05e45405fd218ad234d57c01816ed3bd05e4540
  bbox: [-93.2053466, 42.740438, -93.2051529, 42.7407314]
publishable: false
---

# 91001829 - Boehmler, H. E., House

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

1915 Prairie School two-story rough brown brick house, solid rectangular main block, low hipped clay-tile roof with wide overhanging enclosed soffits, symmetrical facade around central one-story projecting entrance portal with gabled roof repeated over dormer above, banded window groupings (wide fixed centre flanked by narrow double-hung), limestone belt courses at basement/first floor and as continuous second-floor sill under eaves, white-painted wood fascia/soffits, small two-story south wing sun parlor/sleeping porch with banded casements, arbor/screen wall of brick piers+low wall+wood fence connecting to matching gabled garage, small later west garage not in front view. Photos viewed.

## Match decision / footprintProblem

Index GERS retained (point-in-footprint) but footprintProblem too-big: 15.8x32.4 m / 411.3 m2 polygon merges house, south wing, screen/arbor and garage (2 contributing buildings); main house + south wing + garage mass modelled within outline. Anchor unverified.

## Stages

1. Massing: evidenced volumes/roof forms as in `sculpt.py` massing().
2. Openings/features: doors/windows/bays at nomination/photo counts, regular
   rectangles/arches/Gothic/discs, no irregular overlap.
3. Materials/refinement: bands/cornices/foundation/trim, palette wall
   [0.45,0.3,0.2,1], roof [0.5,0.28,0.18,1], accent [0.18,0.22,0.26,1], texture
   brick. Eave 7.4 m, total 9.4 m (stage-5; stage-3 total 9.6 m).
   Candidate was stage 3 at the judge gate.
4. Judge gate (JUDGE.md): HELD, scores in front matter.
5. Fix round: main and wing hip roofs lowered (8.7/8.0 m) with wider overhanging soffits, wider entrance portal with taller gable and larger dormer, banded window groups widened (1.95 m centre, 0.85 m flanks), limestone belt/sill courses made bolder, arbor piers capped with wood fence rails and coped screen wall to garage. Footprint too-big split/redraw remains coordinator's; status stays held.
   Candidate = stage 5 (`rounds/stage-5.gltf`), re-rendered (`render.png`),
   held awaiting independent re-judge.

## Gaps

Unseen elevations regularised from text/photo rhythm; exact bay counts,
heights (where nomination gives none) from photo proportion; footprint
problem above limits placement/fit until coordinator rematch/judge.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf == rounds/stage-5.gltf (md5 c036ebf6); render.png post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 2.5
- mean: 3.30
- verdict: HELD
- footprint_problem: too-big

Largest discrepancy: Footprint 15.8x32.4 m merges house, south wing, arbor/screen wall and garage, so fit is below bar though point-in-footprint; low hipped clay-tile roof still dominates the massing vs NPS photos and garage/screen-wall connection is simplified.

Regression/detail pass: Lowered hip roofs/wider soffits, portal+dormer gables, banded window groups and limestone belt/sill courses retained; regular banded openings.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
