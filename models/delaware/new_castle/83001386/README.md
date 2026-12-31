---
nrhp_ref: '83001386'
name: Belmont Hall
state: delaware
county: new_castle
city: Newark
address: 302 W. Main St.
gers_id: 0550684a-cb20-4dfc-a179-97301c7e6967
overture_version: 2
status: finished
lon: -75.7607980125
lat: 39.6837644
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001386
anchor:
  lon: -75.7607980125
  lat: 39.6837644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008e8aa482aff052c063fe1bc583d743408fbeee19aef052c0556ccceb88d74340f9c4950eb1f052c0723788d68ad7434010d31973b2f052c0f741f1be85d743406af008b8b1f052c0aabe4e4585d743403a24b550b2f052c03494241983d74340c99c1d5fb1f052c011621d7d82d74340ac860ecbb0f052c010142e9a84d743408e8aa482aff052c063fe1bc583d74340
  bbox:
  - -75.7608917
  - 39.6836697
  - -75.7606263
  - 39.6839245
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001386 — Belmont Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text p.18: 'two-and-one-half-story, gable-roofed brick building with stuccoed walls and neo-Classical detailing'; original 3 northern bays c.1844, 1911 added bay to southern end, 'Doric-columned porch that extends around three sides', segmental dormers, French doors first floor, irregular windows; 6/6 sash, multi-light casements, eyebrow casements upper; 'parapet chimney occupies the north endwall...datestone 1844-1911'; molded box cornice partial returns, dentil. Photos: NW facade with wrap porch, north gable end parapet chimney+eyebrow, east rear 2-story screened porch.

Match decision: Top candidate: exact name 'Belmont Hall', score 36.9, dist 28.1 m, area 360.6 m2. Rotated rectangle (67 deg) = main block + wrap porch + east screened porch + south porch protrusion; NRHP point offset NE, name decisive.
Identity confidence: confident - exact name, rotated plan matches NW facade/north gable. Chosen GERS 0550684a-cb20-4dfc-a179-97301c7e6967 v2,
score 36.9, dist 28.1 m, area 360.6 m2,
Overture height 5.0547990798950195, name 'Belmont Hall', evidence ["name-sim 1.00 'Belmont Hall'"].
NRHP point [-75.76093538599997, 39.684158195000066] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7607980125, 39.6837644), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: 2.5-story stucco gable hall, long axis NNE, wrap Doric porch NW/south, segmental/eyebrow dormers, north parapet chimney, east 2-story screened porch.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   porches/chimneys/dormers as documented.

Heights: eave 7.0 m, total 10.0 m. Two-and-half-story: eave 7.0 m, gable ridge 10.0 m; Overture height 5.05 m below ridge. Address photo caption 203 W. Main, text/index 302.
Uncertainties: Porch extent on third side and French-door positions inferred; segmental dormers approximated as small gable dormers.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ22 — 83001386 Belmont Hall

Final scores: 3.5/3.5/3.0/4.0/3.5 = 3.5
Verdict: PASS
Largest discrepancy: South porch is an exaggerated 8 m canopy on two columns and the east screened porch is modelled as solid walls with oversized square windows.
footprintProblem: none

Justification: Massing/roof 3.5: 2.5-story stucco gable block on NNE axis with NW wrap porch and east 2-story screened volume matches NW/north/east photos. Openings/bays 3.5: four NW bays (original three plus 1911 bay), north gable windows and eyebrow casement are regular/placed well; French-door irregularity simplified. Features 3.0: Doric NW columns, rail, cornice band and north parapet chimney present; segmental dormers become small gable dormers barely visible in silhouette and an extra south chimney is added. Materials/color 4.0: WALL stucco palette [0.92,0.90,0.84], texture averages (235,229,217) for white stucco, roof baseColorFactor [0.30,0.31,0.34] (wall has baseColorTexture, no baseColorFactor). Footprint fit 3.5: 360.6 m2 rotated rectangle includes wrap/screened porches; NRHP point offset 28.1 m but plan matches.

Identity: Confident: exact Overture name 'Belmont Hall' and rotated plan/north gable/parapet chimney converge despite point offset.
