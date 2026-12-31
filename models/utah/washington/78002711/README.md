---
nrhp_ref: 78002711
name: Covington, Robert D., House
state: utah
county: washington
city: Washington
address: 200 N. 200 East
gers_id: 11d4022f-a858-46bb-9093-cfd97d4e1d81
overture_version: 2
status: held
identity_held: true
lon: -113.50614197499999
lat: 37.1347103
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002711.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002711.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002711
anchor:
  lon: -113.50614197499999
  lat: 37.1347103
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000608f899466605cc0e0dbf4673f91424066ab819c66605cc0ff428f183d914240bca1dfad62605cc05213d8f73c91424080e552a662605cc033ac3d473f914240608f899466605cc0e0dbf4673f914240
  bbox:
  - -113.5062629
  - 37.1346731
  - -113.5060211
  - 37.1347475
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 78002711 — Covington, Robert D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1859 two-story + basement red sandstone central-hall I-house 21x39 ft facing south, two end chimneys, west side stuccoed after fire; one-story stuccoed north addition 12.5x39 ft flat roof; matching front/back second-level porches with railings, rebuilt front porch wrapping west/east; photo p.1 viewed west side from southwest: double porch, balcony, stone foundation.

## Match decision

Candidate 11d4022f nearest 20.6 m, score 19.4, 166 m2 long trace at 200 N 200 East; documented 11.9 m house + north addition modelled within trace, identity_held.
Anchor = footprint ring vertex-mean (-113.50614197499999, 37.1347103), never the NRHP point
[-113.50644928099996, 37.13467398900008]. Footprint 166.0 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 8.8 m. Eave 6.4/ridge 8.8 m two stories from photo vs 11.9 m documented width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.50, identity-held)

West elevation stuccoed skin in trim vs red sandstone elsewhere; flat-roof
north addition in stucco trim with panelized flat slab + parapet/coping,
distinct from main block; house shifted north so double front porch (both
levels, wrapping west) sits inside trace; denser south/north bays; end
chimneys smaller/seated; dark stone foundation. Identity stays HELD.
FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove the two-story red sandstone I-house with double porches, but do NOT prove this 166 m2 long trace (score 19.4) is that house, so identity stays HELD — even though quality scores otherwise reach the bar, footprint fit <3. West stuccoed elevation and flat-roof north addition are not clearly distinguished.
footprintProblem: unsure-match
Regression check: Double porches open and wrapping, railings present, end chimneys, windows regular, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Red sandstone wall plausible; documented 21x39 ft house + addition modelled within unproven trace. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity-held: cache proves two-story red sandstone I-house with double porches but does NOT prove this 166 m2 long trace (score 19.4) is that house, so identity stays HELD.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: west stuccoed elevation and flat-roof north addition now distinguished in cream, double porches open/wrapping with railings, end chimneys; no floating features.
Justification: Red sandstone palette plausible; documented house+addition modelled within unproven trace, ships held.
