---
nrhp_ref: 71000864
name: Washington Cotton Factory
state: utah
county: washington
city: Washington
address: On U.S. 91 (Frontage Rd. West)
gers_id: 78987fd7-02b7-48fc-9c89-69bfb76155b2
overture_version: 2
status: held
identity_held: true
lon: -113.51573520833334
lat: 37.12908279166667
eave_height_m: 10.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000864
anchor:
  lon: -113.51573520833334
  lat: 37.12908279166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008f19a88cff605cc0a21d818989904240f9ac212702615cc090e0a1838990424081142b5904615cc01363997e8990424021f5e85704615cc0c66f65e487904240108d936703615cc0f0ee12e68790424087eea36403615cc010142e9a8490424034f0486103615cc0fa6d3e6480904240ad01a5fcff605cc0352acb6b80904240d68052feff605cc08e0d38a6829042405f1ca6c700615cc0648e8aa4829042407d7a6ccb00615cc09d0a5d2e879042409b3a8f8aff605cc0f008b831879042408f19a88cff605cc0a21d818989904240
  bbox:
  - -113.5158904
  - 37.1289182
  - -113.515597
  - 37.1291973
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 71000864 — Washington Cotton Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1865-70 large sandstone cotton factory, one story then two additional stories added (three levels), long rectangular mill on Mill Creek; photo p.1 viewed looking east: long two-main-story stone elevation with regular small windows in two rows plus attic row, central door, lean-to shed at one end, gabled roof.

## Match decision

Candidate 78987fd7 nearest 8.7 m, score 31.3, 547 m2 complex trace; size/site convergence with documented factory, identity_held (below 34 threshold, merged trace). Documented mill block modelled within trace, not filling it.
Anchor = footprint ring vertex-mean (-113.51573520833334, 37.12908279166667), never the NRHP point
[-113.51551878699996, 37.12914659100005]. Footprint 547.3 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 10.2 m, total 13.4 m. Eave 10.2/ridge 13.4 m: three mill levels from photo vs ~26 m length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.20, identity-held)

Small square mill windows in two main rows + attic row on both long sides
(replacing tall/narrow windows), denser regular bays, roof pitch lowered
(eave 9.6/ridge 12.0 m), chimney smaller/seated. Identity stays HELD within
merged complex trace; documented mill modelled within, not filling, trace.
FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove the long stone mill form but do NOT prove identity/placement within the 547 m2 complex trace (score 31.3, below threshold), so identity stays HELD. Model windows are tall/narrow where photo shows small square windows in two rows plus attic row, and roof pitch is steeper than photo.
footprintProblem: merged
Regression check: Window rows regular, central door and end lean-to present, gable roof, no floating features; X marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Sandstone tan wall plausible; documented mill modelled within, not filling, merged trace. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity-held: cache proves long stone mill form but does NOT prove identity/placement within 547 m2 complex trace (score 31.3), so identity stays HELD.
footprintProblem: merged
Regression check: Stage 5 vs 3: windows now small/square in two rows plus attic row, roof pitch shallower, central door and end lean-to retained; no floating features.
Justification: Sandstone palette plausible, mill modelled within not filling merged trace; identity/footprint gate fails, ships held.
