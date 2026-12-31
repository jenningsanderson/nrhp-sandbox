---
nrhp_ref: '76001953'
name: St. Luke's Episcopal Church
state: wyoming
county: Johnson
city: Buffalo
address: 178 S. Main
gers_id: 42092edf-7a07-4a4d-bacc-ad27717554f8
status: held
lon: -106.69809175
lat: 44.3443968375
eave_height_m: 3.9
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001953.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001953.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001953
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; merged parish-complex footprint; nave portion estimated,
    parish masses unmodelled
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.69809175
  lat: 44.3443968375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000009000000b4cbb73eacac5ac09a6e23af182c4640b9b601e9acac5ac075722b291c2c46408d98d9e7b1ac5ac03a048e041a2c464076a4faceafac5ac07b325aa20e2c4640c5d44cadadac5ac0f290ce650f2c4640774e0efaadac5ac04bbcf20f112c46400e4b033faaac5ac0142d2faf122c464043893b83abac5ac00b1060ec182c4640b4cbb73eacac5ac09a6e23af182c4640
  bbox:
  - -106.6983585
  - 44.3441966
  - -106.697891
  - 44.3446094
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; merged parish-complex footprint; nave portion estimated, parish
  masses unmodelled
---

# 76001953 - St. Luke's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Section 7/8 read; Photo 1 (east front) viewed, Photo 2 interior. 1889 red-brick Gothic Revival, hall added on south side pre-WWI, flat pointed arches, exposed chamfered framework around narthex, bull's-eye window, steeple askew to main axis surmounted by Celtic cross, dormers lighting nave, stained glass. Photo: steep diamond-shingle roof, white pointed-arch narthex porch, open belfry with bells, two south dormers, brick chimney at west, front buttresses.

## Match decision

Top candidate 42092edf-7a07-4a4d-bacc-ad27717554f8 "St. Luke's Episcopal Church" v1 accepted: exact name, point-in-footprint, score 115.0. footprintProblem: 1026.8 m2 outline merges church + south hall + later parish buildings north/south/west; historic nave modelled in NE portion in 15-degree frame (front u=12.7, NRHP point inside nave), south hall modelled, remaining merged masses NOT modelled, split estimated from photo proportions - coordinator to record footprintProblem. Anchor unverified.

## Stages

1. Massing: brick nave + steep gable roof, south hall, white narthex porch, offset steeple base/belfry/spire. 2. Openings: bull's-eye, pointed porch doorway, nave/hall pointed windows, dormers, belfry arches. 3. Materials/refinement: Celtic cross, plinth, buttresses, chimney, steps. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Red brick, dark diamond-shingle roof, white narthex/belfry trim, blue-grey stained glass. Eave 3.9 m, ridge 8.8 m, cross top 14.2 m (photo proportion).

## Gaps

- Merged parish masses unmodelled; nave/hall split estimated; narthex chamfered framework approximated; dormer windows simplified.
- Anchor unverified (footprint ring vertex-mean).

## Stage 5 fix round (pending re-judge)

Steeple rebuilt on the front ridge, slightly askew (centre v=5.35 vs ridge 5.05): flared shingled skirt, open belfry (dark void, corner posts, two bells), steep narrow spire, large Celtic cross with ring, total 15.2 m. White narthex porch with wide pointed-arch door and diagonal chamfered-framework braces; enlarged bull's-eye with white ring in the dark shingled front gable plus small white cross below (Photo 1); red dormer boxes replaced with white-fronted pointed dormers; chimney pot. Regression check: nave/hall massing, window rhythm and buttresses unchanged. Still COMPLEX-PARTIAL: merged-footprint parish masses unmodelled, nave/hall split estimated.

Candidate = stage 5 (`rounds/stage-5.gltf`, identical to `candidate.gltf`); render.png re-rendered from the nomination photo viewpoint. Awaiting independent re-judge; stage-3 HELD scores in JUDGE.md stand until then.

## Judge reviews

# Independent Judge — 76001953 St. Luke's Episcopal Church (stage 3)

Judge: independent, not sculptor, very critical. Evidence: nomination Section 7/8 + Photo 1 (east front) in NPS cache; stage-3 `render.png`. Triangulation/render artifacts not scored as geometry. Pass bar (SKILL.md): mean ≥3.5, no category <3, footprint ≥3.

| Category | Score /5 |
|---|---:|
| Massing/Roof | 3.5 |
| Openings/Bays | 3.0 |
| Features | 3.0 |
| Materials/Color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.1** |

Verdict: HELD

## Largest discrepancy
Steeple and narthex — the two features Section 8 singles out. Photo 1: steeple askew to the main axis, open belfry with bells, steep diamond-shingle spire surmounted by a large Celtic cross; below, a white pointed-arch narthex porch with exposed chamfered framework, bull's-eye window above it in the steep gable. Render: bulky brick steeple base, squat wide pyramid spire, token cross, askew placement not evident; narthex is a flat white triangle with a narrow blue door, bull's-eye undersized. South dormers are red boxes, not white-framed pointed dormers lighting the nave.

Identity flag: OK with reservations — steep roof, red brick, south hall, bull's-eye and cross do suggest St. Luke's, but the askew steeple/Celtic cross and white narthex must read at map scale. Footprint is a 1,027 m² merge (church + south hall + later parish masses); modelled nave/hall split is estimated and remaining masses are absent, hence footprint <3.

## Fixes (numbered, in priority order)
1. Rebuild steeple: offset/askew placement explicit, open belfry with bells/void, steep narrow spire in diamond shingle, large Celtic cross on top.
2. Rebuild white narthex porch: pointed-arch opening, chamfered exposed framework panels flanking, steps; enlarge/centre the bull's-eye window above it in the gable.
3. Replace red dormer boxes with white-framed pointed dormers (two on south roof slope per Photo 1) with dark glazing.
4. Sharpen flat pointed-arch nave/hall windows with white trim and stained glass; keep buttresses and west brick chimney, check chimney cap.
5. Flag/model the unmodelled merged parish masses and the estimated nave/hall split in index/README quality fields; do not imply full-footprint coverage.
6. Re-render from Photo 1 viewpoint (east/southeast) for re-judge.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical. Evidence: SKILL.md judge loop, README, prior JUDGE.md, stage-5 `render.png`, `sculpt.py`, cached NPS Photo 1 / Section 7-8 summary. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 2e365dd9...). Triangulation not scored; floating/shard-like dormer and narthex forms present in geometry are scored.

Identity flag: complex-partial (exact-named church, but 1026.8 m2 merged footprint includes south hall + later parish masses; remaining merged masses unmodelled and nave/hall split estimated). Principal complex coverage is incomplete, so PASS is barred regardless of nave quality.

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5 fails; no category <3, but footprint 2.5 <3 fails. Ship with honest quality/complex-partial flag noted.

## Largest remaining discrepancy
The steeple/narthex/dormer identity group still does not read cleanly: the belfry/spire sit as a detached cap above the ridge with the askew offset barely legible, the white narthex is a flat triangular screen with a diagonal blue door shard rather than a projecting gabled porch with chamfered framework, and the two south dormers are white shards poking through the roof slope rather than small gabled dormers with cheeks, roofs and pointed windows as in Photo 1. The blank south-hall wall also dominates the render.

Comparison vs stage 3 (mean 3.1, HELD): stage-5 mean 3.1, essentially unchanged overall — cross/bull's-eye improved, dormer/narthex form regressed or remained shard-like. Prior fixes: (1) askew steeple/open belfry/bells/steep spire/large Celtic cross — partly addressed; cross/belfry present, base integration and askew legibility weak. (2) white narthex porch/chamfered framework/bull's-eye — bull's-eye addressed, porch/framework not addressed in form. (3) white-framed pointed dormers — attempted, not addressed (shards). (4) pointed nave/hall windows/buttresses/chimney — partly addressed; hall elevation blank, chimney pot present. (5) flag unmodelled merged masses/split — addressed in README/sculpt flag, masses still unmodelled. (6) east/southeast re-render — addressed.

Regression/detail check: nave window rhythm is regular where visible; no added irregular openings. Silhouette/detail check fails on dormers, narthex diagonal door, steeple base flare integration, and oversized chimney relative to roof. Celtic cross and small white cross are documented and legible; no signage issue.

Concrete next fixes: integrate a shingled flared steeple base into the front ridge with explicit askew offset, rebuild narthex as projecting white gabled porch with vertical pointed dark doorway and chamfered side panels, rebuild both south dormers as proper gabled dormers, add hall openings/evidence or explicitly model/flag remaining parish masses, slim chimney; re-render east front.
