---
nrhp_ref: 80003989
name: Woodward School
state: utah
county: washington
city: St. George
address: 100 West and Tabernacle Sts.
gers_id: 983ae64e-04b2-4ff5-9a85-b6b80f9f13a8
overture_version: 2
status: held
identity_held: true
lon: -113.58491488
lat: 37.10785982
eave_height_m: 10.8
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003989
anchor:
  lon: -113.58491488
  lat: 37.10785982
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000873b72ff6c655cc07d4befd1d18d424054feb5bc72655cc09b649a9fd18d4240a2c90fa672655cc0c23ef0e7ca8d42404b68dce56c655cc0a425451acb8d4240394206f26c655cc0138dff4cce8d4240873b72ff6c655cc07d4befd1d18d4240
  bbox:
  - -113.585128
  - 37.1077547
  - -113.5847716
  - 37.1079657
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 80003989 — Woodward School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1897-1900 two-story rough-faced red sandstone school, truncated hipped central mass, gabled bays each elevation with patterned-shingle pent ends, wide eaves and brackets, hipped bell tower atop main entrance pavilion, round-arched east/west entrances, windows in groups of 3-4, WOODWARD sign; photo p.1 viewed west elevation: central tower with open belfry and tall spire.

## Match decision

Candidate 983ae64e nearest 18.1 m, score 21.9, 706 m2 at 100 West/Tabernacle; size/form convergence, identity_held.
Anchor = footprint ring vertex-mean (-113.58491488, 37.10785982), never the NRHP point
[-113.58460760199995, 37.107760789000054]. Footprint 705.8 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 10.8 m, total 19.5 m. Eave 10.8/hip 14.2, bell tower spire 19.5 m from photo vs ~29 m length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.30, identity-held)

Tall slender spire in trim/white (total 22.5 m) replacing short flat
pyramid, open white belfry columns around dark arched core, chimney
smaller/seated. Identity stays HELD (trace identity unproven).
FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/4/3/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove the red sandstone school with hipped bell tower and tall spire, but do NOT prove this 706 m2 trace (score 21.9) is that school, so identity stays HELD. Model belfry cap is a short flat pyramid vs tall spire in photo p.1.
footprintProblem: unsure-match
Regression check: Gabled bays each elevation, round-arched entrances, windows in regular groups of 3-4, open belfry; no floating features. WOODWARD sign absent.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Red sandstone wall plausible; footprint identity unproven. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/4/4/3.5/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Identity-held: cache proves red sandstone school with hipped bell tower/tall spire but does NOT prove this 706 m2 trace (score 21.9) is that school, so identity stays HELD; belfry now closed-looking under spire.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: short flat belfry cap replaced by tall cream spire, gabled bays, round-arched entrances, windows in groups; no floating features.
Justification: Red sandstone palette plausible; scores reach bar but identity/footprint gate fails, ships held.
