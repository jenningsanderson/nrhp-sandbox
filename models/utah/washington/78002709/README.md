---
nrhp_ref: 78002709
name: Blake, Wallace, House
state: utah
county: washington
city: St. George
address: S of St. George
gers_id: 50ce73f6-fef8-4a34-a916-665a10771da4
overture_version: 2
status: held
identity_held: true
lon: -113.60533500000001
lat: 37.046769000000005
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002709
anchor:
  lon: -113.60533500000001
  lat: 37.046769000000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000010070951be665cc04a7cee04fb85424082e2c798bb665cc08b6b7c26fb854240535e2ba1bb665cc0ba8784effd8542405d70067fbf665cc07898f6cdfd85424074b2d47abf665cc05bb39597fc854240f8c43a55be665cc0fcaa5ca8fc85424010070951be665cc04a7cee04fb854240
  bbox:
  - -113.605438
  - 37.046723
  - -113.6052
  - 37.046812
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 78002709 — Blake, Wallace, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

One-story three-bay coursed-rubble limestone farmhouse, stone chimney at east gable end, centered rear projecting bay with hipped roof forming T, east wing extending back forming L, lean-to shed along east side; flat wood lintels, largest windows flanking original entry; granary west. Photo p.1 viewed front/east side looking northwest: stone cottage, steep shingle gable, lower wing with open shed porch.

## Match decision

Candidate 50ce73f6 nearest 23.4 m, score 16.6, 165 m2 L-trace; size/form convergence only, identity_held.
Anchor = footprint ring vertex-mean (-113.60533500000001, 37.046769000000005), never the NRHP point
[-113.60502869599998, 37.04693356700005]. Footprint 164.7 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.6 m. Eave 3.6/ridge 5.6 m one story from photo vs ~15 m combined length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.00, identity-held)

Model compacted within trace (no longer sprawling to trace edges), open
lean-to shed porch on columns inside trace along east wing, stone chimneys
smaller and seated at gable/rear, windows on all elevations in regular
rhythm. Identity stays HELD (trace identity unproven). FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove a compact coursed-rubble limestone farmhouse with T/L wings and open shed, but do NOT prove this 165 m2 L-trace 23.4 m away (score 16.6) is that house, so identity stays HELD. Model sprawls longer than photo with oversize chimneys.
footprintProblem: unsure-match
Regression check: Windows sparse/regular, shed porch open, hip/gable roof mix simplified, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Pale limestone wall plausible; footprint identity unproven. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity-held: cache proves compact coursed-rubble limestone farmhouse with T/L wings/open shed but does NOT prove this 165 m2 L-trace 23.4 m away (score 16.6) is that house, so identity stays HELD; model sprawls longer than photo.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: chimneys smaller/stone, shed porch open at az90; windows sparse/regular, no floating features.
Justification: Pale limestone palette plausible; footprint identity unproven and mean below bar, ships held.
