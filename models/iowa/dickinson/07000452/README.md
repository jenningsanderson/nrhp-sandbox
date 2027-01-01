---
nrhp_ref: '07000452'
name: Antlers Hotel
state: iowa
county: Dickinson
city: Spirit Lake
address: 1703 Hill Ave.
gers_id: 4d870d0a-5955-46fc-b36d-eaa11940a3b8
status: held
held_reason: "Four fragments now joined with continuous parapet/cornice, limestone quoins, raised-basement openings and denser window rows; brown brick palette matches. West 13-window rows/arcade and grand portico not legible in provided render and stepped flat roofs remain crude - mean below pass."
footprint_problem: one-of-several
lon: -95.10192900
lat: 43.42509600
eave_height_m: 13.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000452
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: one-of-several
  held_reason: "Four fragments now joined with continuous parapet/cornice, limestone quoins, raised-basement openings and denser window rows; brown brick palette matches. West 13-window rows/arcade and grand portico not legible in provided render and stepped flat roofs remain crude - mean below pass."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.10192900
  lat: 43.42509600
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000aa622afd84c657c005c24eb16ab64540205f420587c657c005c24eb16ab64540205f420587c657c00ce71a6668b64540aa622afd84c657c00ce71a6668b64540aa622afd84c657c005c24eb16ab64540
publishable: false
---

# 07000452 - Antlers Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, no stage parameter). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos/drawings where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, stage-5 fix done, pending re-judge** (stage-3 judge scores in
front matter/JUDGE.md; no re-judge scores claimed).

## Evidence (nomination Section 7 read; photos/drawings viewed)

1902 Classical Revival, Wisconsin sand-molded natural/brown brick, limestone trim/quoins; north (Lake St, 124 ft) and west (Hill Ave, 68 ft) facades uniformly ornate, wrap-around veranda originally first two stories (wood posts on stone pillars, replaced 1928 brick veranda, later removed except entry canopy - not modelled as veranda); raised basement with retail/display windows, grand entrance west with wide stone stair, brick/wood portico, double doors+transom, five large second-storey windows with divided transoms flanking; upper west: 13 windows each of two uppermost stories, third-floor continuous round-arched arcade with brick drip moldings/stone capitals, second-story flat tops with soldier bands, elevated first floor six broader double sets between engaged brick pilasters; north same components, segmental arches, grouped outer trios; flat rubber roof, classical ornamental cornice; 1930 south addition red brick, 74x28 ft, corner piers with stone caps, recessed panels between 2nd/3rd windows, extends 16 ft west of original facade. Photos: corner view with veranda columns (nomination era), arched arcade detail, south/east plain brick elevations.

## Match decision / footprintProblem

Index GERS 4d870d0a is only a 78.1 m2 fragment (1.2 m from point); hotel evidently split across candidates a1495c63 (NW block), 14f6aeb7 (east strip), 115589eb (south block/addition) and 4d870d0a connector: one-of-several. Composite modelled from all four outlines relative to primary fragment's ring vertex-mean anchor (unverified); coordinator index should record all GERS. Combined extent ~38.6 m E-W matches documented 124 ft north facade.

footprint_problem: **one-of-several**

## Stages

1. Massing: Composite of 4 footprint fragments; raised basement+3 storeys, flat roof/parapet, arched arcade, west portico, south addition.
2. Openings/features: doors/windows/porches at nomination bay counts and photo rhythm, regular spacing.
3. Materials/refinement: foundation/beltcourse/cornice/brackets/chimneys/quoins as evidenced; palette below. Candidate was stage 3 at judge gate.
5. Judge fix (stage 5, HELD pending re-judge): four fragments joined into one massing (infill between NW block/east strip, central spine joining south addition/connector to north block, continuous parapet/cornice cap + brackets), west upper rows rebuilt to 13 windows with third-floor round-arched arcade pilasters, raised-basement retail windows west+north, grand west portico/stair enlarged, limestone quoins as stacked blocks, 1930 addition recessed panels + south/east window rows. All four fragment GERS already in sculpt.py FOOTPRINTS; index recording is coordinator's. footprint_problem one-of-several unchanged.

## Palette / heights

Wall [0.62, 0.48, 0.36, 1], roof [0.28, 0.27, 0.26, 1], accent [0.18, 0.22, 0.26, 1], texture brick.
Eave 13.6 m, total 14.6 m (documented dimensions where given, else photo proportion).

## Gaps

- Fragment gaps (courtyard/alleys) left open as in outlines; veranda absent per nomination removal, entry portico only; south addition vs original split approximated by fragment; signage lettering not modelled.
- Stage-5 fix done per JUDGE.md; independent re-judge still owed, status held until then (footprint problem unchanged, publishable: false).

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.10** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `one-of-several`, publishable:
false.

Four fragments now joined with continuous parapet/cornice, limestone quoins, raised-basement openings and denser window rows; brown brick palette matches. West 13-window rows/arcade and grand portico not legible in provided render and stepped flat roofs remain crude - mean below pass.
