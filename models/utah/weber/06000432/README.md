---
nrhp_ref: 1573146
name: US Forest Service Building
state: utah
county: weber
city: Odgen
address: 507 25th St.
gers_id: ff006997-9f24-49fd-b837-cee08aef9304
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.96715117
lat: 41.22024415
eave_height_m: 15
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000432.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000432.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000432
anchor:
  lon: -111.96715117
  lat: 41.22024415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074c46ba8e2fd5bc07302e495359c4440a13028d3e8fd5bc097aab4c5359c4440830074f3e8fd5bc03160c9552c9c444021f422c9e2fd5bc00db8f8252c9c444074c46ba8e2fd5bc07302e495359c4440
  bbox:
  - -111.9673432
  - 41.2200973
  - -111.9669591
  - 41.220391
publishable: true
footprint_problem: none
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
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000432 — US Forest Service Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

US Forest Service Building 1933-34: four stories + basement, Art Deco, brick/terra-cotta, flat built-up roof, rectangular basement/first floor, U-shaped 2nd-4th floors with open light well to south, centered indented north entrance, terra-cotta stringcourse between 1st/2nd, brick pilasters dividing upper windows into vertical bays, stepped central penthouse in photo p.1.

## Match decision

Named 'Forest Service Building', point-in-footprint, score 113.5, margin 97.5; accepted. Footprint 32x32 m square.
Anchor = footprint ring vertex-mean (-111.96715117, 41.22024415),
never the NRHP point [-111.96732714099994, 41.22023541500005]. Footprint 1003.6 m2,
dist 0.0 m, score 113.5, sources ['OpenStreetMap'],
name Forest Service Building. Candidates considered: [(113.5, 0.0, 1003.6, 'Forest Service Building'), (16.0, 24.0, 319.1, None), (0.0, 56.0, 324.9, None), (0.0, 53.9, 112.7, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 15 m, total 17.5 m. Eave 15 m, total 17.5 m from Section 7/photos scale vs footprint; Overture height None floors 4.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Judge reviews

# Judge review - 06000432 — US Forest Service Building

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Side (east/west) walls are largely blank in az90/az0 while north facade is dense; stepped penthouse and pilaster bay rhythm are weak vs photo.
footprintProblem: none
Fix instructions: Add documented side-elevation window bays and strengthen terra-cotta stringcourse/pilasters and stepped penthouse profile.
Regression check: No regression: U-plan/light-well massing from stage 1 retained, openings regular; candidate==stage-3.
