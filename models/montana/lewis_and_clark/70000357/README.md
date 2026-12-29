---
nrhp_ref: '70000357'
name: null
state: montana
county: Lewis and Clark
city: null
address: null
gers_id: 0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4
status: finished
publishable: true
held_reason: null
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000357
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 70000357 Former Montana Executive Mansion — tranche E rebuild (HELD)
Status: HELD — candidate 95eeca2a already finished as Kluge House 70000358 and 65m2 cannot be 3-storey 20-room mansion; needs rematch to true mansion footprint. Evidence-form candidate held=true, overtureBuildingId=null; index/models-by-gers untouched.
Evidence: index heldReason/judge ONLY (3-storey, 20-room mansion, 6th Ave and Ewing St). Old script has no docstring; no synthesis/photo evidence in index. Facade, material, colour, dims (16x13m), portico, hip roof, dormers below are INFERRED placeholder massing to document the attempt — not sourced detail. Do not promote.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000357.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000357.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/70000357 (not read this tranche; task scoped to index/docstring evidence)
Anchor: local (0,0)=inferred form centre; NO GERS anchor. NRHP point -112.048060,46.581319 locator only.
Stages/improvements: 1 3-storey hip-roof massing+portico -> 2 symmetrical bay windows/door/columns -> 3 floor bands, dormers, chimneys, steps.
Gaps: essentially all architectural detail unsourced in available evidence; true footprint rematch + nomination Section 7/photos read required before any real sculpt.


## Stage 6 fix round (2026-12-29) — rematched to 304 N Ewing, candidate for judge
Index locator point (-112.048060,46.581319) is ~1.24 km SW of the
mansion (nomination: 6th Street and Ewing; 304 North Ewing Street).
Latest Overture 2026-12-16.0 at true site: GERS
0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4 "Original Governor's Mansion" (OSM
w493738878, 251 m2, rotated quad bbox 22.5x21.0 m, centroid
-112.035122,46.587844 = sculpt origin) containing the 304 N Ewing
address point. Rebuilt from nomination text + 1970 photos (read/viewed
this round, replacing inferred placeholder): three-storey pressed brick,
stone foundation, offset steep hip roof, east-corner turret with conical
cap, cupola, chimneys, wraparound porch front/east inside polygon, steep
south gable dormer with arched inset balcony windows, large arched north
opening. Carriage house is separate, not in this footprint. Held flag
retained pending independent judge; index/models-by-gers untouched.
Gaps: porch/dormer extents from photos+imagery; heights photo-estimated
(Overture ML 7.48 m is main-block only, superseded).

## Stage 7 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Judge items: pressed-brick wall baseColorFactor applied (was beige);
turret openings added (3 faces x 3 floors, was blank cylinder); wraparound
porch given sloped shed roofs + fascia (was thin flat slab); stale extras
heightNote claiming inferred/not-sited placeholder replaced with rematch
truth. Held pending independent judge; index/models-by-gers untouched.
`candidate.gltf`=stage7, `iteration-7.png` rendered.

## Judge reviews

# JUDGE 70000357 Former Montana Executive Mansion — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 2.5, openingsBays 2.5, features 2, materials 2, footprintFit 1, mean 2.0
- Largest discrepancy: Essentially all architectural detail is inferred placeholder massing (only 3-storey/20-room/address in available evidence); candidate footprint already finished as Kluge House 70000358 and 65 m2 cannot be the mansion. Nomination Section 7/photos not read in tranche evidence.
- Judge fix: No stage-4 fix feasible: adding detail would fabricate unsourced architecture. No iteration-4-judge.png created; candidate left at stage 3.
- Final scores (stage 4 where applied): massingRoof 2.5, openingsBays 2.5, features 2, materials 2, footprintFit 1, mean 2.0
- Verdict: HELD
- Reason: FootprintFit=1.0 and every category <3, mean 2.0. Held; needs true-footprint rematch plus nomination text/photos read before any real sculpt.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration-6.png + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 d06ed38697e8fc1c2c34e66661fd4235397cb4d3623e0c9eb84294cba1a9c18e.
Rematch VERIFIED: 0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4 'Original Governor's Mansion' (OSM w493738878, 251 m2, bbox 22.5x21.0 m, centroid -112.035122,46.587844) contains the 304 North Ewing Street address point, place point adjacent; index locator ~1.24 km off is superseded. Model bounds sit inside polygon bounds.
Scores F/M/O/D: 4.0 / 3.5 / 3.0 / 2.5 = 3.25
Why not pass: three-storey massing, offset steep hip roof, east-corner turret with conical cap, wraparound porch, south gable dormer, cupola and chimneys read as the mansion and sit correctly, but candidate renders beige, not pressed brick (wall material has no baseColorFactor), turret is a blank cylinder with no openings, porch roof is a thin flat slab, and front fenestration/door read sparsely/shard-like in render. Stale extras heightNote still claims inferred/not-sited placeholder — must be cleaned before any promotion.
Largest fix: apply pressed-brick wall baseColorFactor, add turret openings, give porch roof real form; re-render + re-judge.
**FAIL / HOLD (rematch correct and strong; material/detail below bar)**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 8b591e7adde3603fa15e38f83249acfbf0ca24a6b8f95ed72794348d81af7d1b.

Scores F/M/O/D: 4.0 / 4.0 / 3.5 / 3.5 = 3.750

Pressed-brick baseColorFactor, turret openings 3 faces x 3 floors, sloped porch shed roofs/fascia and cleaned extras all verified in render/glTF. Three-storey massing, offset steep hip, turret+conical cap, wraparound porch, south gable dormer, cupola/chimneys read as the mansion on verified GERS 0b7daa55; fenestration still somewhat shard-like and porch columns thin, but above bar in every category.

Largest remaining fix: None blocking; optional fenestration/porch-column strengthening.

**Verdict: PASS**
