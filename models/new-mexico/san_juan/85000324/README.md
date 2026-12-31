---
nrhp_ref: '85000324'
name: Austin-McDonald House
state: new-mexico
county: san_juan
city: Aztec
address: 501 Rio Grande
gers_id: a0e09db6-9408-4fa0-8aaa-f1c3af6eda75
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.99120874166668
lat: 36.825609899999996
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000324
sculpt: sculpt.py
anchor:
  lon: -107.99120874166668
  lat: 36.825609899999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000211109956eff5ac059a25813b0694240bbb88d0670ff5ac05ebbb4e1b0694240f6fe507a70ff5ac0c444decdae6942403dc21f3471ff5ac047510c35af694240d8101c9771ff5ac02ab4626ead69424067ce9fdb70ff5ac013e85d06ad6942401415600e71ff5ac0079c001eac6942406e4cf49e6fff5ac096427b50ab6942407451e3946fff5ac0906b9e7eab6942403ef905056fff5ac0c093162eab694240393cce7e6eff5ac012a0a696ad6942406e94ab0e6fff5ac0e3772ee7ad694240211109956eff5ac059a25813b0694240
  bbox:
  - -107.991308
  - 36.8255365
  - -107.9911191
  - 36.8257105
publishable: false
footprint_problem: offset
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

# 85000324 — Austin-McDonald House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (3/4 view). Austin-McDonald (Koogler) House 501 Rio Grande: adobe first floor + frame second, both clapboard, hipped skirt between floors, paired two-story window bays wood-shingled, pointed shingles in gables/under porch eaves, porch at left with clapboard addition, rear additions, original 4-room adobe homestead enlarged c.1910. Photo: white 2-story, cross gables/dormer-like paired bays, lower shed additions.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `a0e09db6-9408-4fa0-8aaa-f1c3af6eda75` v1, score 20.5, dist 19.5 m,
area 202.7 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED by name/shape: top candidate aace88b2 is Saint Joseph Catholic Church (316m2, religious) rejected by name; 05529fc9 (294m2 square NW) rejected as institutional-scale square with no house subtype. Chosen a0e09db6 (203m2 cross-shaped residential/house trace, 19.5m, score 20.5) SE of point, cross plan converging with paired bays + rear additions. Assumptive, anchor unverified, front orientation inferred north to Rio Grande Ave.
Anchor = footprint ring vertex-mean (-107.99120874166668, 36.825609899999996), never the NRHP point
(-107.99135400599994, 36.82584524500004).

## Model / stages / palette / heights

1. Massing: two-story clapboard block, cross-gable roof, rear one-story addition.
2. Openings/features: paired two-story shingled window bays front, porch left, side windows.
3. Refinement: hipped skirt band between floors, pointed-shingle gable bands, porch columns.

Heights eave 6.2 m / total 8.8 m: Two stories + cross gables from Section 7/photo.
Gaps/inference: Front orientation and bay placement inferred; identity among neighbouring traces unverified.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Identity/orientation unverified: reassigned trace 19.5 m from point after rejecting church/neighbour traces; front direction inferred

Stage-5 changes: paired two-story shingled bays deepened with paired sash on both floors; hipped skirt as a projecting ledge (not a dark stripe); side windows reattached to core walls; porch posts/screen and gable fan; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'offset' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Documented identity strengthened on the offset trace: paired two-story shingled bays deepened with their own gable caps and wider paired sash, hipped skirt given a second ledge, pointed-shingle eave brackets added; rear addition and porch demoted in muted tone so the white cross-gabled core reads first. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 85000324 Austin-McDonald House (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85000324-render.png`, 4 azimuths; stage-2 render `85000324-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: Identity/orientation unverified: reassigned trace 19.5 m from point after rejecting church/neighbour traces; front direction inferred
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Generic white cross-gable two-story house; the defining paired two-story shingled window bays, hipped skirt between floors and pointed-shingle gables do not read (skirt is a dark stripe, porch is a floating slab). Photo's complex cross-gabled massing with lower additions is flattened.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: paired bay windows, porch-at-left, decorative block screen and clapboard/adobe floor distinction absent. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: paired two-story shingled bays deepened with paired sash, hipped skirt as projecting ledge, side windows on core walls, porch posts added. Identity/orientation still unverified on the reassigned trace 19.5 m from the NRHP point.
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/orientation unverified; offset reassigned trace
footprintProblem: offset

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: white cross-gabled core, paired shingled two-story bays, hipped skirt ledge and porch, rear addition demoted; identity/orientation still unverified on offset reassigned trace.
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/orientation unverified; offset trace
footprintProblem: offset
