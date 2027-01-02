---
nrhp_ref: '79001656'
name: Doughton, Robert L., House
state: north-carolina
county: alleghany
city: Laurel Springs
address: NC 18
gers_id: f9f227c9-7210-444e-afdf-1900dd9bf603
overture_version: 3
status: finished
held_reason: null
lon: -81.26526895
lat: 36.41062921
eave_height_m: 6.3
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001656
  nara_nomination: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/79001656.pdf
sculpt: sculpt.py
anchor:
  lon: -81.26526895
  lat: 36.41062921
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000001689096af85054c05d86a4bb90344240c85eeffef85054c0268117c7923442401a266431fb5054c0868f88299134424014c2b4b9fb5054c0a95f330a9334424019202cbefc5054c086ff194a9234424091e39876fb5054c0f37ffdc68d344240749f77befa5054c022bce24e8e3442409e38ca0bfa5054c0eef60fd88b34424033e43334f95054c0d0679b768c34424009c1aa7af95054c0e7ebe86e8d3442406fd40ad3f75054c0999020a68e3442401689096af85054c05d86a4bb90344240
  bbox:
  - -81.2654262
  - 36.4105177
  - -81.265126
  - 36.4107373
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: f822895a-9030-4139-b882-fcada65fef88 F2
  rejudge_agent: 8773f098-1db1-4d51-a71b-31ec149111a8 RJ2 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001656 — Doughton, Robert L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

1899 two-story frame late Queen Anne farmhouse, plain white weatherboard, cinderblock foundation; large frame box under steeply pitched hip roof with two-story one-bay gable-roof projection from left side of each elevation (pinwheel plan), shingled gable tympana, wide frieze board, curvilinear sawn/turned eave brackets returning on projection gables; hip-roof porch across front (east) and halfway along south, plain square posts, shallow gable over entrance bay with V-pattern sawn boards, flagstone porch floor; 2/2 sash plain surrounds except large picture windows flanking front entrance, four-panel front door with sidelights, small 6/1 window in front gable, diamond louvred vents other gables, gable dormer double 6/1 centered on front roof; one-story kitchen NW rear + narrow two-story hip-roof rear addition. NPS PDFs not digitized; NARA nomination PDF Section 7 read.
Evidence quality: NARA nomination text (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `f9f227c9-7210-444e-afdf-1900dd9bf603` v3, score 45.0, dist 8.0 m,
area 334.2 m², sources OpenStreetMap, Microsoft ML Buildings.
score 45.0, dist 8.0 m, name 'Doughton Hall Bed & Breakfast' (name-sim 0.52), area 334.2 m2 irregular pinwheel outline; margin 45 over neighbour 85 m away.
Anchor = footprint ring vertex-mean (-81.26526895, 36.41062921), never the NRHP point
(-81.26503763499994, 36.41061470600005).
Identity held: no.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at -65.3°, 17.0×14.0 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.
5. Fix round (stage-5, judge HELD 3.2): massing rebuilt inside the footprint plan u[-14.4,11.5] x v[-8.9,10.4] (main box inset by wrap porch, front/south gabled projections, narrow two-story rear addition, one-story NW kitchen); porch roofs hipped, shallow entrance-bay gable added, dormer given double 6/1, diamond vents in south/kitchen gables; undocumented chimneys removed.

Heights eave 6.3 m / total 10.2 m inferred from documented storey
count and form (Overture height: 5.932561874389648). Palette WALL [0.92, 0.9, 0.85, 1],
ROOF [0.34, 0.32, 0.31, 1], ACCENT [0.62, 0.58, 0.52, 1], texture wood.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — alleghany/79001656 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/3.5/3/4/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Model spans u -11.5..11.3 m / v -10.2..9.8 m against a 17x14 m frame, projecting well beyond the pinwheel footprint; two chimneys are modelled with no chimney evidence cited.
footprintProblem: wrong-shape

## Critique
Massing/roof: steep hip main box with gabled projections and rear kitchen evokes the pinwheel, but only three projections, narrow two-story rear addition missing, porch roofs are flat slabs not hip, entrance-bay shallow gable absent. Openings: large picture windows flanking front door, regular 2/2 rhythm, front gable 6/1 present; dormer double 6/1 modelled single, diamond vents other gables absent. Features: wrap porch front+south, dormer, frieze band and brackets present; V-pattern gable boards, shingled tympana, flagstone floor absent. Materials: white weatherboard/dark roof correct. Footprint: name match and pinwheel outline credible (score 45), but geometry overshoots it on every side.

## Regression / detail check
Regression/detail: invented chimneys are complexity without evidence — document or remove. Windows regular; porch slab silhouette is the main detail failure. Fix: shrink massing inside footprint, hip the porch, add entrance gable.

## Independent re-judge RJ2 (stage-5; did not sculpt or fix)

Evidence basis: README evidence (NARA nomination Section 7, NPS not digitized, no photos), sculpt.py inspection, footprint in sculpt frame u -14.4..11.5 m / v -8.9..10.4 m matching the modelled plan bounds, candidate.gltf identical to rounds/stage-5.gltf, render via pipeline/render_gltf_png.py. Scores: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/4/3.5/4/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Only front and south pinwheel projections are modelled as such (rear/north sides are rear addition/kitchen), and shingled gable tympana, V-pattern entrance boards and door sidelights are absent, so the Queen Anne surface detail is thinner than the nomination.
footprintProblem: none

Critique: Stage-5 fix verified: massing contained inside footprint plan bounds, porch roofs hipped (front + halfway along south), shallow entrance-bay gable added, dormer double 6/1, diamond vents in south/kitchen gables, undocumented chimneys removed, narrow two-story rear addition and one-story NW kitchen present. Massing: steep hip main box with gabled projections reads pinwheel/Queen Anne in render. Openings: picture windows flanking door, regular 2/2 rhythm, front gable 6/1, dormer pair all present. Features: wrap porch with square posts, frieze/brackets (front), flagstone-toned deck; tympana/V-boards/sidelights missing. Materials: white weatherboard, dark roof correct. Footprint: score 45.0, pinwheel outline, model contained; name variant 'Doughton Hall' noted but identity credible.
Regression check: No regression vs stage-3 -- shrinking inside footprint, hipping porch and removing invented chimneys improve fidelity without irregularizing windows; added entrance gable/dormer pair/diamond vents are documented. Silhouette: hip/gable/dormer hierarchy correct, no signage/statue issue.
