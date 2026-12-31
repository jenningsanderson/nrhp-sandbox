---
nrhp_ref: '97001106'
name: Gerhart, Augustus and Augusta, House
state: south-dakota
county: Hyde
city: Highmore
address: 321 Iowa St.
gers_id: dc222dba-4857-49ae-8e5c-fadd8893df7b
status: held
held_reason: "held: footprint fit 2.5 (placement inside merged/oversize envelope inferred) and stage-5 mean 3.20; east balcony rail contradicts Section 7"
footprint_problem: merged
lon: -99.4420821875
lat: 44.5174146625
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001106
sculpt: sculpt.py
anchor:
  lon: -99.4420821875
  lat: 44.5174146625
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000a40ba0ce4bdc58c079019b1837424640a6d590b847dc58c002b7932d37424640e7ad15c847dc58c040321d3a3d4246400370fd054cdc58c08dfd76233d424640d9f04f044cdc58c0b191da7a3c4246400e773fb84cdc58c05e937f773c424640687a89b14cdc58c0776bf4c5394246404a0856d54bdc58c05f2926ca39424640a40ba0ce4bdc58c079019b1837424640
  bbox: [-99.4421826, 44.5173064, -99.4418775, 44.5174935]
quality:
  verdict: HELD
  score: 3.20
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.0
  materials: 3.5
  held_reason: "held: footprint fit 2.5 (placement inside merged/oversize envelope inferred) and stage-5 mean 3.20; east balcony rail contradicts Section 7"
  review_status: independent re-judge 4fae2dca-29c0-4802-b48f-d00a88e1c521 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 97001106 - Gerhart, Augustus and Augusta, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth 45) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **held** (HELD, mean 3.00, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence

NPS Text PDF Section 7 read; Photos PDF exterior photos viewed (east main facade facing NW: white clapboard, cross gables, hipped enclosed porch, brick chimney, shed dormers). Large two-story Folk Victorian, asymmetrical cross plan: 1889 front-gable-and-wing + 1896 west wing + 1928 east enclosed sleeping porch with hipped roof and 2nd-floor balcony, cross-gabled wood-shingle roof, weatherboard, stone/concrete foundation, 1/1 windows (east ribbon of 3 + coupled pair), south gable entry addition + bay, north/south shed dormers on 1896 wing, non-contributing garage not modelled.

## Match decision

Top candidate accepted: point-in-footprint, score 90.0, but 24.2x20.7 m / 446 m2 outline is oversize for the house and merges house with yard/secondary elements east; house modelled in western/central part of envelope, east strip left as porch/yard. Second candidate 21 m north rejected (separate building). Anchor unverified. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 90.0, distance 0.0 m, area 446 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: White two-story cross-gabled house (eave 6.2, ridge 9.4 m) in west/centre of merged envelope, east hipped enclosed porch + balcony, west wing, dormers, chimney.

## Gaps / unmodelled

Merged/oversize footprint: house extent inside envelope inferred; exact wing proportions from text/photo only.

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 3.0, openings/bays 3.0, features 3.0, materials 3.5, footprint fit 2.5; mean 3.00; verdict **HELD**. Largest discrepancy: House is a large rectangular 11.1x15 m block with narrow west wing filling most of the merged/oversize 24.2x20.7 m envelope (footprint fit poor, placement inferred); east porch hip roof (to 5.0 m) swallows the balcony/side walls so balcony does not read, and stage-3 rectangular foundation band floats as empty outline at corners. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

5 Fix round: smaller cross plan not filling envelope, enclosed porch + balcony floor/side walls/open rail under raised hip roof, divided ribbon/coupled windows, shed dormers, per-volume foundation, lighter weatherboard. Held pending re-judge; stage-3 scores unchanged.

## Stage 5 re-judge (2026-12-31, independent, agent 4fae2dca-29c0-4802-b48f-d00a88e1c521)

Scores massing/roof 3.5, openings/bays 3.5, features 3.0, materials 3.5, footprint fit 2.5; mean 3.20 (stage 3 mean 3.00); verdict **HELD**, publishable false. Build verified: no-arg sculpt.py exit 0, candidate sha256 == rounds/stage-5.gltf. Largest discrepancy: Footprint fit remains 2.5: smaller cross plan no longer fills the merged/oversize 24.2x20.7 m envelope, but house placement/extent inside it is still inferred, so fit is not raised on geometry alone. Balcony also gains an east rail that Section 7 explicitly says is absent, and the raised hip roof makes an open pavilion taller than the photo porch. Full review + fixes in JUDGE.md.

