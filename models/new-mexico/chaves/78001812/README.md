---
nrhp_ref: '78001812'
name: White, James Phelps, House
state: new-mexico
county: chaves
city: Roswell
address: 200 N. Lea Ave.
gers_id: 96f0ddb0-aa81-4f51-b6df-c02557fe4890
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.529359175
lat: 33.39452915
eave_height_m: 7.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001812
sculpt: sculpt.py
anchor:
  lon: -104.529359175
  lat: 33.39452915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000003f51c47e2215ac04739984d80b24040623fd532e3215ac0b279c14c80b24040cd7ffe31e3215ac002fb9e477bb240403be9d89cde215ac0c139234a7bb240409a081b9ede215ac06a1db00683b24040c9586dfedf215ac0d55dd90583b24040fff801fedf215ac076d1a11d81b2404003f51c47e2215ac0e211cb1c81b2404003f51c47e2215ac04739984d80b24040
  bbox:
  - -104.5294921
  - 33.3943872
  - -104.5292122
  - 33.3946236
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001812 — White, James Phelps, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (east front c.1911). James Phelps White House 1910-12, 2.5-story yellow brick, NW corner Second/Lea, single-story porch square piers east+south, square carriage porch NE, south wing SW, red Spanish tile hip/valley roof, hipped dormer over front balcony + west dormer, 30in bracketed eaves, four brick chimneys, wide glass door leaded sidelights/transom, east facade near-symmetrical projecting rooms.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `96f0ddb0-aa81-4f51-b6df-c02557fe4890` v3, score 90.0, dist 0.0 m,
area 543.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 90.0 point-in-footprint, 544m2 named Historical Center for Southeast New Mexico (museum in the house) — identity convergence. Footprint merged with porches/carriage porch; model main block centred, porches as masses. Anchor verified by name+point-in.
Anchor = footprint ring vertex-mean (-104.529359175, 33.39452915), never the NRHP point
(-104.52934386899994, 33.394514435000076).

## Model / stages / palette / heights

1. Massing: 2.5-story yellow-brick block, red tile hip roof, east/south porch masses.
2. Openings/features: symmetrical east bays, balcony door, dormers, south wing windows.
3. Refinement: square porch piers, bracketed eave band, four chimneys, carriage porch.

Heights eave 7.6 m / total 11.4 m: 2.5 stories + tile hip from Section 7/photo; Overture height 7.09m is eave-scale, not total.
Gaps/inference: Barn NW excluded; interior/bay details from text, rear rhythm inferred.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): East/south porch with square piers and second-floor balcony does not read; footprint merged with porches/carriage porch

Stage-5 changes: east/south porches opened: floor slabs, square piers, porch roofs and second-floor balcony rail (was solid masses); steeper Spanish-tile hip (total 10.6 to 11.4 m); wider windows reattached to core walls; larger dormer; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Tile hip steepened (total 11.4 to 12.6 m) with a flared pagoda-like eave skirt and wider overhang; windows widened throughout and the missing ground-floor east-front sash restored, so openings no longer read as narrow slots; dormer and chimneys raised to match; open porches stay demoted below the brick core. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 78001812 White, James Phelps, House (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`78001812-render.png`, 4 azimuths; stage-2 render `78001812-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: East/south porch with square piers and second-floor balcony does not read; footprint merged with porches/carriage porch
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Yellow-brick 2.5-story massing, red Spanish-tile hip and four chimneys are present, but roof is too shallow/long, windows are narrow slots versus the photo's wide openings, hipped dormer is small, and porch piers/balcony/carriage porch are lost in solid masses.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: 'W' bricks, leaded sidelights/transom, bracketed 30-inch eaves and copper gutters absent; projecting east rooms weak. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs east-front photo/Sec.7: east/south porches opened on square piers with balcony rail, dormer enlarged, tile hip steepened, windows widened on core walls. Roof still shallower than the photo's pagoda-like eaves and windows remain narrow slots; merged porch trace unchanged.
Re-judge scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Shallow hip and narrow windows vs photo; merged porch footprint
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs east-front photo/Sec.7: steep red-tile hip with flared eave, open E/S porches on piers, dormer and 4 chimneys; windows still narrow slots and dormer gabled not hipped; merged porch trace unchanged.
Re-judge scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Narrow windows and gabled dormer vs photo; merged trace
footprintProblem: merged
