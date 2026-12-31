---
nrhp_ref: '93000629'
name: Woman's Club of Newport
state: delaware
county: new_castle
city: Newport
address: 15 N. Augustine St., Christiana Hundred
gers_id: b9dcde62-5c5e-46e7-93ac-bfccaa58e71b
overture_version: 2
status: finished
lon: -75.60606290999999
lat: 39.71486149
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000629
anchor:
  lon: -75.60606290999999
  lat: 39.71486149
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000803859b4cae652c091813cbb7cdb4340fe486cd2c8e652c04917f60f7ddb43405275d9f9c8e652c006369d537fdb4340ab1cffaac8e652c0d7b1005c7fdb43402efb1aeec8e652c03ab3b85a82db4340ced83cb3c9e652c0824b112a82db43404b5645b8c9e652c040e6b97482db4340bc81b861cae652c0bd35b05582db434063676556cae652c04c94731882db43400345871bcbe652c0a669abed81db4340803859b4cae652c091813cbb7cdb4340
  bbox:
  - -75.6061467
  - 39.714744
  - -75.6059978
  - 39.7149187
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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

# 93000629 — Woman's Club of Newport

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1934 Tudor Revival clubhouse, now Newport Town Hall: 'one-story, T-plan', three-bay/two-bay gable-roofed front section facing north, broad south wing with slightly higher roof ending in clipped jerkinhead gable, brick vestibule/open porch with flared posts in east reentrant corner, rough polychrome brick, exterior chimney east gable end (stone base/brick stack), north central entrance under gabled half-timbered hood flanked by large windows, multi-pane metal casements throughout, wing east two large casements, west three, south central doorway flanked by large windows + attic window. Photo p.1 east/south-east viewed.

MATCH: Top candidate chosen: named 'Newport Town Hall', the nomination's other name ('now the Newport Town Hall'), point-in-footprint, T-plan footprint matches text.

Identity confidence: confident — exact other-name + point-in-footprint + T-plan. Chosen GERS b9dcde62-5c5e-46e7-93ac-bfccaa58e71b v2,
score 90.0, dist 0.0 m, area 197.6 m2,
Overture height 4.144228458404541, name 'Newport Town Hall', evidence ['point-in-footprint', 'dist 0.0m'].
NRHP point [-75.60606687399996, 39.71482359400005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60606290999999, 39.71486149), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 3.6 m, total 7.6 m. Front eave 3.4/ridge 6.4, wing eave 3.8/ridge 7.0 (slightly higher, text), chimney 7.6 m from photo; Overture height 4.14 m below ridge.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled above and in the sculpt.py docstring.

## Judge reviews

# Judge NJ35 — 93000629

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: South wing ends in a plain gable instead of the documented clipped jerkinhead, and the east vestibule/porch is a solid hip-roofed block.
footprintProblem: none

Massing/roof 3.5: one-story T-plan, north front section and slightly higher broad south wing correct; jerkinhead clip absent and vestibule projection over-solid. Openings/bays 4.0: north central entrance flanked by large windows plus small window, gable-end ground/attic windows, wing east two/west three casements and south door flanked by windows with attic window all match text counts. Features 3.5: half-timbered entrance hood, porch posts, exterior east chimney with stone-base box and foundation band present; posts not flared and half-timbering is a plain trim panel. Materials/color 3.5: WALL red-brown brick [0.55,0.34,0.27] brick texture approximates rough polychrome brick (single colour, no orange-to-black variation), grey ROOF plausible (palette scored, not render). Footprint fit 4.0: exact other-name 'Newport Town Hall', point-in-footprint, T-plan extents match. Identity confidence: confident.
Identity: confident
