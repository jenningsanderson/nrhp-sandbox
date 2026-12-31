---
nrhp_ref: '97000764'
name: Lava High School Gymnasium
state: idaho
county: bannock
city: Lava Hot Springs
address: 202 W. Fife
gers_id: 7cc8e550-376e-4c47-8bc7-6ddf79b9d2e4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01534122727274
lat: 42.61654648181818
eave_height_m: 9.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000764
sculpt: sculpt.py
anchor:
  lon: -112.01534122727274
  lat: 42.61654648181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000469a7807f8005cc02d04de6eee4e45409f831db5f8005cc0d3009475ee4e4540fe8b56a4f8005cc06a8a5b60ea4e45400f362b91fa005cc0dbcf7355ea4e45400f362b91fa005cc0d6b61787e94e45408bc7a06efb005cc03bf25190e94e4540af2a5668fb005cc08dfee1f8eb4e454008e6e8f1fb005cc04c3d66fbeb4e45409184d8f4fb005cc0c2af4797ed4e45407bb6b35403015cc09e077767ed4e45403af5375703015cc0b058c345ee4e454069cfc02305015cc0095c0d3fee4e4540cedce80805015cc0d8385101e64e4540314bf1a7fc005cc0664f5d54e64e454014ed2aa4fc005cc0673bf07be54e4540f1d7648dfa005cc031e076b2e54e4540f7dc5383fa005cc04f9dfd37e54e4540418af0e5f4005cc0de85f766e54e4540896764ebf4005cc06ec5596cee4e454059e02bbaf5005cc027ffee78ee4e45401d249fb2f5005cc0200e6d5bef4e4540c91c7002f8005cc038503b57ef4e4540469a7807f8005cc02d04de6eee4e4540
  bbox:
  - -112.0159387
  - 42.6163702
  - -112.0149474
  - 42.6166796
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000764 — Lava High School Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1934 PWA brick gymnasium 60x90 ft, flat roof, concrete foundation, two-story entry vestibule north stepped down with 3 doors, Palladian-abstract upper windows + bas-relief/GYMNASIUM panel (lettering not modelled), two-story classroom wing SW, east/west gym windows long narrow groups of three with soldier-brick arches, cast-concrete cross-hatched upper wall, pilasters/coping. Photos NW/SE.

## Match decision

Point-in-footprint 7cc8e550 score90 but 81x34m merged with attached elementary school west; historic gym inset east portion u4..31 v-18..10 per documented 60x90ft + entry, school demoted/not modelled.
Candidate score 90.0, dist 0.0m, area 2049.4m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.01534122727274, 42.61654648181818), never the NRHP point [-112.01522957299994, 42.61647684600007].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 1.5deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 9.5 m / total 10.0 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.28, 0.2, 1], roof [0.32, 0.3, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), roof-coloured flat roofs, stepped two-storey Palladian entry with panel/pilasters, fenestrated classroom wing, long-side triple gym window groups, pilasters and coping. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 97000764 Lava High School Gymnasium

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2.5
- materials/color: 3.5
- footprint fit: 2.5
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Entry vestibule is a small hipped-cap annex instead of stepped two-story Palladian front, classroom wing and cast-concrete cross-hatched upper wall/pilasters missing, gym window groups sparse.

## footprintProblem
merged — point-in-footprint but 81x34 m merged with attached elementary school; gym inset in east portion, placement unverified, capped at 2.5

Flat-roof brick gym block at documented 60x90 ft scale with grouped side windows matches NW/SE photos.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 2.80). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Classroom wing missing and gym placement in merged school footprint unverified; entry/Palladian and grouped gym windows improved
footprintProblem: one-of-several
