---
nrhp_ref: '73001302'
name: Gibbs House
state: north-carolina
county: carteret
city: Beaufort
address: 903 Front St.
gers_id: 957d1f68-ae91-4632-8cb3-8d9782224425
overture_version: 4
status: finished
held_reason: null
lon: -76.654755
lat: 34.71930425
eave_height_m: 6.9
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001302
  nc_hpo_nomination: http://files.nc.gov/historic-preservation/nr/CR0004.pdf
sculpt: sculpt.py
anchor:
  lon: -76.654755
  lat: 34.71930425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006dca15dee52953c086e81038125c41406002b7eee62953c0902e36ad145c4140d027f224e92953c01475e61e125c4140ddef5014e82953c039b35da10f5c41406dca15dee52953c086e81038125c4140
  bbox:
  - -76.654855
  - 34.719227
  - -76.654655
  - 34.719381
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001302 — Gibbs House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1851 Greek Revival frame house, five bays wide x four deep, nearly square/boxlike, very shallow hip roof with unusually wide boxed eaves below molded cornice, two interior chimneys with molded caps, low stuccoed-brick foundation; two-tier porch protecting three central bays of main (south) facade, four paneled square posts with molded caps at each level, balustrade with bulbous turned balusters; central entrance wide single door with sidelights under five-light transom; large windows 9/9 first level, 9/6 second, louvered shutters front; one-story hip-roof rear porch, ca.1900 one-story kitchen wing NE corner. NPS PDFs not digitized; NC HPO nomination PDF (CR0004) Section 7 read via text extract.
Evidence quality: NC HPO nomination text (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `957d1f68-ae91-4632-8cb3-8d9782224425` v4, score 34.9, dist 5.1 m,
area 155.9 m², sources Microsoft ML Buildings.
score 34.9, dist 5.1 m, area 155.9 m2 rectangle 15.1x10.3 m (5-bay front x 4-bay depth), margin 34.9 over neighbours >130 m away.
Anchor = footprint ring vertex-mean (-76.65475500, 34.71930425), never the NRHP point
(-76.65490698399998, 34.71932019500008).
Identity held: no.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 35.3°, 15.1×10.3 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.

Heights eave 6.9 m / total 8.7 m inferred from documented storey
count and form (Overture height: None). Palette WALL [0.9, 0.88, 0.82, 1],
ROOF [0.38, 0.36, 0.34, 1], ACCENT [0.25, 0.27, 0.3, 1], texture wood.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — carteret/73001302 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3.5/4/4/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Kitchen wing and rear porch project beyond the 15.1x10.3 m footprint with approximate placement; documented louvered front shutters and sidelights/transom absent.
footprintProblem: none

## Critique
Massing/roof: boxy two-story block, shallow hip with wide boxed eaves (0.85 m overhang) and one-story NE kitchen wing match the Greek Revival description. Openings: five-bay front, four-deep sides, large regular sash both levels; upper central door plausible for two-tier porch but not explicitly documented. Features: two-tier porch over central three bays with four posts/level and rails is the identity feature and is present; rear porch, two interior chimneys with caps, cornice band present. Materials: white frame, dark roof, dark accent plausible but roof/shutter colors undocumented. Footprint: score 34.9, rectangle fits 5x4 bays; appendages outside polygon keep fit from scoring higher.

## Regression / detail check
Regression/detail: porch rails/posts regular, no invented ornament; chimneys correctly interior. Shutters are the missing silhouette/detail item on the front.
