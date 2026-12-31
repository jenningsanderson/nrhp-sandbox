---
nrhp_ref: '100000844'
name: Jackson--Wilson House
state: delaware
county: new_castle
city: Wilmington
address: 12 Red Oak Rd.
gers_id: d338746d-7785-4253-a1cd-18df74a91603
overture_version: 2
status: finished
lon: -75.5719704375
lat: 39.76584090625
eave_height_m: 6.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000844
anchor:
  lon: -75.5719704375
  lat: 39.76584090625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000456458c59be452c021c43afa04e2434051cdf6329be452c0e0922ddc03e24340ca6b257497e452c0974a896e07e24340f41b81d396e452c037c64e7809e2434071653f4198e452c012bc218d0ae243403b66eabf98e452c08a0c61eb08e24340f39ce39299e452c04f6a792f08e243405e08837c9ae452c0bfbdc6890ae24340d4049b849ce452c08521174108e2434021d0f46d9ce452c0738813f307e24340fdaebe709de452c0c716ddd506e2434038b066ae9de452c02c38729307e243405c3e92929ee452c01516815605e24340039da4549de452c022b0cd2104e2434063bf828f9ce452c057676b3304e24340456458c59be452c021c43afa04e24340
  bbox:
  - -75.5721785
  - 39.7657428
  - -75.5717057
  - 39.765947
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 100000844 — Jackson--Wilson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + photos viewed. 1914 "two-and-one half-story red brick Tudor Revival style dwelling designed in the English Cotswold idiom"; "irregular massing emphasized by projecting bays, steeply sloping gable roofs pierced by hipped roof dormers"; "pair of front projecting gable roofs that intersect with a hipped roof rear section and an intersecting gable roofed wing to the west"; garage wing "with its jerkinhead roof" to the east; "Three tall chimney stacks with their decorative pots"; leaded casements, Flemish bond, synthetic slate, shed-roof porch with arched opening, two-story octagonal bay on living-room wing, elliptical attic window.
No Mapillary used; nomination evidence sufficient.

## Match decision

Top candidate accepted (score >= 34 rule): GERS d338746d-7785-4253-a1cd-18df74a91603 v2,
score 115.0, dist 0.0 m, area 470.0 m2,
Overture height 5.820666790008545, name "Jackson-Wilson House",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Jackson-Wilson House'"], sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident — exact Overture name, point-in-footprint, large irregular footprint matches 8,300 sq ft house + garage wing.
NRHP point [-75.57199096699998, 39.76578903200004] (never the anchor). Anchor = footprint ring
vertex-mean (-75.5719704375, 39.76584090625), unverified.

## Model / stages / heights

1. Massing: Hipped rear section, two steep front projecting gables with shed-roof porch between, west living-room wing with octagonal bay, east connector + garage wing with jerkinhead-approx. roof and wide garage door, 3 chimney stacks with pots, dormers incl. eyebrow approx.
2. Openings/features: doors/windows/bays per Sec.7 and photos above.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys, dormers/porches as documented; lettering not modelled.

Eave 6.8 m, total 11.4 m (see sculpt.py SPEC note).
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Obtuse/curved wing angles simplified to the ANG=32 frame blocks inside the footprint; jerkinhead and eyebrow dormer approximated; bay-by-bay leaded casement pattern simplified. Render checked from rear: steep slate roofs, gables, chimneys and garage massing read.

## Judge reviews

# Judge review — 100000844 (Delaware New Castle tranche NJ2, wave 1)

Separate critical judge; did not sculpt this model. Evidence: README.md + sculpt.py, cached nomination text/photos in cache-NC2, candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ2/ and viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Final scores: 3.5/3.5/3.5/4.0/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Obtuse-angle west wing and two-story octagonal bay are straightened into frame blocks; the octagonal bay barely reads in silhouette.
footprintProblem: none
Identity confidence: confident

Justification: Massing: twin steep front projecting gables, hipped rear section, west living-room wing, connector and garage wing reproduce the irregular Tudor/Cotswold composition; curved/obtuse plan simplified to ANG=32 blocks and jerkinhead approximated. Openings: regular leaded-casement rhythm on gable ends/rear/garage, elliptical attic lights as discs, wide garage door; bay-by-bay leaded pattern simplified. Features: three tall stacks with pots, hipped dormers (gable approx.), eyebrow dormer approximated as gable dormer, shed porch with columns/rail, water table. Materials: red Flemish-bond brick and synthetic-slate roof correct. Footprint: exact name, point-in-footprint, large irregular plan; rectangular blocks only approximate curved footprint edges.
