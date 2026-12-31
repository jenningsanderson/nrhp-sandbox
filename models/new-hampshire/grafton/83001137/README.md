---
nrhp_ref: 83001137
name: Ashland Junior High School
state: new-hampshire
county: grafton
city: Ashland
address: 12 School St.
gers_id: 8433169d-4d4d-4699-b008-00de82b15d76
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-2): historic block subset inside 3430m2
  merged Ashland Elementary footprint, anchor/identity of subset unverified, footprint
  fit 2 (JUDGE stage-6 re-judge)'
lon: -71.63457215714286
lat: 43.69732310952381
eave_height_m: 9.2
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001137
sculpt: sculpt.py
anchor:
  lon: -71.63457215714286
  lat: 43.69732310952381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000b3d30feaa2e851c003fdcfab4bd94540f7562426a8e851c08969954f45d9454034924e6ea5e851c0e57e87a240d94540e3e71ac1a1e851c05484e51945d94540424f1432a1e851c0fb3e1c2444d945402539059ea0e851c0fb2477d844d9454010e1044b9ae851c09b13c5f539d94540990cc7f399e851c0dc5e775f3ad945408f84228296e851c02194f77134d945409070b5a995e851c0af905e7935d945408497851b95e851c0eb0a6c8434d9454085e2d8c493e851c0defa552536d9454090bb085394e851c00dc1711937d945409dc8827893e851c05afc5c2338d9454053d6cadf98e851c056d80c7041d945409a547e6399e851c04ae8d3cf40d945406e1f4d509ee851c0c32d1f4949d945404bf37d279ce851c0dfde35e84bd9454059a2b3cca2e851c056eafe5657d94540c9207711a6e851c0b2e54b5e53d94540cbd0c2afa2e851c026cd7a8c4dd94540b3d30feaa2e851c003fdcfab4bd94540
  bbox:
  - -71.635263
  - 43.696913
  - -71.6340009
  - 43.6979779
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-2): historic block subset inside
    3430m2 merged Ashland Elementary footprint, anchor/identity of subset unverified,
    footprint fit 2 (JUDGE stage-6 re-judge)'
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001137 — Ashland Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Brick school, granite foundation, basement+two classroom floors+hall under mansard, rectangle five bays wide four deep, three-bay central pavilion projecting from south facade, square wooden belfry concave roof, one-story open porches flanking pavilion, segmental-arch 6/6 windows in recessed panels, brick pilasters/frieze/corbel table, paired brackets, mansard twelve dormers. Photo 1 viewed.

## Match decision

Chosen 8433169d v4 score131.7 point-in area3430.1 name Ashland Elementary School - MERGED complex footprint, far larger than historic block; model is historic block subset centred near NRHP point inside footprint, identity_held, modern additions omitted.
Identity: assumptive identity_held: point-in merged Ashland Elementary footprint 3430m2; historic block modelled only at NRHP point, additions not modelled.
Anchor = footprint ring vertex-mean (-71.63457215714286, 43.69732310952381), never the NRHP point [-71.63446119199995, 43.697265912000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at -30.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): plain hip replaced by two-tier mansard (steep lower + inset shallow upper); dormers brought to the documented twelve (5 south, 5 north, 1 each end) at regular rhythm; belfry cap rebuilt as stepped concave tiers with arched openings on all four faces and finial. Historic block remains modelled at nomination size inside the 3430m2 merged Ashland Elementary footprint, modern additions omitted -- footprint/identity held as recorded, not fixable in geometry.

6. Stage-6 fix (re-judge after stage 5): historic block remains at nomination size inside the 3430 m2 merged Ashland Elementary footprint (anchor/identity held, not fixable in geometry); honest geometry improvement -- flanking porches made genuinely open (solid porch walls removed; deck, corner posts, side rails, roof slab), brick pilasters between front/end bays for the recessed-panel rhythm, and corbel table/paired brackets carried round back and ends. Twelve-dormer and window rhythm unchanged.

Heights eave 9.2 m / total 17.6 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 83001137 Ashland Junior High School
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Historic block sits inside a 3430m2 merged school footprint; anchor/identity of the subset is unverified.
footprintProblem: merged
Brick school, central pavilion, flanking porches and square belfry are recognisable.
Segmental-arch windows in regular bays are good; mansard is a hip with seven dormers versus twelve documented.
Belfry cap is pyramidal, not concave; corbel/frieze bands are present.
Modern additions omitted from merged Ashland Elementary outline; footprint fit fails.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Historic block remains a subset inside the 3430m2 merged Ashland Elementary footprint; anchor/identity unverified.
footprintProblem: merged
Stage-5 two-tier mansard, documented twelve dormers at regular rhythm, and stepped concave belfry cap with arches on all faces fix the stage-3 silhouette defects.
No window regression. Improvement over prior 3.2, but merged footprint fit still fails the bar.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Historic block remains a subset inside the 3430m2 merged Ashland Elementary footprint; anchor/identity unverified.
footprintProblem: merged
Stage-6 genuinely open flanking porches, brick pilasters in recessed-panel rhythm, and corbel/brackets carried round back/ends improve the model with no window/dormer regression (twelve dormers kept).
Improvement within prior 3.4 band; merged footprint fit still fails the bar and is not fixable in geometry.
