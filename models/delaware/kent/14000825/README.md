---
nrhp_ref: '14000825'
name: St. Stephen's P.E. Church
state: delaware
county: kent
city: Harrington
address: 110 Fleming St.
gers_id: 3d9b86b6-d49d-4b8a-a161-254ea6c8f550
overture_version: 4
status: finished
lon: -75.57830662857143
lat: 38.92519148571428
eave_height_m: 3.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000825.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000825.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000825
anchor:
  lon: -75.57830662857143
  lat: 38.92519148571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e139a5cd02e552c0e674594c6c7643408d3b4aca02e552c058a604696b764340582b24aa01e552c0bde13e726b764340e7e50bb501e552c00fd4298f6e7643402d5beb8b04e552c0c7dfac776e764340273ff38304e552c004bc163e6c764340e139a5cd02e552c0e674594c6c764340
  bbox:
  - -75.5784025
  - 38.9251529
  - -75.5782266
  - 38.925249
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 2e1bea4b-3f0f-43ef-8757-472be3629216
  judge_agent: 90ed14ce-d5d2-47a7-b9ee-fb05cd128dd4
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000825 — St. Stephen's P.E. Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

St. Stephen's P.E. Church (110 Fleming St., Harrington), 1876 Carpenter Gothic. Evidence: NPS Text Sec.7 + embedded Photos 1-16 viewed (exterior 1-9). Small wood-frame church, red board-and-batten, steep A-frame composite-shingle roof, three bays wide x four long, circular stained-glass window at west gable apex with louver above, projected baptistery replacing west entrance, SW bell tower with X-shaped cross bracing, open belfry and steep saddle cap, SW side double-door entrance, modern SE lean-to office/vestry, east three-part arched window. MATCH: top candidate point-in-footprint score 90, area 130.5 m2; footprint = nave + SE lean-to; bell tower projects just south of the footprint south edge (ML omission) and is modelled from photos, flagged. Detached gambrel storage unit (candidate 95a22674, north) noncontributing, excluded. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — point-in-footprint; nave + SE lean-to plan matches site plan/photos. Chosen GERS 3d9b86b6-d49d-4b8a-a161-254ea6c8f550 v4,
score 90.0, dist 0.0 m, area 130.5 m2,
Overture height 3.6763980388641357, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.57829162099995, 38.92520830500007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.57830662857143, 38.92519148571428), unverified.
No Mapillary used.

## Model / stages / heights

Red board-and-batten Carpenter Gothic church: steep A-frame roof, circular west stained-glass window, baptistery projection, X-braced open belfry with saddle cap at SW, SE lean-to, east three-part arched window.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard (red board-and-batten)), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 3.0 m, total 8.6 m (see sculpt.py height note).
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Bell tower projects ~1.6 m south of the footprint's south edge (ML omission) — modelled from photos/site plan, flagged; north/south window counts from text bay counts; detached gambrel storage unit excluded as noncontributing.

## Judge reviews

# Judge review — 14000825 St. Stephen's P.E. Church (independent judge, did not sculpt)
Final scores: 4.0/3.5/4.0/4.0/3.5 = 3.8
Verdict: PASS
Largest discrepancy: East three-part arched window sits low/partly behind the SE lean-to roof in render and south nave windows are weakly legible, though coded.
footprintProblem: too-small
Justification: Massing/roof 4.0 — steep A-frame nave, projected west baptistery, SW bell tower and SE lean-to match embedded Text photos/site plan. Openings/bays 3.5 — circular stained-glass west window with louver above, tall narrow west windows, north/south Gothic nave windows, SW double door; east window shards in render. Features 4.0 — X-braced belfry stage, open posts, bell and steep saddle cap are the correct silhouette (not a spire/finial). Materials/color 4.0 — red board-and-batten (clapboard texture), gray composite shingles, white trim. Footprint fit 3.5 — nave + lean-to fill footprint; bell tower (and baptistery projection) extend beyond ML outline, flagged.
Identity: Confident — point-in-footprint score 90, nave + SE lean-to plan matches site plan/photos; detached gambrel storage unit correctly excluded.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
