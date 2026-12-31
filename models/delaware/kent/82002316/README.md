---
nrhp_ref: '82002316'
name: Little Creek Methodist Church
state: delaware
county: kent
city: Little Creek
address: Main St.
gers_id: e3f5d77b-2ac0-4707-9de3-d688cce60b00
overture_version: 2
status: held
lon: -75.44667305454546
lat: 39.16385522727273
eave_height_m: 4.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002316
anchor:
  lon: -75.44667305454546
  lat: 39.16385522727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c5df9b4b96dc52c097d17e5afb944340cf22258799dc52c068531ad6f9944340acf01deb98dc52c05822abb6f6944340593d169197dc52c08d919158f7944340dc7af25597dc52c0d5e76a2bf69443401397885c95dc52c0c9f1f917f7944340c5104aa995dc52c09f6c14a3f8944340dfbaacd392dc52c0aa42a8f7f9944340b5c5353e93dc52c091b2ea18fc94434078cf262c96dc52c0626298b8fa944340c5df9b4b96dc52c097d17e5afb944340
  bbox:
  - -75.4468706
  - 39.1637625
  - -75.4464616
  - 39.1639434
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e7e658e8-bd0f-4c4a-8cd9-0114e031b611
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002316 — Little Creek Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text: "one-story frame structure... ell-shaped... weatherboard... gabled roof... boxed-in cornice with decorative sawn brackets... slightly projecting, square bell tower topped with a tapered, pyrimidical cupola... copper spike with a copper sphere... circular, recessed, stained glass rose window... later, one-story wing extends from the south side... engaged buttresses... datestone, inscribed 1883." Photos: front three-quarter, side elevation with 4 lancets, rear gable, bracket detail, datestone.
No Mapillary used; NPS text/photos sufficient (cache-K6).

## Match decision

Top candidate chosen: exact name 'Little Creek Methodist Church', score 84.3, dist 5.7 m, area 364.0 m2, height 6.22 m. Identity confident. FOOTPRINT PROBLEM: merged with large later east hall block (u 2.2..18.3 in sculpt frame); only historic nave+south wing (west block) modelled, east block excluded. Second candidate 1e951e57 (121 m2, 2.5 m) is a neighbouring building south, rejected by name/plan.
NRHP point [-75.44666272199999, 39.16372585400006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.4466731, 39.1638552), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/dormers per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/porch/chimneys as documented.

Form: White weatherboard Gothic Revival nave, steep gable, projecting facade bell tower with pyramidal cupola+spike+sphere, rose window, lancets, south wing, buttresses.
Heights: eave 4.6 m, total 13.0 m. Nave eave 4.6/ridge 8.8 m, cupola/spike to 13.0 m from Photos proportions; Overture height 6.22 m is below ridge, not used as total.
Unseen elevations follow the documented bay rhythm.

## Uncertainties

East merged block excluded; rear openings inferred; tower/cupola heights from photo proportions; anchor unverified.

## Stage 5 fix (2026-12-30)
Judge largest discrepancy (merged footprint, oversize slab): full bounding-rect
foundation slab replaced with tight L-shaped plinths under nave, south wing and
tower only (later east hall still excluded). Related: tower raised to 8.6 m,
cupola 8.6-10.6 m, pyramidal roof to 12.6 m, spike/sphere to 13.6 m; rear
chimney slimmed (w 0.5); gabled entrance hood added per photo. Lancet rhythm
unchanged/regular. Rendered and viewed. Awaiting re-judge; merged-footprint
flag remains for index.

## Judge reviews

Final scores: 3.0/3.5/3.5/4.0/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged footprint — modelled west nave/wing sits on an oversized foundation slab while the large later east hall block in the same GERS polygon is excluded, so footprint fit fails.
footprintProblem: merged

Independent critical judge (KJ7, did not sculpt). Rendered candidate.gltf and compared with cache-K6 nomination text/photos (front three-quarter, side lancets, rear gable, bracket detail, 1883 datestone).
Justification: Massing/roof 3.0 — steep-gabled nave, lower south wing and projecting facade tower read correctly, but nave/slab proportions are inflated by the merged polygon and tower/cupola sit low/small against the ridge versus photos. Openings/bays 3.5 — regular Gothic lancets on nave/wing, facade lancets flanking tower, rose disc and Gothic door match; rear lancets inferred. Features 3.5 — pyramidal cupola with spike and sphere (not a plain spire), boxed cornice/brackets, buttresses, stoop and entrance steps present; rear chimney is oversized/dark and datestone/sawn Gothic detail simplified. Materials/color 4.0 — white weatherboard, dark shingle roof appropriate. Footprint fit 2.5 — exact-name polygon is merged with east hall (364 m2); excluding it is right for the historic church but leaves model/slab not fitting the GERS outline.
Identity: confident — exact Overture name 'Little Creek Methodist Church', 5.7 m, form matches; problem is merged extent, not identity. Regularity: lancet rhythm regular, no regression.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Merged GERS polygon still includes the large later east hall block that the model correctly excludes, so footprint fit fails.
footprintProblem: merged
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match); rendered and compared with cache-K6 text/photos (front three-quarter, side lancets, rear gable, bracket detail, 1883 datestone). Stage-5 fix addressed the model-side half of the prior largest discrepancy: oversize bounding-rect slab replaced with tight L-shaped plinths under nave/south wing/tower only, tower raised to 8.6 m with cupola/pyramidal roof/spike+sphere to 13.6 m (correct silhouette vs ridge, not a plain spire), rear chimney slimmed, gabled entrance hood added per photo. Massing/roof 3.5, openings/bays 3.5 (regular Gothic lancets, facade lancets flanking tower, rose disc; rear inferred, no regularity regression), features 3.5 (boxed cornice/brackets, buttresses, hood, stoop; datestone/sawn detail simplified, chimney still dark/prominent), materials/color 4.0 (white weatherboard, dark shingle). Footprint fit 2.5 — excluding the east hall is right for the historic church, but the model therefore does not fit the merged 364 m2 GERS outline. Identity: confident — exact Overture name, 5.7 m, form matches; problem is merged extent, not identity. No unevidenced complexity added.
