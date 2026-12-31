---
nrhp_ref: '86003066'
name: Clayton Railroad Station
state: delaware
county: kent
city: Clayton
address: Bassett St.
gers_id: 609a278a-7d4c-47d3-bb36-d422eb9abe54
overture_version: 2
status: finished
lon: -75.6329478
lat: 39.2912065
eave_height_m: 3.9
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003066
anchor:
  lon: -75.6329478
  lat: 39.2912065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017c6ccf481e852c0c2b755b549a54340e6c52ef683e852c0ed985f7248a5434088c32d7a82e852c0312a04cd42a54340b8c3cb7880e852c00749fa0f44a5434017c6ccf481e852c0c2b755b549a54340
  bbox:
  - -75.6330543
  - 39.2911011
  - -75.6328413
  - 39.2913119
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003066 — Clayton Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Clayton Railroad Station (Bassett St., Clayton), c.1855. Evidence: NPS Text Sec.7 + Photos 1,3,5 viewed (1885 bird's-eye; track facade Photo 3; street facade Photo 5). Five-bay 1-story brick Italianate depot, low hip roof extending about three feet forming overhang, three metal roof vents, pressed brick stretcher bond, all windows/doors arched with hood moulds and fanlights, originally double doors (now single), 6/6 sash, two original ridge chimneys with decorative tops, shallow eave brackets removed, south passenger shed removed, brick sidewalk. MATCH: top candidate chosen, exact Overture name, score 88.9, dist 1.1 m, area 235.3 m2, clean 20.6x11.2 m rectangle = depot with overhang. Larger candidates east/north are neighbouring buildings, rejected. Anchor unverified. Station signage not modelled (lettering).
Frame u at -68.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — chosen GERS 609a278a-7d4c-47d3-bb36-d422eb9abe54 v2,
score 88.9, dist 1.1 m, area 235.3 m2,
Overture height 3.8306117057800293, name 'Clayton Railroad Station',
evidence ['dist 1.1m', "name-sim 1.00 'Clayton Railroad Station'", 'road-name in building name']. NRHP point [-75.63289556499996, 39.29126927300007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6329478, 39.2912065), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 3.9 m, total 5.9 m. Eave 3.9 m, low hip ridge 5.7 m, vents/chimneys 5.9 m from Photos 3,5 (1-story, ~3 ft roof overhang). Overture height 3.83 m matches eave.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched openings.

## Uncertainties

Footprint includes roof overhang, walls inset accordingly; end-elevation opening counts from Photos 3,5 (door + arched window); brackets/shed absent per text (removed), not modelled.

## Judge reviews

# Judge — 86003066 Clayton Railroad Station (independent, KJ15)

Final scores: 3.5/3.0/3.0/4.0/4.5 = 3.6
Verdict: PASS
Largest discrepancy: Roof/chimney silhouette — hip roof and deep fascia read heavier and more pyramidal than the low photo roof, ridge chimneys/vents barely clear the ridge, and eave brackets are modelled although the nomination says they were removed.
footprintProblem: none

Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident — exact Overture name 'Clayton Railroad Station', score 88.9, 1.1 m, clean 20.6x11.2 m rectangle.
Justification: One-story five-bay brick Italianate depot with low hip roof, ~3 ft overhang, walls inset inside the footprint/plinth, and arched win-door-win-door-win track facade match Photos 3 and 5 in essentials. Deductions: both long facades are made symmetric whereas the street facade is asymmetric in Photo 5; both ends get door+window whereas photos show essentially a single arched end door; hood moulds/fanlights and 6/6 sash are only implied by arched openings (which shard in the isometric renderer); signage is absent; brackets contradict the text. Brick/dark-roof palette is correct. Footprint fit is the strongest of this batch. Passes narrowly on identity, footprint and primary-facade rhythm; bracket removal and end/street opening corrections are the first fix round if iterated.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
