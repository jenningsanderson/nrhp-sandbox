---
nrhp_ref: 80000383
name: Town Hall and Courthouse
state: new-hampshire
county: sullivan
city: Newport
address: 20 Main St.
gers_id: cc397e97-8417-4746-a58d-8a11fba57270
overture_version: 2
status: held
lon: -72.17263452857142
lat: 43.36464275714286
eave_height_m: 9.0
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000383
sculpt: sculpt.py
anchor:
  lon: -72.17263452857142
  lat: 43.36464275714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000290fc1270c0b52c0b982b751aeae45405193cfe1100b52c0913d8c5aabae4540a5ae6b6a0f0b52c06974626aa6ae45402b4cdf6b080b52c0e4839ecdaaae45404ec065040a0b52c08854072fb0ae454018bbd80f0c0b52c035b808e7aeae4540290fc1270c0b52c0b982b751aeae4540
  bbox:
  - -72.1729054
  - 43.3644536
  - -72.172389
  - 43.3647517
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (sullivan-2): identity re-root credible to GERS cc397e97-8417-4746-a58d-8a11fba57270
  ''Newport Opera House'' resolving duplicate ab7f5d08 (73000178); reoriented 37.6m
  depth overflows cc397e97 outline, footprint fit 2 (JUDGE)'
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (sullivan-2): identity re-root credible to GERS
    cc397e97-8417-4746-a58d-8a11fba57270 ''Newport Opera House'' resolving duplicate
    ab7f5d08 (73000178); reoriented 37.6m depth overflows cc397e97 outline, footprint
    fit 2 (JUDGE)'
  sculptor_agent: 1e897fb9-cf34-4ff7-bda3-e7da043dc180
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000383 — Town Hall and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

2.5-story brick, central projecting clock/bell tower with pyramidal hip roof and clock dormers, centre entry portico on square brick columns with deck balustrade; 1st paired 4/4 sash segmental arches, 2nd paired 6/6 round-arch transoms; rusticated pilasters lower half, corbel-table cornices. Photo 1 viewed: tower louvered triple arches, tall arched windows, hip roof, two side chimneys.

## Match decision (stage-5 re-root, duplicate resolved)

Duplicate GERS `ab7f5d08-8a2b-46ff-aa86-aa89de38a6a1` 'The Old Courthouse' is
73000178 Sullivan County Courthouse (1825-26, Court Sq.), not this building.
80000383 Town Hall and Courthouse, 20 Main St., is the 1886 Newport Opera
House (NRHP coords 43.3646,-72.1727). Re-rooted to GERS
`cc397e97-8417-4746-a58d-8a11fba57270` v2 'Newport Opera House', 701.7 m²,
2 floors, OpenStreetMap; 37.6x18.3 m block with NW tower projection matches
opera-house depth and projecting clock tower. Rejected the 399 m² unnamed
low block south (`b282df49`, h3.87 m, no tower/name — not this building) and
`d43be2d2` 'Newport Town Hall' 424 m² north (later town hall).
Anchor = footprint ring vertex-mean (-72.17263452857142, 43.36464275714286),
never the NRHP point (-72.17216597499998, 43.36429793600007).
NOTE: county index.yaml still carries the old duplicate GERS for this ref and
must be updated to cc397e97 by the coordinator (fix brief: building dirs only).

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.6x18.3 m opera-house block, hip roof,
   projecting tower at the footprint's NW projection (frame u at 23.4°).
2. Openings/features: paired arched sash, tower entry/arch, louvered triple
   belfry arches on three tower sides, clock dormers on all four slopes.
3. Refinement: corbel cornices, rusticated front pilasters, string course,
   portico on square brick columns with deck balustrade, chimneys.
   documented; lettering not modelled.

Heights eave 9.0 m / total 21.0 m (tower) from 2.5-story brick form + Photo 1 proportions; main hip ridge ~12.4 m.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, after HELD judge verdict): resolved duplicate GERS by re-rooting from ab7f5d08 (73000178 Old Courthouse) to cc397e97 Newport Opera House (see Match decision); square brick portico columns (were round), clock dormers/discs on all four tower slopes, louvered triple belfry arches on front and both tower sides, rusticated pilasters as individual piers. Tower sits at the footprint's NW projection, offset from the enlarged block's centre.
6. Fix (stage-6, re-judge HELD 3.20): massing reoriented — tower central on the short (18.3 m) Main St facade with one paired arched bay each side, long 37.6 m auditorium depth behind with regular paired side rhythm; portico/clock dormers/belfry/pilasters carried over centred. Merged footprint identity remains held; county index GERS update still owed by coordinator.

## Judge reviews

# Judge review — 80000383 Town Hall and Courthouse
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Resolve the duplicate GERS claim: identical footprint to 73000178 Sullivan County Courthouse; the rejected 397 m2 block south may be this building.
footprintProblem: unsure-match

Central projecting clock/bell tower with pyramidal roof, entry portico with deck balustrade, tall arched paired windows and hip roof match Photo 1 ingredients.
Clock dormer is a single front disc; side clock faces and louvered triple belfry arches simplified to three arches on front only.
Portico columns are round, nomination says square brick columns; rusticated pilasters reduced to a band plus boxes.
Footprint identity is contradicted by the duplicate claim, so fit cannot pass until rematched.

## Re-judge after stage 5
Re-judge scores: 2/3/4/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Reorient massing: tower must be central on the short Main St facade with long auditorium depth behind, not offset on a 37.6 m front.
footprintProblem: merged
Identity re-root is credible: cc397e97 is named 'Newport Opera House', 2 floors/entertainment, at 20 Main St cluster, resolving duplicate ab7f5d08='The Old Courthouse' (73000178); rejected d43be2d2 'Newport Town Hall' north and low unnamed b282df49 south are weaker. Coordinator must still update county index from old duplicate.
Square brick portico columns, 4 clock dormers, triple belfry arches on 3 sides and rusticated pilasters improve features, but filling the long footprint as facade regresses photo composition (central tower, one bay each side) vs stage 3. Net 3.00→3.20, HELD.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Reoriented 37.6 m depth overflows the footprint outline (model v to -32.8 vs footprint v min about -20.9 in sculpt frame); re-site/rotate within cc397e97 outline and coordinator must update county index GERS.
footprintProblem: merged
Tower is now central on the short Main St facade with one paired arched bay each side, long auditorium depth and regular paired side rhythm behind, portico/clock dormers/belfry/pilasters carried over; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: photo composition and features are much better than stage 3 and stage-5 long-facade offset tower, but footprint overflow is a siting regression.
Improvement from stage-5 mean 3.20 to 3.40, still HELD because footprint fit <3.
