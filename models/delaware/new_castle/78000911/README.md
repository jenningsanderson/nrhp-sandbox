---
nrhp_ref: '78000911'
name: Pyle, Howard, Studios
state: delaware
county: new_castle
city: Wilmington
address: 1305 and 1307 N. Franklin St.
gers_id: 700af75f-7442-4cb4-a9af-768693908a8c
overture_version: 2
status: finished
lon: -75.55773265333333
lat: 39.75475492333333
eave_height_m: 3.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000911
anchor:
  lon: -75.55773265333333
  lat: 39.75475492333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000af93fab2b4e352c0159568249de04340de567a6db6e352c0ab741ce49ae04340b0f2ba34b4e352c06578a2da96e04340d46f157ab3e352c0007fe7cd97e04340219793abb3e352c0ca51802898e04340fea9a745b3e352c0a68f0aad98e04340e01dcf1db3e352c011740f6498e04340c21ec99bb2e352c0eddfab0c99e043405dcc8580b2e352c0a0b82ddb98e04340877ce1dfb1e352c064100eac99e04340e0c4460fb2e352c0b1659e019ae0434076e3dd91b1e352c0105432a59ae043404015376eb1e352c04cb49a649ae04340281b20e2b0e352c0e059cc199be04340d578e926b1e352c0169ba0979be043402e3718eab0e352c0bcf37ae69be0434029ed0dbeb0e352c0ec1bf3959be04340b2d3b430b0e352c03f00a94d9ce043407c1c171fb0e352c02790c82d9ce043400b1fb699afe352c080796ddb9ce04340708802c7afe352c07ad0a22d9de0434095336f30afe352c086eeedf19de0434023a93b05afe352c0df9513a39de043407d0b4680aee352c0a3bfe14f9ee04340f9235690b0e352c0bfe0890fa2e0434087d80528b2e352c0ba298afc9fe043408706184cb2e352c01389f83da0e043406fd8b628b3e352c0a9d83d1e9fe04340390a1005b3e352c079f87cde9ee0434086e63a8db4e352c068379fdf9ce04340af93fab2b4e352c0159568249de04340
  bbox:
  - -75.5580095
  - 39.7546037
  - -75.5575257
  - 39.7549457
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000911 — Pyle, Howard, Studios

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Nomination Sec.7: 'The Howard Pyle Studios consist of two buildings... in 1883, he built his studio in the tudor cottage style... mainly of brick and was set back eighty feet from the street. The roof of the building is steeply pitched extending to the first floor level. One of the gable ends forms the main facade... Heavy brackets support the half-timbered gable... Beneath it is a large triple casement window and an entry porch. An engaged chimney stack protrudes from the roofline... slate with skylights... A second rectangular brick studio-school building built in 1900 along the south side of the property and fronting on the street... gable end facade quite similar... Large windows and skylights on the north side.' Photos 4-7 viewed: 1305 school left/SW, 1307 studio right/NE, half-timbered gables, tall chimneys.

## Match decision

REASSIGNED from top candidate: NRHP locator point is ~150 m NE of the studios (top ML candidates ba2e5514/0882f8d2 are unrelated buildings there). Chosen candidate 700af75f is Overture-named 'Howard Pyle Studios', score 18.4 (name-sim 0.74, dist 118.9 m from the erroneous point), area 663.0 m2, at the 1305/1307 Franklin St location; duplicate named candidate d94a8f46 immediately SW is the adjacent row/duplicate name and is not modelled. Footprint merges both studios (and possibly party-wall neighbours); split inferred: school SW fronting street, studio NE set back.
Chosen GERS 700af75f-7442-4cb4-a9af-768693908a8c v2, score 18.4, dist 118.9 m,
area 663.0 m2, Overture height 8.271551132202148, name 'Howard Pyle Studios',
evidence ["name-sim 0.74 'Howard Pyle Studios'"]. NRHP point [-75.55622286799996, 39.75516958800006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55773265333333, 39.75475492333333), unverified.
No Mapillary used (no panoramas returned near Garrett/Pyle; NPS photos
sufficient for form).

## Model / stages / heights

Form modelled: Two brick Tudor-cottage studio buildings in one merged footprint: SW 1900 studio-school fronting Franklin St (SE) and NE 1883 studio set back NW, both steep slate gables to first-floor eaves, half-timbered projecting gable facades with brackets, triple casements, entry porch, engaged tall chimneys, north skylights.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 3.4 m, total 9.8 m. Steep Tudor-cottage roofs: eave 3.4 m at first-floor level, ridge 9.8 m (text + Photos 4-7; Overture height 8.3 m).

## Uncertainties

Split between the two studios inside merged footprint inferred from Photo 5 (1305 left, 1307 right) and text setbacks; footprint may include neighbouring row fabric at the ends; skylights modelled as raised roof boxes.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Note: rounds/stage-3.gltf re-saved as an exact copy of candidate.gltf (same geometry; slug bytes) after render check.

Stage 5 fix (judge NJ15 largest discrepancy): both volumes narrowed from
15-17 m blank gable triangles to 9 m gable facades (school u -16..-7 fronting
street, studio u 4..13 set back 4.5 m; merged-footprint neighbour fabric
between/around them no longer modelled as part of the studios). Each facade
now has a projecting (jettied) half-timbered gable left of centre -- light
panel, dark timber studs/rails/king stud, own roof slopes, four heavy
brackets -- with the triple casement directly beneath it, entry door and
porch to the right clear of the casement, and a gable casement on the
projection. Skylights are now flush quads lying in the roof slopes instead
of floating boxes. Render-checked from the street (SE) side: narrow steep
gables, half-timbering, triple casements and setback difference all read.
candidate.gltf == rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge NJ15 (separate critical judge, did not sculpt) — 78000911 Pyle, Howard, Studios
Final scores: 3.0/2.5/2.5/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Both gable facades are 15-17 m wide blank triangles — the projecting half-timbered gable, its brackets and the triple casement beneath it (Photos 4-6) are essentially absent.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Two steep-roofed brick Tudor-cottage volumes side by side, eaves at first-floor level, tall engaged chimneys, entry porches and skylight boxes gesture at the pair, and brick/slate palette (WALL 0.50/0.30/0.24, roof 0.30/0.32/0.36; renderer beige not penalised) is right. But the modelled gable ends are far wider than the narrow facades in Photos 5-6, the half-timbering is reduced to a thin trim band and tiny brackets at eave level, triple casements sit low and partly behind the porch roofs, doors are offset without the documented porch arrangement, and skylights are horizontal boxes floating on the slopes rather than flush north lights. The setback difference between the 1883 studio and 1900 school is only weakly expressed.
Identity: Plausible but unverified in detail — reassigned to the Overture-named 'Howard Pyle Studios' footprint at 1305/1307 N. Franklin St. (NRHP point is ~150 m off); the footprint merges both studios and possibly party-wall neighbours, and the split/scale inside it is inferred, which the oversized facades expose.

# Re-judge NR15 (separate judge, did not sculpt/fix) — 78000911 Pyle, Howard, Studios, stage-5
Re-judge scores: 3.5/3.5/4.0/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Neighbour fabric inside the merged footprint is left unmodelled between/around the two narrowed studios, so the pair floats in a gap.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 fixes the NJ15 defect — 9 m gable facades replacing 15-17 m blank triangles, projecting half-timbered gables with dark studs/rails/king stud and four brackets, triple casements beneath, entry door/porch clear to the right, flush skylights in the slopes; render reads as the narrow steep Tudor-cottage pair of Photos 4-7 with tall engaged chimneys and the school/studio setback difference, no regularity regression. Materials from palette/baseColor (brick WALL 0.50/0.30/0.24, slate roof 0.30/0.32/0.36, light half-timber panels; renderer beige not penalised).
Identity: Plausible — reassigned to the Overture-named 'Howard Pyle Studios' footprint at 1305/1307 N. Franklin St. (NRHP point ~150 m off); footprint merges both studios and possibly party-wall neighbours, split inferred.
