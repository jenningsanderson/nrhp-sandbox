---
nrhp_ref: 71000861
name: Wells Fargo and Company Express Building
state: utah
county: washington
city: Silver Reef
address: Main St.
gers_id: a996af49-c515-48c9-90fb-353c22c99706
overture_version: 2
status: finished
identity_held: false
lon: -113.36741635
lat: 37.253045625
eave_height_m: 5.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000861
anchor:
  lon: -113.36741635
  lat: 37.253045625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007c2f192282575cc0f66805e165a04240c2734a9b85575cc02535594865a042408672a25d85575cc02dbc81b861a04240412e71e481575cc06830575062a042407c2f192282575cc0f66805e165a04240
  bbox:
  - -113.3675297
  - 37.2529822
  - -113.367303
  - 37.2531091
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 71000861 — Wells Fargo and Company Express Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1877 one-story red sandstone express building, tooled range ashlar front, coursed rubble sides, single-slope roof with parapet front and sides, four segmental-arched front doorways (paired glazed six-light doors, transoms, arched glass above), steel shutters, basement stable below; photo p.1 viewed: five arched bays, WELLS FARGO sign band, stepped parapet.

## Match decision

Candidate a996af49 named 'Wells Fargo and Company Express Building', point-in, score 115.0, 228 m2; accepted.
Anchor = footprint ring vertex-mean (-113.36741635, 37.253045625), never the NRHP point
[-113.36746106499999, 37.253033420000065]. Footprint 228.4 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name Wells Fargo and Company Express Building. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 5.9 m. Parapet 5.4 m one tall story + basement from photo vs 19 m frontage.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.30)

Flat/single-slope roof kept flat: low shed slab behind raised front/side
parapet with trim coping, no pyramidal cap; stepped parapet blocks integrated
with coping; invented side arches replaced by small square rubble-side
windows; steel shutters as dark panels flanking front arches; wall colour
desaturated toward red sandstone. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 2.5/3.5/3/3/4.5 = 3.30
Verdict: HELD
Largest discrepancy: Roof is a dark pyramidal/hipped cap rising to a central apex, contradicting documented single-slope roof with front/side parapet and the flat parapet elevation in photo p.1 — flat/low roof not kept flat.
footprintProblem: none
Regression check: Five arched front bays regular and sign band present, but arched openings also invented on side elevations; no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named point-in footprint 228 m2 fits; red sandstone too saturated/brick-like, tooled ashlar vs rubble distinction absent. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Deep near-square plan and arched openings carried onto side elevations vs photo front of five arched bays; sign lettering absent.
footprintProblem: none
Regression check: Stage 5 vs 3: pyramidal cap replaced by single-slope roof behind front/side parapet; arched bays regular, no floating features.
Justification: Named point-in footprint 228 m2 fits; red sandstone palette plausible. Meets pass bar.
