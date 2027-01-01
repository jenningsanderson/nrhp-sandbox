---
nrhp_ref: '96000444'
name: Western Maryland Depot
state: west-virginia
county: tucker
city: Parsons
address: 166 1/2 Main St.
gers_id: cec47d82-ebcf-414d-85e2-17baae9066d3
overture_version: 2
status: finished
held_reason: null
lon: -79.680380825
lat: 39.09568315
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000444
anchor:
  lon: -79.680380825
  lat: 39.09568315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c46059c48beb53c05b33e83a438c4340826b932f8deb53c01d00169e3c8c4340cb68e4f38aeb53c0e2d3f7753b8c434043fe3e8889eb53c02007ca12428c4340c46059c48beb53c05b33e83a438c4340
  bbox:
  - -79.6804923
  - 39.0955646
  - -79.6802693
  - 39.0958017
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000444 — Western Maryland Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Western Maryland/Parsons Depot 70x24 ft rectangle, 12-ft 3-sided bay track/east side projecting 4 ft, 1-story German novelty siding Stick, intersecting gable metal batten-seam roof overhang shelter platform, exposed rafter tails large brackets, cupola removed, 2/2 sash wood hoods 3 bays sides, paired 1/1 bay front, freight doors 6 ft 4-panel diagonal each east/west x2, entrance doors transoms hoods, king-post gable trusses dropped finials, freight room south 42 ft. Photo viewed west elevation.

## Match decision

Top score 90 point-in-footprint name 'Parson\'s Station', 292.0 m2, 12.6x23.6 m frame vs 21.3x7.3+bay - converges. Accepted.
Anchor = footprint ring vertex-mean (-79.680380825, 39.09568315),
never the NRHP point [-79.68038855699996, 39.095680137000045]. Footprint 292.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name "Parson's Station". Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.4 m. Eave 3.9/total 6.4 from 1-story depot+gable/photo; Overture height 4.09 close to eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Shelter platform modelled to footprint width: east deck+sloped canopy on posts (to u=6.15, frame half-width 6.3) and narrower west platform/canopy. Track bay shortened to documented 12 ft long projecting 4 ft. Freight doors rebuilt as 6-ft doors x2 each east/west with stepped diagonal-panel trim and hoods, distinct from sash; west sash repositioned clear of freight crowding; wood hoods over sash/entrance. King-post trusses (tie, post, diagonal struts) added at both gable ends with dropped finials retained. Unevidenced chimney removed; cupola correctly still omitted.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
