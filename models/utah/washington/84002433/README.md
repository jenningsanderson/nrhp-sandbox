---
nrhp_ref: 84002433
name: Butler, William F., House
state: utah
county: washington
city: St. George
address: 168 S. 300 West
gers_id: 0627a730-91b4-4aac-a5d2-5a9e081f3725
overture_version: 2
status: held
identity_held: true
lon: -113.5901225125
lat: 37.1051014875
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002433
anchor:
  lon: -113.5901225125
  lat: 37.1051014875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dd22d51cc5655cc09becfa60748d42402f7ab82ec6655cc0716d4d5f748d42409bbae12dc6655cc08ae365f2728d42403ca1d79fc4655cc04822eaf4728d424072416c9fc4655cc0849cf7ff718d424097c4fe57c2655cc06c5a2904728d42402063ee5ac2655cc02959f388768d42403c42171ec5655cc0409bc184768d4240dd22d51cc5655cc09becfa60748d4240
  bbox:
  - -113.5902211
  - 37.1050415
  - -113.5899868
  - 37.1051799
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 84002433 — Butler, William F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Pre-1890 adobe T-plan house built in stages, exposed adobe brick on cut red sandstone foundation, tall flat-arched 6/6 sash, steep 12/12 gables with cornice returns, original porch + newer south/west porch on columns, 1983 frame addition NW corner low hip; granary/cellar separate. Photo p.1 viewed east facade: cross-gable front, porch right, tall narrow windows.

## Match decision

Candidate 0627a730 nearest 8.1 m, score 31.9, 248 m2 complex trace at 168 S 300 West; identity_held (below 34, staged additions).
Anchor = footprint ring vertex-mean (-113.5901225125, 37.1051014875), never the NRHP point
[-113.58992170799996, 37.105211508000025]. Footprint 247.7 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.4 m. Eave 5.2/steep ridge 8.4 m from photo vs ~15 m depth.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.30, identity-held)

Staged masses distinguished: 1983 frame NW addition in cream trim siding
with shadow lines, lower hip, stepped below adobe blocks; cut sandstone
foundation bands in dark accent vs exposed adobe; cornice-return trim on
cross gable; west porch pulled inside trace; chimneys smaller/seated;
denser tall flat-arched sash rhythm. Identity stays HELD. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove the staged adobe T-plan house with porches, but do NOT prove this 248 m2 complex trace (score 31.9) is that house, so identity stays HELD. Model reads longer/more regular than the staged additions in photo p.1 and frame NW addition is not distinguished.
footprintProblem: unsure-match
Regression check: Porches open on columns, tall flat-arched sash regular, steep gables with returns, chimneys present, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Adobe tan wall plausible, exposed adobe/sandstone foundation distinction weak; footprint identity unproven. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity-held: cache proves staged adobe T-plan house with porches but does NOT prove this 248 m2 complex trace (score 31.9) is that house, so identity stays HELD; model reads longer/more regular than staged additions, frame NW addition not distinguished.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: porches open on columns, tall flat-arched sash regular, steep gables, dark foundation band; no floating features.
Justification: Adobe tan palette plausible; footprint identity unproven, ships held.
