---
nrhp_ref: '71000222'
name: Parson Thorne Mansion
state: delaware
county: kent
city: Milford
address: 501 N.W. Front St.
gers_id: 4a5401c9-fe76-4f4c-9734-22b9b105b85d
overture_version: 4
status: finished
lon: -75.43492383
lat: 38.913768340000004
eave_height_m: 6.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000222
anchor:
  lon: -75.43492383
  lat: 38.913768340000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000918ce612d8db52c071b26895f4744340c7b94db8d7db52c0f568aa27f3744340b2440ce0d2db52c07cb60e0ef6744340f38fbe49d3db52c069a109b9f77443405eb3a6c3d4db52c0055262d7f6744340a5315a47d5db52c0c847e6ecf874434009810129d6db52c02ecbd765f8744340c8354fbfd5db52c040e0dcbaf6744340924a6716d7db52c0d08657edf57443404b3fe1ecd6db52c088da9145f5744340918ce612d8db52c071b26895f4744340
  bbox:
  - -75.4350631
  - 38.9136705
  - -75.4347458
  - 38.9138466
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d7afbbfd-a711-4b89-8432-617b90599456
  judge_agent: 37271ca0-058a-44fd-9c37-490fed14bead
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000222 — Parson Thorne Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Georgian five-bay two-story-and-attic brick main block, central hall; lower one-story-and-attic wing each side joined by covered way; wood lintels simulating marble; two-story frame rear wing is oldest section; 1829 remodel raised roofs to present sharp pitch and added three gables across front (Text Sec.7). Photo p.3 south front: steep main roof, 3 front gables, arched covered ways, wing end chimneys, center door portico.

## Match decision

Top candidate chosen: score 39.1, dist 0.9m, 208.9m2; stepped outline reads exactly main-center + side wings south + rear wing north-east. Overture height 1.67m bogus, not used.
Chosen GERS 4a5401c9-fe76-4f4c-9734-22b9b105b85d v4, score 39.1, dist 0.9 m,
area 208.9 m2, Overture height 1.6650410890579224, name None,
evidence ['dist 0.9m']. NRHP point [-75.43493964999993, 38.91379371700003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.43492383, 38.913768340000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: bays/doors/windows per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, cornices,
   chimneys/dormers/portico as documented.

Heights: eave 6.6 m, total 11.4 m. Main eave 6.6/ridge 10.6m steep 1829 pitch, wings eave 3.6/ridge 6.2, rear wing eave 5.6/ridge 8.2, chimneys 11.4.
Uncertainties: unseen elevations follow documented bay rhythm; inferred
splits and any footprint problems are stated in the match decision and
sculpt.py docstring. Status held pending independent judge.

## Judge reviews

# Judge KJ5 — 71000222 Parson Thorne Mansion
Final scores: 4.5/3.5/3.5/3.5/4.5 = 3.9
Verdict: PASS
Largest discrepancy: Three 1829 front gables are small offset dormers rather than eave-breaking wall gables, and wing front gables/arcaded covered ways are under-modelled.
footprintProblem: none
Justification: Massing/roof 4.5 — five-bay 2.5-storey main block, lower side wings, rear frame wing and steep 1829 pitches match Sec.7/photos. Openings/bays 3.5 — regular five-bay front and centre door correct; shutters, marble-simulating lintels and fuller wing bays missing. Features 3.5 — chimneys, covered ways and door steps present, but portico is not evident in photos and main chimneys sit inset from gable ends. Materials/color 3.5 — brick main/wings plausible; rear frame wing is pale trim where photo shows dark siding. Footprint fit 4.5 — stepped outline reads main block + side wings + rear wing. Regularity/silhouette check: bay rhythm regular, no regression-like irregular openings; gable/dormer silhouette is the main simplification.
Identity: Confident — 0.9 m match, stepped footprint and documented five-bay-plus-wings form converge; no wrong-building concern.
