---
nrhp_ref: 00000608
name: Clifton, John, House
state: arkansas
county: miller
city: Texarkana
address: 1803 Pecan St.
gers_id: 119617fb-09e2-4ecd-9fd6-d47f513e0176
overture_version: 5
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03753318
lat: 33.43988665
eave_height_m: 4.3
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000608
sculpt: sculpt.py
anchor:
  lon: -94.03753318
  lat: 33.43988665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d1b76004688257c0f676f0b84db84040ad54ab0a688257c0c754b07c4cb8404067f6d445658257c0df686c544cb84040261e5036658257c0ef6bc94f4fb8404019faccfe658257c07e26b15a4fb84040e45938ff658257c0ccf10a444fb84040897b2c7d688257c08a5ea16a4fb840402457fb85688257c05bb22ac24db84040d1b76004688257c0f676f0b84db84040
  bbox:
  - -94.0376296
  - 33.4398294
  - -94.0374275
  - 33.4399236
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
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

# 00000608 — Clifton, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1908 single-story full-attic Prairie/Craftsman brick (American bond) house, front east; low-pitched asymmetrical hipped roof wide overhanging eaves exposed rafters, wide low dormers east+south, shed-roof wraparound porch on six massive square brick columns, beveled-glass entry+sidelights+stained transoms, ribbon of five tall 1/1 dining windows north, six chimneys (exterior north+south, four interior), 12ft ceilings. Section 7 read.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `119617fb-09e2-4ecd-9fd6-d47f513e0176` v5, score 39.7, dist 0.3 m,
area 170.9 m², sources Esri Community Maps, Microsoft ML Buildings, name None.
score 39.7 dist 0.3m area 171m2, margin 5.1 over adjacent 140m2 house north; cardinal 10.4x18.8m fits front-east plan. Identity confidence moderate (close neighbour).
Anchor = footprint ring vertex-mean (-94.03753318, 33.43988665), never the NRHP point
(-94.03747875799996, 33.43992198900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.4×18.8 m block on footprint axes
   (u at -90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 4.3 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 00000608 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/2/3 = 2.60
Verdict: HELD
Largest discrepancy: wraparound porch on six massive brick columns and wide dormers barely read; walls render tan, not American-bond brick
footprintProblem: none

Identity: moderate/identity_held: score 39.7 dist 0.3m but margin only 5.1 over adjacent house.
Critique: Hip roof, six chimneys and low massing present. Ribbon of five dining windows, beveled/stained entry and exposed rafters not legible; openings sparse/irregular.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
