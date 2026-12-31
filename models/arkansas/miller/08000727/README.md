---
nrhp_ref: 08000727
name: Cotton Belt Railroad Office Building
state: arkansas
county: miller
city: Texarkana
address: 312 E. Broad St.
gers_id: 77f8ab9d-57b7-4ffd-885c-27f601ec2196
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03969867
lat: 33.42437717
eave_height_m: 8.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000727
sculpt: sculpt.py
anchor:
  lon: -94.03969867
  lat: 33.42437717
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000abb6f6998e8257c040868e1d54b6404053b9e4138d8257c00d0fab894fb6404083fb010f8c8257c0745655794cb640401ffa4910898257c0e333d93f4fb640400335c698858257c03b59c57652b640402bf0ba23888257c00789fe1a5ab64040abb6f6998e8257c040868e1d54b64040
  bbox:
  - -94.0399537
  - 33.4242088
  - -94.0394041
  - 33.4246248
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000727 — Cotton Belt Railroad Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1910 two-story brick/stucco vernacular Italianate Cotton Belt office, flat tar roof stucco parapet dentil cornice, front center two-story bay with brick pilasters (also outer corners), entry + arched 2nd window center, plate-glass storefronts flanking, three arched bays each side second story with metal grills above, cornice band above first floor, blank NW side, rear arched windows + loading dock. Section 7 read.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `77f8ab9d-57b7-4ffd-885c-27f601ec2196` v2, score 24.1, dist 15.9 m,
area 1236.0 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score 24.1 dist 15.9m area 1236m2 nearest, 42.2x30.4m; assumptive <=25m, oversize/possibly merged downtown block flagged identity_held.
Anchor = footprint ring vertex-mean (-94.03969867, 33.42437717), never the NRHP point
(-94.04011173899994, 33.424386792000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.2×30.4 m block on footprint axes
   (u at -150°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 8.0 m / total 8.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 08000727 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: center two-story bay, arched second-story bays, pilasters and dentil cornice do not read
footprintProblem: merged

Identity: identity_held assumptive: dist 15.9m score 24.1, possible merged footprint.
Critique: Flat-roof block with crude storefronts; brick/stucco Italianate detail absent. 42.2x30.4m/1236m2 outline is oversize for the described office and likely merged downtown fabric.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
