---
nrhp_ref: 786953
name: First Methodist Episcopal Church
state: colorado
county: rio-grande
city: Monte Vista
address: 215 Washington St.
gers_id: aecde948-e500-422d-b18c-e12c1a4b45aa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.14861132499999
lat: 37.57896205
eave_height_m: 8.5
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001011
sculpt: sculpt.py
anchor:
  lon: -106.14861132499999
  lat: 37.57896205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be9aa84a80895ac0de4ac0f91eca42403f952e5885895ac0793d98141fca4240806db36785895ac029159ee117ca42403513c25980895ac08f22c6c617ca4240be9aa84a80895ac0de4ac0f91eca4240
  bbox:
  - -106.1487674
  - 37.5788506
  - -106.1484553
  - 37.5790735
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001011 — First Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; parsonage excluded. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1922 two-story Prairie/Queen Anne church 78x86-6ft raised stone basement dark tapestry brick light stone/concrete trim, near-level roof behind stepped/crenellated parapet stone coping, 1/1 sash concrete sills; 1904 parsonage south not modelled. Photo 1 viewed: large brick church block parapet.

## Match decision

Chosen GERS `aecde948-e500-422d-b18c-e12c1a4b45aa` v2, score 21.5, dist 18.5 m,
area 664.1 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT nearest 313m2 (parsonage-scale); 2nd 664m2 dist18.5m dims match text.
Anchor = footprint ring vertex-mean (-106.14861132499999, 37.57896205), never the NRHP point [-106.14825233099998, 37.578820558000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.2×24.3 m block on footprint axes (u at 179.3°,
   front at +v), flat roof, eave 8.5 m / total 9.4 m.
2. Openings/features: 6 front bays, 2 floor(s), features: parapet steps arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 03001011 First Methodist Episcopal Church

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed; parsonage excluded.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/2.5/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Stepped/crenellated parapet with stone coping and projecting piers/entry hierarchy in photo absent; model is a square 2-story block under a flat dark slab, raised stone basement not legible.
footprintProblem: none; dims 27.2x24.3m vs text 26.4x23.8m
