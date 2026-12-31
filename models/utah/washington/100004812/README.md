---
nrhp_ref: 100004812
name: Christensen, Herbert & Lillian, House
state: utah
county: washington
city: Springdale
address: 980 Zion Park Blvd.
gers_id: f43d8c3f-57cf-4860-bc7a-2218e5d09776
overture_version: 2
status: held
identity_held: false
lon: -113.001055025
lat: 37.18829225
eave_height_m: 3.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004812
anchor:
  lon: -113.001055025
  lat: 37.18829225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000413c9a10f405cc0c3b986191a984240d3b36a2112405cc0aa29c93a1c984240a32c32f012405cc0581d39d2199842409eebfb7010405cc071adf6b0179842400413c9a10f405cc0c3b986191a984240
  bbox:
  - -113.0011559
  - 37.188223
  - -113.0009541
  - 37.1883615
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
---

# 100004812 — Christensen, Herbert & Lillian, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1930-36 1.5-story storybook/Tudor-Craftsman cottage, 23x44 ft, narrow end to street, facade angled southeast; stucco with cobblestone tapered corner piers and window surrounds, sandstone foundation, steep wood-shingle roof hipped front/rear with bellcast eaves and ball finials, two south dormers + one north, recessed porch at southeast corner, paired front windows under decorative stone arches with keystones, brick chimney center-south of ridge. Nomination photos viewed (front/south).

## Match decision

NRHP point is ~780 m west of the house; candidates there rejected. Reassigned to f43d8c3f at published 980 Zion Park Blvd location (37.188286,-113.000986), 141 m2, Shell station NE as in inn directions; size/orientation converge with 23x44 ft + porch/wing.
Anchor = footprint ring vertex-mean (-113.001055025, 37.18829225), never the NRHP point
[-113.00976999999995, 37.188244000000054]. Footprint 141.3 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 7.2 m. Eave 3.4/ridge 7.2 m: steep 1.5-story roof from photo vs 7.0 m facade width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.10)

Steep front/rear gables replace hipped roof, bellcast eave skirt + brackets,
tapered stacked cobblestone corner piers (roof-brown vs stucco) + cobble row
above foundation, larger paired stone-arch front windows with trim keystones
and gable arch window, hexagonal porch column on sandstone pier, larger
dormers, brick chimney smaller and seated into slope, ball finials on gable
apexes. FOOTPRINTS unchanged; identity/footprint held status unchanged
(oversize trace, documented 23x44 ft house modelled within it).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Steep front gable, cobblestone tapered corner piers and stone window arches/keystones of photo p.1 are largely absent — roof reads hipped, corners plain, chimney an oversize dark block; recessed porch/dormers only approximate.
footprintProblem: too-big
Regression check: Dormer/window rhythm regular and porch open, no floating features; silhouette finials/bellcast eaves missing at documented scale. X window marks are renderer artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Reassigned identity is convincing by address/size, but 141 m2 trace is oversize vs documented 23x44 ft (94 m2) house; stucco cream ok, cobblestone/sandstone palette absent (only wall/trim/roof/accent). Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/3.5/3/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Footprint trace 141 m2 remains oversize vs documented 23x44 ft (94 m2) house; model wall/roof cream/brown vs photo (Text p.19 Photographs 1-2; no Photos.pdf in cache) green stucco, grey wood shingles, red trim.
footprintProblem: too-big
Regression check: Stage 5 vs 3: steep front gable/hip, tapered cobble corner piers, stone arches, dormers, finials and smaller chimney now read; no floating features, window rhythm regular.
Justification: Pass bar mean>=3.5, no category<3, footprint>=3. Form much improved but footprint-fit 2.5 fails gate; ships held.
