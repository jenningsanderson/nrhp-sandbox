---
nrhp_ref: 75000132
name: Acworth Congregational Church
state: new-hampshire
county: sullivan
city: Acworth
address: N end of town common
gers_id: 657302d8-dccd-4c71-b415-789f8c74fd3d
overture_version: 2
status: finished
lon: -72.29330622
lat: 43.21916375
eave_height_m: 7.6
total_height_m: 24.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000132
sculpt: sculpt.py
anchor:
  lon: -72.29330622
  lat: 43.21916375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000035d82f33c71252c07e8cb96b099c45407dd2e4bdc51252c0ba765897099c4540536a40cec51252c0305f03c70a9c454083da6fedc41252c0369204e10a9c4540c5c9fd0ec51252c0f3debd480d9c454036e103e0c41252c0705cc64d0d9c4540a7261cd5c41252c0e8c072840c9c4540a98eb003c21252c00b9755d80c9c454079382630c21252c0fe800706109c45406ce05861c41252c039e16fc50f9c4540e95d6166c41252c081311125109c4540d1eae40cc51252c021fbc511109c45406c98a1f1c41252c0e1b54b1b0e9c4540b85dc367c61252c03a8b83f00d9c454071ae6186c61252c03f709527109c45404def8744c61252c07b2c222f109c45405f2c674ac61252c0e6f6819a109c45409983fb5cc81252c07555455d109c4540ff4b080cc81252c0547d9d8a0a9c4540d6cff643c71252c09b711aa20a9c454035d82f33c71252c07e8cb96b099c4540
  bbox:
  - -72.2934792
  - 43.2190375
  - -72.2930917
  - 43.2192567
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000132 — Acworth Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
Wood-frame two-storey white clapboard, dark green shutters, 58ft wide x69ft long incl 5.5ft enclosed projecting south porch, granite steps, medium gable ridge perpendicular to facade forming double pediment with porch, four-stage tower rising through porch/main roof (square Palladian stage, balustraded belfry arched openings corner urns, upper stages/spire), quasi-Ionic pilasters, ovoid porch-pediment window, standing-seam tin roof. Photo confirms tall tiered steeple, shuttered sash, arched side windows.

## Match decision
confident point-in-footprint score90 area433.6m2 but identity_held merged outline: church is west lobe x-14..3,y-14..10, east lobe to x17.4 is adjoining building merged in; model placed in west lobe, Town Hall candidate rejected by name/dist74m. Chosen GERS `657302d8-dccd-4c71-b415-789f8c74fd3d` v2, score 90.0, dist 0.0 m, area 433.6 m2, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.29330622, 43.21916375), never the NRHP point (-72.29338324599996, 43.219116701000075).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at 0 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 7.6 m / total 24.5 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 75000132 Acworth Congregational Church
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Add corner urns/balustrade detail at the belfry and pilasters; church occupies only the west lobe of a merged outline.
footprintProblem: merged

Four-stage tower through the projecting south porch, double-pediment gable front, ovoid porch window and spire give the correct silhouette vs photo.
Side elevations have regular two-level sash/arched windows; front upper windows and quasi-Ionic pilasters are simplified/absent.
White clapboard, dark-green accent and standing-seam grey roof are right; shutters not modelled.
Point-in-footprint identity is confident, but east lobe of outline is a different building, so footprint fit is capped.
