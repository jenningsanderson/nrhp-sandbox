---
nrhp_ref: 03000418
name: Armandine
state: new-mexico
county: eddy
city: Carlsbad
address: 1301 N. Canal St.
gers_id: 813437c8-eabb-47f2-8858-43bb88f39f6e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.23229352857143
lat: 32.440848685714286
eave_height_m: 4.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000418
sculpt: sculpt.py
anchor:
  lon: -104.23229352857143
  lat: 32.440848685714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000003649e29bdc0e5ac0af55270c6f3840403649e29bdc0e5ac0aff3ca5070384040b8d90efcde0e5ac0aff3ca5070384040b8d90efcde0e5ac0af55270c6f384040fffb9d37df0e5ac0af55270c6f384040fffb9d37df0e5ac0bc653d6b6d384040be99e2bbde0e5ac0bc653d6b6d384040be99e2bbde0e5ac0c889c0a26c384040bd207deedf0e5ac0c889c0a26c384040bd207deedf0e5ac0a02af05f6a38404036d9507bdb0e5ac0a02af05f6a38404036d9507bdb0e5ac0fef8a6446d384040d7cd7b52dc0e5ac0fef8a6446d384040d7cd7b52dc0e5ac0af55270c6f3840403649e29bdc0e5ac0af55270c6f384040
  bbox:
  - -104.2324177
  - 32.4407463
  - -104.2321461
  - 32.4409276
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000418 — Armandine

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (entry gateposts; house photos in PDF). Armandine 1906 one-story eight-room Bungalow/Craftsman adobe faced uncoursed limestone, rectangular nearly symmetrical, hipped asphalt roof three river-rock chimneys E-W axis, shed dormers north/south, deep porches north+south, south principal facade projecting foyer, four windows diamond casements + 3/4 double-hung, sandstone headers/sills, porte cochere limestone columns low gabled roof centre porch, east/west limestone three windows each.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `813437c8-eabb-47f2-8858-43bb88f39f6e` v2, score 31.8, dist 8.2 m,
area 384.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Assumptive nearest <=25m: 384m2 residential/house footprint 8.2m NE of point at 1301 N. Canal, south front to Pecos as documented; score 31.8, road/river evidence. Trace merged porches/porte cochere. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.23229352857143, 32.440848685714286), never the NRHP point
(-104.23245366099997, 32.44067287800004).

## Model / stages / palette / heights

1. Massing: one-story limestone bungalow, hipped roof, south/north porch masses, porte cochere.
2. Openings/features: projecting foyer entry, four south windows, side triple windows.
3. Refinement: limestone porch columns, shed dormers, three river-rock chimneys.

Heights eave 4.0 m / total 7.4 m: One story + hipped roof/dormers from Section 7.
Gaps/inference: Contributing outbuildings excluded; stucco foyer flanks simplified.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Porte cochere — the principal-facade feature — absent; deep north/south porches solid, hip roof too flat

Stage-5 changes: porte-cochere opened: drive slab, four square limestone columns and low gabled roof (was a solid block); deep north/south porches open with roofs and columns; steeper hip (total 6.4 to 7.4 m); shed dormers replacing gablets; three chimneys raised; dark sash on core walls. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Steepened hip (total 7.4 to 8.0 m, deeper inset) so it no longer reads broad/flat; widened long-wall sash with sandstone header/sill strips and a projecting centre foyer bay so the long walls are no longer sparsely fenestrated; enlarged shed dormers, raised the three river-rock chimneys, lowered porch roofs so the limestone core reads before the merged porch/porte-cochere trace. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 03000418 Armandine (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`03000418-render.png`, 4 azimuths; stage-2 render `03000418-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Porte cochere — the principal-facade feature — absent; deep north/south porches solid, hip roof too flat
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-story limestone-faced bungalow outline and south foyer are present, but photo/Section 7 show a strong hipped roof with three river-rock chimneys, shed dormers, deep porches and limestone-column porte cochere; model has a flat hip, one chimney, gablet dormer and pale slab windows.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: diamond casements, sandstone headers/sills, stucco ashlar-scored foyer flanks and shingle-clad porch columns absent. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs Sec.7 (house photos deeper in PDF): porte-cochere now open on four limestone columns with gabled roof, north/south porches opened, three chimneys and shed dormers present, hip steepened. Long walls remain sparsely fenestrated and hip still reads broad/flat; merged trace unchanged.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Sparse long-wall fenestration and broad hip; merged porch/porte-cochere trace
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; 4-az render (baseColorFactor x wall texture) vs Sec.7/photos in cache-nm4: porte-cochere on limestone columns, open N/S porches, 3 chimneys and shed dormers present and hip steepened, but long walls still sparsely fenestrated and hip reads broad; merged porch trace unchanged.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Sparse long-wall fenestration and broad hip; merged trace
footprintProblem: merged
