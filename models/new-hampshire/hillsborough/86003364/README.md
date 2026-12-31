---
nrhp_ref: 86003364
name: Old Post Office Block
state: new-hampshire
county: hillsborough
city: Manchester
address: 54--72 Hanover St.
gers_id: 14bebb19-d914-4dd3-8e36-a926c2d4862a
overture_version: 1
status: held
held_reason: 'held duplicate-GERS only (hillsborough-6): geometry PASS 4/4/4/4/3 =
  3.8, confident owner of shared GERS 14bebb19 (score 90, point-in-footprint, 29.6m
  facade = documented 100ft, T-plan rear ell); HELD solely because 75000123 Athens
  Building also claims 14bebb19 assumptively -- grouped as shared-GERS in index, Athens
  subdivision unconfirmed, footprint must not be double-counted (JUDGE stage-5 re-judge)'
lon: -71.46149796
lat: 42.991229329999996
eave_height_m: 13.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003364
sculpt: sculpt.py
anchor:
  lon: -71.46149796
  lat: 42.991229329999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000538e6e298cdd51c0e46d0091d97e4540fde71f3386dd51c0a3ac8493d97e454092a7f63386dd51c0d685c4e2dc7e45405c07623486dd51c0ff9cddb5df7e4540f1c6383586dd51c0f56569a7e67e45407ee5417a8add51c0cbe6bba5e67e4540b385d6798add51c086ea419ce27e45404ed4d2dc8add51c0f12a6b9be27e4540837467dc8add51c00987dee2e17e454012cdf22b8cdd51c075c707e2e17e4540538e6e298cdd51c0e46d0091d97e4540
  bbox:
  - -71.4616804
  - 42.9910146
  - -71.4613159
  - 42.991414
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'held duplicate-GERS only (hillsborough-6): geometry PASS 4/4/4/4/3
    = 3.8, confident owner of shared GERS 14bebb19 (score 90, point-in-footprint,
    29.6m facade = documented 100ft, T-plan rear ell); HELD solely because 75000123
    Athens Building also claims 14bebb19 assumptively -- grouped as shared-GERS in
    index, Athens subdivision unconfirmed, footprint must not be double-counted (JUDGE
    stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge;
    grouped shared-GERS second ref, README finalized manually (finalize_county.py
    skips grouped refs)
  note: ship everything, quality noted; iterate up to 10 while improving; geometry
    PASS 3.8, held duplicate-GERS only
---

# 86003364 — Old Post Office Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held (duplicate-GERS only): judge + stage-5 re-judge 4/4/4/4/3 = 3.80 HELD; geometry passes, held solely on shared GERS 14bebb19 with 75000123 Athens Building (see split below).

## Evidence (Section 7 read; Photos PDF viewed)

1876 Old Post Office (Mirror) Block: 3-story red brick High Victorian Italianate, 100ft Hanover St (south) facade, T-plan, main block 70ft deep, 3-story 40ft-wide rear ell north 96ft to Derryfield Lane, 1-story mid-20c wings filling lot; facade 3 symmetrical elements, 4 brick piers, granite belt courses, 10-bay storefront with 3 recessed entrances + cast-iron cornice, 15-bay upper facade red pressed brick with granite sills/beltcourses and carved label/hood moulds, central bays flat/segmental/round/lancet arches, former pediment gone, bracketed/arcaded frieze cornice. Photo 1 south facade viewed.

## Match decision

Chosen 14bebb19 1163.4m2 score90 dist0 point-in-footprint, 29.6m facade = 100ft, T/ell plan to north; adjacent e1cb0b71 is Harrington-Smith Block (86003367), rejected here. Confident. Identity: confident. Score 90.0, dist 0.0 m,
area 1163.4 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.46149796, 42.991229329999996), never the NRHP point
(-71.46160090599994, 42.99115572300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.
4. Judge gate: 4/4/4/4/3 = 3.8, HELD only on shared-GERS identity. Largest discrepancy: shared GERS 14bebb19 also claimed by 75000123 Athens Building.
5. Fix round: minor geometry polish only (granite label moulds over central arched bays, granite pier bases, regular rear-ell side windows); identity split documented below, geometry already passed. Saved as `rounds/stage-5.gltf`; re-judged HELD duplicate-only at unchanged 3.80.

Heights eave 13.2 m / total 14.0 m. Eave 13.2m/total 14.0m cornice, 3 tall commercial stories from photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Shared-GERS split (stage 5, judge discrepancy)

Judge HELD this model (geometry 4/4/4/4/3 = 3.8, footprintProblem: merged)
solely because GERS `14bebb19-d914-4dd3-8e36-a926c2d4862a` is also claimed
by 75000123 Athens Building (76-96 Hanover St., assumptive, score 38.1,
dist 1.9 m, margin 2.2, itself HELD unsure-match). Documented split: this
record (54-72 Hanover St.) is the confident owner of 14bebb19 -- score 90,
point-in-footprint, 29.6 m facade = documented 100 ft, T-plan with 40 ft
rear ell north matching the outline. Athens Building must be assigned its
own footprint (its L/auditorium reading of this same outline is the
duplicate claim) or remain held as a grouped shared-GERS ref; both records
cannot ship owning this footprint. No geometry change was needed for the
split; stage 5 is minor polish only (see stage list). Index-level
reassignment of 75000123 is outside this building's folder and is flagged
for the county coordinator.

Final grouping (county finalization 2026-12-30): index.yaml groups both refs under the single GERS key `14bebb19-d914-4dd3-8e36-a926c2d4862a` (nrhpRefs [75000123, 86003364], heldRefs both, status held); this record is the confident geometry owner, Athens remains the assumptive held claim. The grouped index entry's modelFile/bytes/sha256 point at the first ref (75000123/candidate.gltf); this building's own sculpt.py/candidate.gltf remain in this folder. Footprint area counted once.

## Judge reviews

# Judge review — 86003364 Old Post Office Block
Judge agent: 9a88571b-4fcf-400b-b18a-a0aa1f555398
Final scores: 4/4/4/4/3 = 3.8
Verdict: HELD
Largest discrepancy: Resolve the shared GERS 14bebb19 claim with 75000123 Athens Building before shipping; both cannot own this footprint.
footprintProblem: merged

Model itself is strong: 100 ft Hanover facade, 15-bay upper front with varied central arches, 10-bay storefront with three entrances, piers, granite belt courses and bracketed frieze match text/photo.
T-plan with 40 ft rear ell north and one-story side wings fills the outline correctly; heights and red pressed brick/granite palette are right.
But GERS 14bebb19 is also claimed by 75000123 Athens Building (76-96 Hanover, assumptive, already HELD unsure-match), so this footprint is a duplicate/merged claim.
Verdict held on identity/footprint grounds despite passing geometry scores; assign Athens its own footprint or document the split.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: HELD
Largest discrepancy: Coordinator must reassign 75000123 Athens Building its own footprint or group it as shared-GERS; it still claims 14bebb19, so this footprint would be double-counted.
footprintProblem: merged
Stage-5 label moulds, granite pier bases and regular rear-ell side windows are evidence-based polish with no regression vs stage 3.
Geometry remains passing (100 ft/15-bay facade, T-plan ell, brick/granite), unchanged mean from prior 3.8; held solely on the unresolved duplicate GERS claim.
