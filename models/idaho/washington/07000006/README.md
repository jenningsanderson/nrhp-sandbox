---
nrhp_ref: '07000006'
name: Weiser Oregon Short Line Railroad Depot
state: idaho
county: washington
city: Weiser
address: One State St.
gers_id: d9498594-8be2-4d21-bfe3-7dfddb67e16a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.97205338333333
lat: 44.24582216666667
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000006
sculpt: sculpt.py
anchor:
  lon: -116.97205338333333
  lat: 44.24582216666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000055e30055373e5dc0ff4f0f1b761f464073ce99fe363e5dc099b27856771f46403815a930363e5dc05e6cb5e2761f46409dac0782363e5dc0650113b8751f4640514942c7333e5dc077442a31741f4640ecb1e375333e5dc071afcc5b751f464045590927333e5dc0a005572f751f4640d4ba6823323e5dc057ebc4e5781f4640c0ad60c0373e5dc0e4993c0a7c1f464066ec95c3383e5dc02eb4ce53781f4640e9297288383e5dc0ecc44032781f464001df6dde383e5dc05262d7f6761f464055e30055373e5dc0ff4f0f1b761f4640
  bbox:
  - -116.972221
  - 44.2457334
  - -116.9718102
  - 44.2459729
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000006 — Weiser Oregon Short Line Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: stage-6 fix, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1906 1.5-story brick depot 98x26 ft, pressed-brick common bond, cast-stone trim/quoins/belt courses, steep flared hipped asphalt roof, north facade State St, south tracks, 4 bays, central raised half-story tower-like cross-gabled entry bay with keystone arch/fanlight, bay windows flanking entry, east freight bay dropped flared hip, double freight doors, 1/1 sash, ornate brick chimney west of tower, dormers removed (not modelled). Photos north/south.

## Match decision

Rejected nearest 4d78a3b0 54m2 shed (wrong building). Chosen d9498594 10.7m 29.4m long =98ft documented; depth merged with platform/canopy, historic 26ft depth inset v2..10, platform demoted to canopy.
Candidate score 29.3, dist 10.7m, area 490.5m2, evidence ['dist 10.7m'].
Anchor = footprint ring vertex-mean (-116.97205338333333, 44.24582216666667), never the NRHP point [-116.97211834699999, 44.24568786000003].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -21.2deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 4.8 m / total 9.8 m from nomination stories/dimensions and photo proportion.
Wall [0.58, 0.32, 0.24, 1], roof [0.36, 0.32, 0.3, 1], accent [0.88, 0.84, 0.74, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), shrunk/lowered central cross-gabled tower to low flared-hip depot scale, bay-window sash on bay faces, cast-stone quoins and belt courses, large double freight doors, 4-bay rhythm both facades. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

Stage-6 fix (stage-5 judge defects): one-of-several — depth merged with platform/canopy, documented 98x26ft depot inset; stage-6 narrowed south canopy/platform, plain panel freight doors with transoms, slimmed tower entry bay, removed dense duplicate sash grid. Candidate = `rounds/stage-6.gltf`; status remains held pending re-judge; no new scores claimed.

footprintProblem: one-of-several — depth merged with platform/canopy, documented 98x26ft depot inset; stage-6 narrowed south canopy/platform, plain panel freight doors with transoms, slimmed tower entry bay, removed dense duplicate sash grid

## Judge reviews

# Independent judge — stage-3 — 07000006 Weiser Oregon Short Line Railroad Depot

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3.5
- openings/bays: 2.5
- features: 3
- materials/color: 3.5
- footprint fit: 3
- mean: 3.10

## Verdict
HELD

## Largest discrepancy
Central cross-gabled tower/entry bay overscaled and steep vs low flared-hip depot, bay windows/quoins/belt courses weak, freight doors and 4-bay rhythm sparse.

## footprintProblem
merged — chosen 10.7 m, length = documented 98 ft but depth merged with platform/canopy, 26 ft depth inset; capped at 3

Long brick depot, flared hipped roof, canopy/platform posts and ornate chimney match north/south photos.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.10). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/2.5/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Canopy/platform roof slab swamps low depot; freight/storefront openings are black slabs, tower bay still overscaled
footprintProblem: one-of-several
