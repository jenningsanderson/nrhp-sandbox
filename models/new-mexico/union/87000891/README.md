---
nrhp_ref: '87000891'
name: Union County Courthouse
state: new-mexico
county: union
city: Clayton
address: Court St.
gers_id: f22d1a01-075d-4283-a378-64d29465025f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.1876737
lat: 36.449390699999995
eave_height_m: 8.6
total_height_m: 17.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000891
sculpt: sculpt.py
anchor:
  lon: -103.1876737
  lat: 36.449390699999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000010142e9a04cc59c04c32175d833942405798199103cc59c0bc8b9c2a8439424058f7d91203cc59c0b75ed38382394240a067583101cc59c0daa447f883394240a00898af01cc59c0dfd1109f85394240be0dd6a400cc59c0502b966c86394240b8bd930502cc59c0e8ddb3098b39424009c4ebfa05cc59c0e4e434fa8739424010142e9a04cc59c04c32175d83394240
  bbox:
  - -103.187865
  - 36.4492955
  - -103.1875393
  - 36.4495556
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000891 — Union County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1909 two-story blond/red brick courthouse, sandstone foundation, mansard standing-seam roof, octagonal dome with columns, lozenge lights, circular vents and iron railing, classical pedimented entrances with four columns, arched windows, dentilated parapet/cornice and blond quoins.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `f22d1a01-075d-4283-a378-64d29465025f` v2, score 75.3, dist 8.8 m, area 500.2 m², Overture name 'Union County Courthouse Historic Site', sources OpenStreetMap, Microsoft ML Buildings.

Named Union County Courthouse Historic Site, score 75.3, 8.8 m; footprint fits courthouse block.

Anchor = primary footprint ring vertex-mean (-103.1876737, 36.449390699999995), never the NRHP point
(-103.18745111899995, 36.44941476100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -154° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 8.6 m / total 17.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Octagonal domed cupola with columns/railing becomes a small pyramid on a blue mansard slab; pedimented columned entrances and brick/quoins absent.

Stage-5 changes: mansard as steep hip slopes with truncated deck; larger octagonal drum/dome with 8 columns, railing ring, lozenge panels, cornice; pedimented porticos with four columns each and steps; blond quoins, sandstone foundation, dentils; arched windows all faces; blond/red brick. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Mansard rebuilt as two-tier roof (steep lower skirt, shallow upper deck) instead of flat blue hip slab, standing-seam ribs added; twin porticos on one face removed and replaced by single pedimented four-column entrances centered on each principal face, doors recentered to match. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: cruciform/irregular footprint simplified. Dome lozenge lights and railing are simplified; entrance portico placement is approximate in footprint frame.

## Judge reviews

None yet — awaiting independent judge.
