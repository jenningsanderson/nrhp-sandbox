---
nrhp_ref: '83003505'
name: Cummins, Timothy, House
state: delaware
county: kent
city: Smyrna
address: E of Smyrna
gers_id: 5eb70364-a068-4823-a691-ecdc4c06a77b
overture_version: 1
status: finished
lon: -75.54018373
lat: 39.279141870000004
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003505
anchor:
  lon: -75.54018373
  lat: 39.279141870000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c02b387293e252c05d14e236bfa343400260e1c993e252c08f96b9afb9a343401a18795993e252c08f96b9afb9a343401a18795993e252c036ad1402b9a34340a4bca0cf91e252c0f58f74bcb8a34340a4bca0cf91e252c078cab447b9a34340c850042791e252c042131736b9a34340bc010b0591e252c0ed22f197bba34340f1fa271392e252c0f988f3cbbba3434056f146e691e252c069f0adfebea34340c02b387293e252c05d14e236bfa34340
  bbox:
  - -75.5402703
  - 39.2790752
  - -75.5401013
  - 39.2792729
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003505 — Cummins, Timothy, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Timothy Cummins House (Route 6/Smyrna-Leipsic Rd, E of Smyrna), c.1780. Evidence: NPS Text Sec.7+continuation + Photos 1,3 viewed. 2-story brick Georgian, 5-bay center-hall, faces south, Flemish-bond facade with wide belt course, Liverpool bond elsewhere, Greek Revival porch (concrete/cinder-block base), plain square transom, gable roof, two interior end-wall chimney stacks, box cornice, tall narrow 9/9 first-floor and 6/9 second-floor sash, four small 4-light attic openings, low shed dormer on rear slope; rear wing in two sections: 1.5-story brick kitchen (shed dormers, 4/4 sash, walk-in hearth chimney) + 1-story cinder-block garage replacing older section. MATCH: top candidate chosen, exact Overture name 'Timothy Cummins House', score 46.3, dist 9.2 m, area 218.3 m2; footprint = main block south + offset rear wing north-west, matching Photos 1,3. Modern farm buildings north excluded. Anchor unverified.
Frame u at -6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — chosen GERS 5eb70364-a068-4823-a691-ecdc4c06a77b v1,
score 46.3, dist 9.2 m, area 218.3 m2,
Overture height None, name 'Timothy Cummins House',
evidence ['dist 9.2m', "name-sim 0.62 'Timothy Cummins House'"]. NRHP point [-75.54003243299996, 39.27903222900005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54018373, 39.279141870000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.8 m. Main eave 6.2/ridge 9.2 m, chimneys 9.8 m from Photos 1,3 proportions (2-story Georgian, tall 9/9 sash); kitchen wing eave 3.4/ridge 5.8, garage 2.8/4.2. No Overture height.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched openings.

## Uncertainties

Porch depth inset within footprint south edge; wing section split (kitchen/garage) inferred from footprint jog + Photo 3; unseen north/east openings follow documented rhythm; whitewash on rear/kitchen walls in photos not separated from brick palette.

## Judge reviews

# Judge — 83003505 Cummins, Timothy, House (KJ16, separate critical judge, did not sculpt)

Final scores: 4/4/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Porch/base protrude south beyond the footprint outline and the rear/kitchen whitewash in Photos 1,3 is not separated from the brick palette.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: 2-story 5-bay center-hall Georgian main block with gable roof, regular tall 9/9-over-6/9 facade rhythm, gable-end sash with small attic pairs, belt course, box cornice, two interior end chimneys, center Greek Revival porch on columns, and the offset two-section rear wing (1.5-story kitchen with dormer/hearth chimney + 1-story garage) all match Section 7 and Photos 1,3. Brick texture/red-brown wall and grey roof are right (isometric renderer ignores texture); porch hip is more pitched than the photo and the shed dormers are gable approximations, holding features/materials at 3.5. No regularity/regression defects: bays and sash are evenly spaced and uniform.
Identity: confident — exact Overture name 'Timothy Cummins House', score 46.3, dist 9.2 m, footprint decomposes as main block + offset rear wing as photographed; modern farm buildings excluded. Anchor unverified but sculpt origin is the footprint vertex-mean.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
