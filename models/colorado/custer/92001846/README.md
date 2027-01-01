---
nrhp_ref: 92001846
name: Westcliffe Jail
state: colorado
county: custer
city: Westcliffe
address: 116 Second St.
gers_id: c49aaa6d-71da-46b3-acb1-869524d37431
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.46833600000001
lat: 38.136828
eave_height_m: 3.4
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001846
sculpt: sculpt.py
anchor:
  lon: -105.46833600000001
  lat: 38.136828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aa9ecc3ffa5d5ac0c28a53ad85114340aa9ecc3ffa5d5ac087c0914083114340f17edc7ef95d5ac087c0914083114340f17edc7ef95d5ac0b87878cf81114340f88903e8f75d5ac0b87878cf81114340f88903e8f75d5ac0c28a53ad85114340aa9ecc3ffa5d5ac0c28a53ad85114340
  bbox:
  - -105.468399
  - 38.136774
  - -105.468256
  - 38.136892
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.1
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001846 — Westcliffe Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

c.1888 small one-story detached fieldstone jail, roughly squared courses with quoins, stone/concrete walls, wood/metal tin roof, faces east set back 60ft. Photo 1 viewed: tiny flat-roofed stone cell block, single door.

## Match decision

Chosen GERS `c49aaa6d-71da-46b3-acb1-869524d37431` v1, score 29.5, dist 10.5 m,
area 144.4 m², name None, sources ['OpenStreetMap']. nearest 10.5m assumptive.
Anchor = footprint ring vertex-mean (-105.46833600000001, 38.136828), never the NRHP point [-105.46851364799994, 38.13679203800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×12.5 m block on footprint axes (u at 90.0°,
   front at +v), flat roof, eave 3.4 m / total 4.0 m.
2. Openings/features: 1 front bays, 1 floor(s), features: none beyond openings.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.72, 0.66, 0.58, 1] roof [0.25, 0.24, 0.26, 1],
   texture stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 92001846 Westcliffe Jail

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2/2/2/3/1.5 = 2.10
Verdict: HELD
Largest discrepancy: Model is a vast square flat-roofed slab with several large windows; photo/text show a tiny one-story fieldstone cell block with a single door. Scale/plan are wrong by an order of magnitude in reading.
footprintProblem: oversize/merged footprint 144m2 vs small jail in photo/text; modelled on footprint rectangle
