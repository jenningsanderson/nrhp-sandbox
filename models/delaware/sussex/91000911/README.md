---
nrhp_ref: '91000911'
name: Teddy's Tavern
state: delaware
county: sussex
city: Ellendale
address: E side Du Pont Blvd., 0.6 mi. N of jct. with DE 16, Cedar Creek Hundred
gers_id: 076b5f70-f939-4458-94fb-0929ee728761
overture_version: 2
status: finished
lon: -75.43842892857143
lat: 38.814861771428575
eave_height_m: 3.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000911
anchor:
  lon: -75.43842892857143
  lat: 38.814861771428575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f37c618d0edc52c0f51494fd4e684340fd7acf9211dc52c0e9dca3ed4e684340983f958911dc52c0750069a44a6843402e5393e00ddc52c069f68ab84a684340d54f49e70ddc52c0de3422bd4d6843406ade718a0edc52c0f676f0b84d684340f37c618d0edc52c0f51494fd4e684340
  bbox:
  - -75.4385726
  - 38.8147779
  - -75.438347
  - 38.8149106
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2e1bea4b-3f0f-43ef-8757-472be3629216
  judge_agent: 90ed14ce-d5d2-47a7-b9ee-fb05cd128dd4
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000911 — Teddy's Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Teddy's Tavern (E side Du Pont Blvd., Ellendale), 1923 Blue Hen Garage. Evidence: NPS Text Sec.7 + Photos 1-15 viewed (1991 exterior Photos 4-6, historic ca.1925 Photos 1-3). One-story Mission-Spanish Colonial Revival, polychrome brick Flemish bond, low gable hidden by stepped west parapet, flat drive-in porch on four massive conical brick/concrete columns with exposed rafter ends, five symmetric west bays (centre glass block, flanking entrances, outer barred multi-pane), rear/SE addition and walk-in cooler, NW brick + SE white chimneys. MATCH: top candidate, exact Overture name, score 46.8, dist 18.2 m, area 265.2 m2; L footprint = porch west strip + main block + SE addition. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — exact Overture name 'Teddy's Tavern' despite 18.2 m point offset (NRHP point sits east of the porch, on the road side). Chosen GERS 076b5f70-f939-4458-94fb-0929ee728761 v2,
score 46.8, dist 18.2 m, area 265.2 m2,
Overture height 3.2667198181152344, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Teddy's Tavern",
evidence ['dist 18.2m', "name-sim 1.00 'Teddy's Tavern'"]. NRHP point [-75.43813802099999, 38.81483362700004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.43842892857143, 38.814861771428575), unverified.
No Mapillary used.

## Model / stages / heights

One-story Mission Revival tavern/former Blue Hen Garage: flat drive-in porch on four conical brick columns, stepped west parapet masking a low gable, five symmetric west bays, polychrome brick, SE rear addition/cooler, NW + SE chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.0 m (see sculpt.py height note).
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Porch depth/main-wall line inferred from footprint L-shape; south/east openings inferred from bay rhythm; signage not modelled.

## Judge reviews

# Judge review — 91000911 Teddy's Tavern (independent judge, did not sculpt)
Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Low gable roof plane dominates from rear/SE views and the stepped Mission parapet is only legible from the west, so the parapet-masked roof effect is weaker than in Photos 4-6.
footprintProblem: none
Justification: Massing/roof 4.0 — one-story main block, flat drive-in porch, SE rear addition/cooler, low gable behind stepped west parapet. Openings/bays 4.0 — five symmetric west bays (centre glass block, flanking entrances, outer multi-pane), regular side windows. Features 3.5 — four massive conical porch columns with capitals, exposed rafter ends, NW brick + SE white chimneys; signage omitted. Materials/color 3.5 — brick texture in a single polychrome-brown tone, Flemish-bond variation not expressed. Footprint fit 4.0 — L footprint = porch strip + main block + SE addition, 265.2 m2.
Identity: Confident — exact Overture name "Teddy's Tavern", score 46.8; 18.2 m point offset is road-side locator placement.
