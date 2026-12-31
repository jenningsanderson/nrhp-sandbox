---
nrhp_ref: '90000599'
name: Baskin Building
state: new-mexico
county: eddy
city: Artesia
address: 332 W. Main St.
gers_id: 97e25b1c-4705-42d6-9aa9-a53c829aeb20
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.40069731666667
lat: 32.842532416666664
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000599
sculpt: sculpt.py
anchor:
  lon: -104.40069731666667
  lat: 32.842532416666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a3dcc71baa195ac0b8358efdd16b4040d1aa3bbba1195ac0183ec7ecd16b40401e8d9eb6a1195ac0f7b0170ad86b404047061445a3195ac0b5ef9b0cd86b404095e87640a3195ac0ee934847de6b40400801f912aa195ac03b8db454de6b4040a3dcc71baa195ac0b8358efdd16b4040
  bbox:
  - -104.4010076
  - 32.8423439
  - -104.4004952
  - 32.8427225
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000599 — Baskin Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos not digitized. Baskin Building 1905 two-story artificial stone concrete block plain commercial, rectangular 50x80ft flat roof partial basement, faces south corner Main/Fourth 12ft from each, abuts one-story east+north, south elevation three bays two wide + narrow second-floor entrance, iron supports glass show windows, west wall three windows enlarged, portico removed 1920s rebuilt in renovation second-story door to balcony, earthquake cable brace south wall.

Nomination availability: Text digitized/read; Photos not digitized. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `97e25b1c-4705-42d6-9aa9-a53c829aeb20` v2, score 90.0, dist 0.0 m,
area 1782.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 90.0 point-in-footprint but 1782m2 trace is merged downtown block (documented building 372m2); identity by point-in + corner lot, model documented 50x80ft block offset SW in frame toward Main/Fourth corner. Yates Building candidate rejected by name. Anchor verified point-in but model offset flagged.
Anchor = footprint ring vertex-mean (-104.40069731666667, 32.842532416666664), never the NRHP point
(-104.40084492399995, 32.84256379000004).

## Model / stages / palette / heights

1. Massing: documented 15.2x24.4m two-story artificial-stone block flat roof.
2. Openings/features: three south bays show windows, narrow stair entry, west windows, upper windows.
3. Refinement: rebuilt portico/balcony, cornice band, cable brace hint.

Heights eave 7.6 m / total 8.3 m: Two stories flat roof from Section 7; Overture height 5.78m low for 2-story commercial.
Gaps/inference: No photos: bay rhythm from text; merged trace offset approximate.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): 1782 m2 trace is a merged downtown block versus documented 50x80 ft building; model offset SW in frame, anchor/footprint fit poor

Stage-5 changes: rebuilt portico completed with iron supports, entablature and pediment under the balcony; show-window iron mullions; west-wall windows enlarged; earthquake cable brace modelled on the south wall; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Documented 50x80 ft block now reads first inside the merged downtown trace: one-story east/north abutments split off as lower muted blocks, portico and balcony enlarged to full front width and depth with stouter iron supports, and the earthquake cable brace rebuilt as a bold X across the south wall. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 90000599 Baskin Building (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`90000599-render.png`, 4 azimuths; stage-2 render `90000599-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: 1782 m2 trace is a merged downtown block versus documented 50x80 ft building; model offset SW in frame, anchor/footprint fit poor
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Two-story artificial-stone plain commercial block, flat roof, three-bay south elevation with narrow second-floor entrance, show windows and rebuilt portico/balcony follow Section 7 (no digitized photos), but west-wall window rhythm is invented and merged footprint undermines placement.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: iron supports/glass channeling, earthquake cable brace on south wall and abutting one-story east/north buildings not modelled. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs Sec.7 (photos not digitized): portico completed with iron supports/entablature/pediment under balcony, show-window mullions and enlarged west windows. Portico/balcony still small, cable brace barely reads, and the 1782 m2 trace is a merged downtown block vs the documented 50x80 ft building.
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged downtown-block footprint vs documented 50x80 ft building
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs Sec.7 (photos not digitized): documented block reads first with full-width portico/balcony, iron supports and X cable brace, abutments demoted; merged downtown-block trace vs 50x80 ft building remains.
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged downtown-block footprint vs documented 50x80 ft
footprintProblem: merged
