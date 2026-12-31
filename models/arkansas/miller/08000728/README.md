---
nrhp_ref: 08000728
name: Hopkins Feed and Seed Store
state: arkansas
county: miller
city: Texarkana
address: 301 E. 3rd St.
gers_id: ed7d4893-4617-4d4c-acde-bc3287b6da4c
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.0359656
lat: 33.42537868
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000728.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000728.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000728
sculpt: sculpt.py
anchor:
  lon: -94.0359656
  lat: 33.42537868
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cd1720764b8257c088bd50c076b6404072193735508257c0ba81a73572b640402bcc310f4f8257c0216d2ddd6eb6404087ca1a504a8257c08368ad6873b64040cd1720764b8257c088bd50c076b64040
  bbox:
  - -94.0361455
  - 33.4252583
  - -94.0357857
  - 33.425499
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000728 — Hopkins Feed and Seed Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1922 one-story brick vernacular commercial feed/seed store, flat tar roof brick parapet, beveled SW corner entry facing Wood/3rd, front plate-glass band with recessed entries+transoms, cast-iron storefront columns, tall 4/6 metal awning windows sides/rear, plate glass wrapping NE side. Section 7 read. Chosen rectangle lacks bevel - flagged.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `ed7d4893-4617-4d4c-acde-bc3287b6da4c` v2, score 25.6, dist 14.4 m,
area 403.4 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score 25.6 dist 14.4m area 403m2 nearest 31.0x13.2m; assumptive <=25m identity_held; rejected 384m2 NE candidate across alley.
Anchor = footprint ring vertex-mean (-94.03596560, 33.42537868), never the NRHP point
(-94.03593146099996, 33.42561234900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.0×13.2 m block on footprint axes
   (u at -150°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 4.6 m / total 5.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 08000728 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/2/3 = 2.60
Verdict: HELD
Largest discrepancy: beveled SW corner entry absent and brick renders tan/gray
footprintProblem: none

Identity: identity_held assumptive: nearest dist 14.4m score 25.6.
Critique: One-story flat-parapet storefront with plate glass reads; cast-iron columns, transoms, awning windows and NE wrap not legible. Rectangle footprint lacks documented bevel.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
