---
nrhp_ref: '75002068'
name: Gardner, Jefferson, House
state: oklahoma
county: mccurtain
city: Eagletown
address: 3 mi. W of Eagletown off U.S. 70
gers_id: 1ded615d-f5d5-431c-8802-5fb64d02c1a0
overture_version: 2
status: finished
held_reason: null
lon: -94.62373797
lat: 34.04630582
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75002068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75002068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75002068
sculpt: sculpt.py
anchor:
  lon: -94.62373797
  lat: 34.04630582
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001c188a85eba757c00eff9f79ef054140c94741a6eba757c050acae9eee0541401c430070eca757c08cc45feeee05414022a413aeeca757c0eca4be2ced054140f20b0adeeba757c0f24d89daec054140e0415832eca757c04167d2a6ea0541402ef94443eba757c0175eee38ea0541405805c5eaeaa757c04bf5ae8bec054140a0e5d429eaa757c0b1d4c44cec054140acc1a0f1e9a757c0ebb82b05ee05414052a4b1aceaa757c0c89a9141ee054140f972558feaa757c0c1a90f24ef0541401c188a85eba757c00eff9f79ef054140
  bbox:
  - -94.6238208
  - 34.0462104
  - -94.6236538
  - 34.0463707
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 75002068 — Gardner, Jefferson, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1880s two-story frame Jefferson Gardner house, blunt T-plan 38x47 ft with porches/balconies, 9-10 high-ceiling rooms, two original sandstone chimneys/five fireplaces, wood lapsiding. Photos: south front full-width one-story porch with railing, central cross-gable, arched upper windows, hip/gable roof.

## Match decision

Chosen GERS `1ded615d-f5d5-431c-8802-5fb64d02c1a0` v2, score 35.4, dist 4.6 m,
area 146.3 m², sources OpenStreetMap, Microsoft ML Buildings. score35.4 dist4.6m area146m2 footprint 17.1x14.6 incl porches fits nomination; margin over 339m2 neighbour.
Anchor = footprint ring vertex-mean (-94.62373797, 34.04630582), never the NRHP point
(-94.62364547499999, 34.046376536000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×11.6 m block on footprint axes
   (u at 180°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.4 m / total 9.0 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 75002068 Gardner, Jefferson, House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: porch railing/balconies and lapsiding texture are simplified; footprint includes porches (17.1x14.6m) so wall proportions are approximate
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story frame T-plan house with full-width south porch on posts, central cross-gable, arched upper windows, hip/gable roof and sandstone chimney matches photos/Section 7. Score 35.4, 4.6m, identity reasonably confident.
Regression/detail check: Arched windows regular, chimney present, no spurious dormers/spire; porch silhouette correct.
