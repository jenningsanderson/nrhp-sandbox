---
nrhp_ref: '73000682'
name: Sandpoint Burlington Northern Railway Station
state: idaho
county: bonner
city: Sandpoint
address: Cedar St. at Sand Creek
gers_id: f33cf9d4-8052-4f4a-9d62-b7dd7af9688f
overture_version: 1
status: finished
held_reason: null
lon: -116.545588
lat: 48.276441642
eave_height_m: 4.6
total_height_m: 8.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000682
sculpt: sculpt.py
anchor:
  lon: -116.545588
  lat: 48.276441642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005eae8f98ea225dc0faa93b6068234840e61599caec225dc0e3af24d467234840abe6de68ec225dc014ca671e652348406393a1cfec225dc0a3563d0565234840e7183504ec225dc011678f615f2348401025b5abeb225dc02edc5e775f2348401184752deb225dc09599d2fa5b2348405365cee9e8225dc095511b8b5c23484035a84764e9225dc07c5f01f15f2348403b511212e9225dc070552305602348409468c9e3e9225dc0902dcbd765234840767d303aea225dc073b8fbc1652348405eae8f98ea225dc0faa93b6068234840
  bbox:
  - -116.5457038
  - 48.2762445
  - -116.5454659
  - 48.2766228
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000682 — Sandpoint Burlington Northern Railway Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Sandpoint Burlington Northern/Northern Pacific depot: one-story brick Tudor/Gothic, three principal volumes, central volume with brick gables at ends of principal roof and intersecting dormers, pointed-arch windows in gables topped with stone sphere finials, asymmetry from off-centre dormers/chimney, wide platform canopy. Photo from southeast: long brick depot, steep hip/gable roof, central gabled dormer volume, platform canopy left, tracks front. Pointed arches are documented here (Tudor Gothic), modelled as gothic only in gables.

## Match decision

Top candidate score 35.6 (>=34), dist 4.4m, name 'Sandpoint', area 480.8m2, 40.7x13.5m. Rejected long platform/track footprint west.
Match confidence: high. Chosen GERS f33cf9d4-8052-4f4a-9d62-b7dd7af9688f v1, score 35.6, dist 4.4m, area 480.8m2, evidence ['dist 4.4m'].
Anchor = footprint ring vertex-mean (-116.545588000, 48.276441642), never the NRHP point [-116.54562591599995, 48.27620720700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.7x13.5 m model on footprint axes (u at 100.7°, centre offset -0.9,0.1 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 8.4 m from nomination form, documented dimensions and photo proportion.
Wall [0.55, 0.28, 0.2, 1], roof [0.36, 0.33, 0.3, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. brick Tudor/Gothic material, enlarged pointed-arch gable windows, gothic dormers, sphere finials, canopy/platform/brackets, chimney seated. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Judge reviews

# Judge review — 73000682 Sandpoint Burlington Northern Railway Station

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 4/3/3/2/4 = 3.2
Verdict: HELD
Largest discrepancy: Beige walls instead of brick Tudor/Gothic depot and pointed-arch gable windows sparse/small, though steep roof, dormers and platform canopy read well
footprintProblem: none

Three-volume massing, intersecting dormers, off-centre chimney and wide canopy match photo. Materials failure (no brick) and weak gable finials/spheres keep it below the pass bar despite good massing/footprint.

Final scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Brick Tudor/Gothic colour fixes stage-3 materials failure; steep intersecting roofs/dormers, pointed-arch gable windows, canopy/platform read, though finials/spheres remain tiny
footprintProblem: none
