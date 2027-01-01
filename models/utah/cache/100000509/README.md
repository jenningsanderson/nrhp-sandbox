---
nrhp_ref: 100000509
name: Smithfield Tabernacle--Youth Center
state: utah
county: cache
city: Smithfield
address: 25 N. Main St.
gers_id: b4e56932-4111-49e1-b9ba-6206604c1241
overture_version: 3
status: finished
held_reason: null
lon: -111.8342124375
lat: 41.8373718125
eave_height_m: 9.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000509
anchor:
  lon: -111.8342124375
  lat: 41.8373718125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003afd45755ff55bc04e31bdb32ceb44403ae63c635ff55bc04690eff730eb44402005f46764f55bc0d578e92631eb44403ea8d5a164f55bc028d3687231eb444043d59e4866f55bc05e8a068431eb4440c069b05f66f55bc025b20fb22ceb44405b34aec964f55bc084ba48a12ceb444008f1379064f55bc0dd19b7e22ceb44403afd45755ff55bc04e31bdb32ceb4440
  bbox:
  - -111.8343734
  - 41.8372995
  - -111.833947
  - 41.8374486
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000509 — Smithfield Tabernacle--Youth Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

1883-1902 Victorian Gothic buff-brick tabernacle rubble stone foundation, east primary facade large square central tower 3.5 stories flat roof (original steeple removed 1955) angled stepped buttresses, rosette window stone arch Ionic columns, carved banner, flanking bays Gothic-arched doorways + windows bricked with stone arches remaining, small square corner towers finials removed, stepped buttresses all elevations pitched stone infill, dentil cornice, steep gable roof, 1.5-story rear addition west gabled. Photos PDF undigitized; text only.

## Match decision

Score 36.2, dist 3.8 m, margin 21.4; accepted.
Anchor = footprint ring vertex-mean (-111.8342124375, 41.8373718125),
never the NRHP point [-111.83405303999996, 41.83726882900004]. Footprint 520.0 m2,
dist 3.8 m, score 36.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.0 m, total 15.5 m. Tower 3.5 stories flat top 15.5, eave 9.0/ridge 13.0 inferred; Overture h 6.14 ML low. Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Judge reviews

# JUDGE — 100000509 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; Section 7 elevation description detailed, form text-verifiable. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Rosette/banner and bricked Gothic openings on east tower facade small; stepped buttresses with pitched stone infill simplified.
footprintProblem: none
Fix instructions: Enlarge rosette with stone arch/Ionic columns, carved banner, bricked-in arched door/window bays, dentil cornice; keep flat-topped 3.5-story tower (steeple removed 1955 — do not restore).
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 1104 -> stage2 1450 -> stage3 1686 (monotonic detail add, no stage-4 geometry change by judge). Bbox [34.9, 16.0, 16.0] m (x/y/z), ymax 16.0 m. Palette wall/roof/trim/accent = [[0.78, 0.68, 0.5], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.
