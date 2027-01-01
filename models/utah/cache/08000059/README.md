---
nrhp_ref: 08000059
name: Mendon Station
state: utah
county: cache
city: Mendon
address: 95 N. Main St.
gers_id: 653c78c2-5760-4ad7-bfa2-9a957cc8a85e
overture_version: 2
status: finished
held_reason: null
lon: -111.97676441000002
lat: 41.70958047
eave_height_m: 4.3
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000059
anchor:
  lon: -111.97676441000002
  lat: 41.70958047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ee32b21a81fe5bc0c2ffb16bd6da44404011305f83fe5bc0fdbb3e73d6da4440c9af1f6283fe5bc0a534f680d4da444057af22a383fe5bc03af4cc81d4da4440b1f787d283fe5bc0c8c22165d5da4440ebaddc6685fe5bc045402a6ad5da4440bc29406f85fe5bc00d54c6bfcfda444052adcfe682fe5bc03cd862b7cfda4440c90ee0e382fe5bc0f467e498d1da444029ef3e2281fe5bc0e22a0593d1da4440ee32b21a81fe5bc0c2ffb16bd6da4440
  bbox:
  - -111.9768942
  - 41.709464
  - -111.9766299
  - 41.7096695
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000059 — Mendon Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

Rectangular one-story orange tap-brick station approx 46x30 ft wide end facing Main east, all roof sections hipped wood shingles wide eaves, facade slightly off-centre projecting box-bay hipped roof signboard MENDON, narrow 4/6 windows concrete sills khaki fascia, 2005 annex west 21x32 ft similar masonry + 24 ft covered patio south on two brick piers, breezeway. Photos PDF undigitized; text only, lettering not modelled.

## Match decision

Named candidate 'Mendon Station', score 51.0, dist 14.0 m, margin 19.3; accepted.
Anchor = footprint ring vertex-mean (-111.97676441000002, 41.70958047),
never the NRHP point [-111.97678792099998, 41.70933739800006]. Footprint 395.3 m2,
dist 14.0 m, score 51.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Mendon Station. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.3 m, total 6.5 m. 1-story station; eave 4.3/ridge 6.5 inferred; Overture h 4.50. Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Judge reviews

# JUDGE — 08000059 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; dimensions/elevations in Section 7 make form text-verifiable. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Box-bay/signboard on east facade small; breezeway and south patio piers weakly readable.
footprintProblem: none
Fix instructions: Enlarge projecting box bay with hipped cap and signboard (lettering optional), clarify breezeway, annex and 24 ft patio on two brick piers; orange tap brick/khaki trim correct.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 180 -> stage2 636 -> stage3 760 (monotonic detail add, no stage-4 geometry change by judge). Bbox [22.2, 6.5, 20.2] m (x/y/z), ymax 6.5 m. Palette wall/roof/trim/accent = [[0.72, 0.45, 0.3], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.
