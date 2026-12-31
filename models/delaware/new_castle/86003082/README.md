---
nrhp_ref: '86003082'
name: Walker, R., Barn
state: delaware
county: new_castle
city: Newark
address: Near corner of Skyline and Foxcroft Drs.
gers_id: 92beef45-b6c6-46e7-a377-28d4c5b0b2ef
overture_version: 2
status: held
lon: -75.69633321428572
lat: 39.737702399999996
eave_height_m: 8.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003082
anchor:
  lon: -75.69633321428572
  lat: 39.737702399999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000cf1c48cd8dec52c0071feffa71de43409dc8827893ec52c06e1ee27a6fde43408b46883c93ec52c0518138b46dde43402b69c53794ec52c0153b75406dde4340f65503de93ec52c0ff4696276bde434073918ce692ec52c04064366d6bde4340af67be3992ec52c0a7abe05c68de434087dadbd28fec52c08978904369de43402d33b62190ec52c0ff4696276bde4340e7b79ed78eec52c0a5fb94be6bde4340ec5dcd4b8fec52c09847a3a76dde43406a9956548eec52c0e5ca45216ede4340b7d7dd978eec52c0976f7d586fde4340583101648dec52c0d3b540cc6fde4340cf1c48cd8dec52c0071feffa71de4340
  bbox:
  - -75.6965465
  - 39.7375599
  - -75.6961298
  - 39.7378534
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003082 — Walker, R., Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photo 1 (from south) viewed. 'circa 1835 tri-level, or double decker, frame structure on a stuccoed stone foundation with original straw shed and bridge house... gable roof with late nineteenth century louvered cupola... sided with wood shingles over vertical board... stable side faces northeast... two level shed-roofed addition on southeast gable end, gable-roofed two level wing on northwest side of northeast elevation... three equal bays, center bay entrance, raised driveway through hay shed... curved fieldstone retaining walls contain entrance ramp to bridge house.' Photo 1: dark shingle siding/roof, pyramidal cupola, arched bridge opening, SE shed addition.

Match decision: Top candidate chosen: score 60.1, dist 1.1 m, area 613.9 m2, Overture name 'R. Walker Barn', class barn. Identity confident; footprint is large/merged with additions and straw shed.
Chosen GERS 92beef45-b6c6-46e7-a377-28d4c5b0b2ef v2, score 60.1, dist 1.1 m,
area 613.9 m2, Overture height 6.3768439292907715, name 'R. Walker Barn',
evidence ['dist 1.1m', "name-sim 0.85 'R. Walker Barn'"]. NRHP point [-75.69613440999996, 39.737834253000074] (never the anchor).
Anchor = footprint ring vertex-mean (-75.69633321428572, 39.737702399999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Tri-level shingle barn, gable roof + louvered pyramidal cupola, SE shed-roofed addition, NW gable wing, south straw-shed block, bridge arch + stone retaining/foundation.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands,
   porches/columns/chimneys/cupola as documented; lettering not modelled.

Heights: eave 8.0 m, total 16.5 m. Main eave 8.0/ridge 12.0 m, cupola to 16.5 m from Photo 1 proportions (tri-level); Overture height 6.38 m below ridge, not used.
Uncertainties: Exact split of merged footprint into main/straw shed/additions inferred from text+Photo 1; NE stable elevation unseen, openings inferred.

## Stage 5 fix (2026-12-31)
South straw shed shrunk from u −11.9–8.3 × v −13.2–0 to the footprint's stepped east part (u −1.0–8.3 × v −6.9–0) and lowered (walls 3.6 m, shed roof 3.0–4.8 m), revealing the bridge arch on the south main wall; retaining walls now flank (not cross) the arch and were lowered to 1.7 m, foundation inset so the arch stays proud. Tri-level unity: level bands at 2.65 m (clear of the arch) and 5.35 m, regular upper south windows, south wall built in bays; SE addition cut to footprint depth v 4.2–11.9. Render-checked: arch, shrunk shed, bands and regular windows read; main barn dominates again. candidate.gltf = rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge — 86003082 Walker, R., Barn (New Castle NJ28, separate critical judge, did not sculpt)

Final scores: 3/2.5/3.5/4/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Merged 614 m2 footprint is split into an oversize south straw-shed block that hides the bridge arch, leaving the tri-level main barn and its SE/NW additions reading as separate blank sheds.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC28) and candidate.gltf render (judge-scratch-NJ28 sheets; fresh renders for all but 86002917, whose cached render was used after renderer timeout). Flat renderer shows textured walls as tan with painter-sort triangles; materials judged from sculpt.py palette/texture, geometry from render + code. Separate critical judge NJ28, did not sculpt.

Justification: Massing: main gable barn, SE shed addition, NW gable wing, south straw shed and cupola are all present, but relative sizes/splits are inferred and the south block dominates Photo 1's shingle gable/shed elevation. Openings: NE centre double doors, stable doors/windows and bridge arch exist in code, yet render shows sparse distorted windows and the arch is obscured behind the straw shed; NE elevation unseen. Features: louvered pyramidal cupola (roof cone too tall/pointy vs photo), retaining-wall block and foundation present. Materials: shingle-wall texture, dark brown wall/roof palette matches dark shingle siding/roof in Photo 1. Footprint: name/class match but footprint is large/merged with additions and straw shed, so fit is poor.

Identity confidence: high for identity, low for footprint split — Overture name 'R. Walker Barn' at 1.1 m, but merged footprint prevents a confident volume split.

## Re-judge NR24 (stage-5, independent, did not sculpt/fix)
Re-judge scores: 3.5/3/3.5/4/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Bridge arch still reads small and partly obscured behind the retaining/ramp block and straw-shed edge, the cupola cone is too tall/pointy vs Photo 1, and the 614 m2 merged footprint split remains inferred.
footprintProblem: merged

Candidate verified byte-identical to rounds/stage-5.gltf (cmp) and rendered fresh; compared with cache-NC28 nomination text/Photo 1 (from south) and prior JUDGE.md. Materials scored from sculpt.py palette/texture (shingle-wall texture, dark brown wall [0.4,0.31,0.24]/roof [0.3,0.27,0.24]), not the flat render's beige walls. Stage-5 improves on prior 3/2.5/3.5/4/2.5: straw shed shrunk/lowered, SE addition cut to footprint depth, level bands and regular upper south windows unify the tri-level main barn, no opening-regularity regression. But in the render the arch is still not the clear dark opening of Photo 1, NW/SE additions read as blank side sheds, NE stable elevation is unseen/inferred, and footprint fit stays below the bar because the merged footprint's volume split is conjectural.
Identity confidence: high for identity (Overture name 'R. Walker Barn'), low for footprint split.
