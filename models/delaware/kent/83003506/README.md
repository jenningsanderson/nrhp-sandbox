---
nrhp_ref: '83003506'
name: Short's Landing Hotel Complex
state: delaware
county: kent
city: Smyrna
address: NE of Smyrna
gers_id: f3cd1158-f3de-4dcb-a505-352fa0fd9a49
overture_version: 2
status: finished
lon: -75.53663586
lat: 39.34696745
eave_height_m: 6.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003506
anchor:
  lon: -75.53663586
  lat: 39.34696745
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d8d64fff59e252c09a6db8d969ac4340317e75b059e252c0fbf1f2cf67ac434008d451c458e252c0d1a057f267ac43406dca709758e252c001e374ed66ac43405d7f5c2c56e252c0fbf1f2cf67ac4340e08b8a9356e252c0947c36bc6aac43402d825a6757e252c0525f96766aac43405c34098357e252c0b7dc4f7c6bac4340a3dd32f158e252c040daff006bac434008d451c458e252c0b239bd416aac4340d8d64fff59e252c09a6db8d969ac4340
  bbox:
  - -75.536743
  - 39.3468911
  - -75.5365096
  - 39.3470302
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003506 — Short's Landing Hotel Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Short's Landing Hotel Complex (NE of Smyrna, Duck Creek), c.1780 brick hotel modelled; complex also has c.1800 frame mansion house, factory and outbuildings, NOT modelled. Evidence: NPS Text Sec.7+continuation + Photos 1,3,5,7,9 viewed (hotel Photo 1; mansion Photos 7,9; well house Photo 5). Hotel: 5-bay 2-story center-hall single-pile brick, Flemish-bond facade with wide belt course, 5-course common bond elsewhere, narrow 2/2 replacement sash retaining original width, modern replacement porches wrapping front and gable end (Photo 1), short 2-story rear kitchen wing added later, interior end chimneys. MATCH: top candidate chosen, exact Overture name 'Short\'s Landing Hotel', score 51.0, dist 146.0 m to tract point, polygon-overlap 1.00, area 199.2 m2. Unnamed 231.4 m2 candidate is the frame mansion house and 159.3 m2 an outbuilding, rejected by name/form. Anchor unverified.
Frame u at 13.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — chosen GERS f3cd1158-f3de-4dcb-a505-352fa0fd9a49 v2,
score 51.0, dist 146.0 m, area 199.2 m2,
Overture height 4.3338775634765625, name "Short's Landing Hotel",
evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.84 'Short's Landing Hotel'"]. NRHP point [-75.53842703383528, 39.346927558455235] (never the anchor).
Anchor = footprint ring vertex-mean (-75.53663586, 39.34696745), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.7 m. Hotel eave 6.0/ridge 9.1 m, chimneys 9.7 m from Photo 1 proportions (5-bay 2-story); rear kitchen wing eave 4.8/ridge 7.0. Overture height 4.33 m is below eave, not used.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched openings.

## Uncertainties

Footprint south-east strip read as rear kitchen wing + porch; wing/porch split inferred (Photo 1 shows wrap porch, wing not clearly visible); unseen rear openings follow 5-bay rhythm; mansion/factory/outbuildings excluded as separate buildings in complex.

## Stage 5 fix (HELD judge KJ16, largest discrepancy)
Re-derived the footprint decomposition: main block is now the central single-pile band (13.5×6.0 m, 5-bay south facade) instead of a 9.4 m-deep block; the short 2-story rear kitchen wing sits behind the facade on the north strip; the south/east strips are the 1-story wrap porch (front + east gable end, columns/rail/steps, Photo 1) with only a thin slab on the residual outline, so no wing protrudes in front of the facade. Gable-end attic pairs, belt course, interior end chimneys and regular narrow-sash rhythm retained. Render-checked vs Photo 1; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge — 83003506 Short's Landing Hotel Complex (KJ16, separate critical judge, did not sculpt)

Final scores: 3/3.5/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: The short 2-story rear kitchen wing is modelled protruding in front of the south-east facade, obscuring the wrap porch, whereas Section 7 and Photo 1 put the wing at the rear and the porch wrapping the front and gable end.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: The 5-bay 2-story center-hall brick hotel itself is sound — regular narrow sash rhythm, attic pair on the gable end, wide belt course, interior end chimneys, wrap porch with columns/rail/steps, brick texture and dark roof (renderer ignores texture). But the footprint decomposition/orientation is misread: the SE strip becomes a full 2-story front wing instead of rear wing plus porch, and the 9.4 m-deep main block is deep for a single-pile plan. That silhouette error, not bay regularity (which is clean), holds massing at 3 and the mean below the 3.5 bar. Fix round should re-derive facade orientation from the outline so the wing sits behind the facade.
Identity: confident as the hotel building — exact Overture name "Short's Landing Hotel", polygon-overlap 1.00, mansion house/outbuilding candidates correctly rejected; only the modelled hotel (not mansion/factory/outbuildings) is in scope. Footprint itself is the right outline, hence footprintProblem none despite the decomposition error.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Residual light outline slab extends beyond the wrap-porch deck as a terrace, and the belt course is largely hidden behind the porch roof; wing/porch split remains inferred.
footprintProblem: none
Justification: Candidate verified identical to rounds/stage-5.gltf (sha256 match) and rendered against cache-K10 nomination Photo 1/text. Stage-5 fix addressed the prior largest discrepancy: main block re-derived as the central single-pile band with regular 5-bay south facade, short 2-story rear kitchen wing now behind the facade on the north strip, and south/east strips are the 1-story wrap porch (front + east gable end, columns/rail/steps) with no wing protruding in front. Massing/roof 3.5: single-pile brick hotel, gable roof, rear wing and wrap porch match Photo 1 silhouette. Openings/bays 3.5: narrow-sash 5-bay rhythm regular, gable attic pairs and east door present, no regression. Features 3.5: interior end chimneys, belt/cornice bands and porch retained. Materials/color 3.5: brick texture in code (renderer ignores it), dark roof and pale trim correct; slab too light/prominent. Footprint fit 3.5: right named outline, decomposition now plausible though inferred. Identity confidence: high/confident — exact Overture name 'Short's Landing Hotel', mansion/outbuilding candidates rightly rejected; only the hotel modelled.
