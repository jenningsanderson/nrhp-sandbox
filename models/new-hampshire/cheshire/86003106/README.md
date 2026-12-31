---
nrhp_ref: 86003106
name: Eaton, Moses, Jr., House
state: new-hampshire
county: cheshire
city: Harrisville
address: NH 137
gers_id: 9f6136fd-4bde-4034-8ea6-46d88c920094
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-10): Chosen GERS `9f6136fd-4bde-4034-8ea6-46d88c920094`
  v4, score 18.9, dist 21.1 m, area 139.0 m², sources Microsoft ML Buildings. Assumptive,
  identity_held flagged. Anchor = footprint ring vertex-mean (-72.01945163333333,
  42.93513106666666), never the NRHP point... footprint fit 3 (JUDGE, mean 3.2 HELD)'
lon: -72.01945163333333
lat: 42.93513106666666
eave_height_m: 2.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003106
sculpt: sculpt.py
anchor:
  lon: -72.01945163333333
  lat: 42.93513106666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000aa359d93e0152c02d59ba27b477454021f994ad3f0152c0747b4963b4774540b559ab2c400152c0f31e679ab0774540b1bc50653d0152c09402c1d2af7745402ec72b103d0152c0bdbdb55db27745401b0e4b033f0152c0d4b7cce9b27745400aa359d93e0152c02d59ba27b4774540
  bbox:
  - -72.0195419
  - 42.9350532
  - -72.019352
  - 42.9351925
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-10): Chosen GERS `9f6136fd-4bde-4034-8ea6-46d88c920094`
    v4, score 18.9, dist 21.1 m, area 139.0 m², sources Microsoft ML Buildings. Assumptive,
    identity_held flagged. Anchor = footprint ring vertex-mean (-72.01945163333333,
    42.93513106666666), never the NRHP point... footprint fit 3 (JUDGE, mean 3.2 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003106 — Eaton, Moses, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 / survey text read; Photos PDF p.1 viewed)

Evidence read/seen: NPS Text (Harrisville survey IP-3) + Photos p.1 viewed. c.1790 1.5-story five-bay white clapboard plank cape, pair of narrow windows either side of sidelighted center entry (four-pane sidelights, dark green trim, red door), large center chimney, two dormers added 1916, granite foundation, faces south on Rt137 NE corner Harrisville/Sargent Camp Rds; small one-story shed connects rear to large vertical-board barn to north (barn c.1840, moved c.1916). Photo: steep roof, two wide shed dormers, gable-end windows.
MATCH assumptive identity_held: nearest candidate 9f6136fd dist21.1m score18.9, no name; L footprint 139m2 = southern house block 14.1x8.7m + north-west barn wing 4.2m wide, converging with documented house+shed+barn-to-north complex and corner location. Next candidate 35.9m smaller. Anchor=footprint ring vertex-mean.

## Match decision

Chosen GERS `9f6136fd-4bde-4034-8ea6-46d88c920094` v4, score 18.9, dist 21.1 m,
area 139.0 m², sources Microsoft ML Buildings.
Assumptive, identity_held flagged.
Anchor = footprint ring vertex-mean (-72.01945163333333, 42.93513106666666), never the NRHP point
(-72.01972456899995, 42.93494059200003). Mapillary not used — NPS text/photos sufficient.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -10.8°), roof form per nomination/photo.
2. Openings/features: doors, windows, dormers per text/photo.
3. Refinement: bands/cornerboards, chimneys, steps/porch trim as documented; lettering not modelled.
5. Fix round (stage-5): narrow gabled dormers replaced with two wide shed dormers with paired regular windows, front windows re-paired narrowly either side of sidelighted entry (sidelights added), chimney brick-red (accent recoloured, red door retained) and granite base band (was green). Judge 3/3/3/3/3=3.0 HELD, footprintProblem unsure-match — match unchanged.

Heights eave 2.7 m / total 6.3 m. Eave 2.7m/total 6.3m from 1.5-story cape form and photo proportion (steep roof, low eave).
Wall [0.93, 0.92, 0.88, 1], roof [0.28, 0.27, 0.26, 1], accent [0.12, 0.25, 0.18, 1], clapboard texture.

## Judge reviews

# Judge review — 86003106 Eaton, Moses, Jr., House
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Replace small gabled dormers with wide shed dormers, pair front windows narrowly either side of entry, and make chimney brick not green.
footprintProblem: unsure-match
White 1.5-story cape, center entry, center chimney and rear barn wing broadly match the c.1790 house+shed+barn complex.
Photo shows two wide shed dormers; model dormers are narrow gabled projections, altering roof silhouette.
Front windows are evenly spaced rather than narrow pairs flanking sidelighted entry; red door/green trim only partly conveyed.
Green accent wrongly colors chimney and base band. Assumptive L footprint converges with complex but remains unverified.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Restore documented dark-green trim as a separate material from the brick chimney/red door, and soften the shed dormers to the low profile in the photo.
footprintProblem: unsure-match
Wide shed dormers, narrowly paired front windows with sidelights, brick chimney and granite base are real improvements over stage 3, with regular fenestration and no silhouette regression.
Partial materials regression: recolouring the accent brick-red also turned trim/window framing red and lost the green trim, so improvement is only 3.0 to 3.2 and below the pass bar; assumptive L match unchanged.
