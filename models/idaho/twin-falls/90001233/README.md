---
nrhp_ref: '90001233'
name: Bickel School
state: idaho
county: twin-falls
city: Twin Falls
address: 607 Second Ave. E.
gers_id: d9c6b704-8a5c-44aa-9b5f-711a8e943501
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.46224726
lat: 42.55205978666666
eave_height_m: 8.2
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001233
sculpt: sculpt.py
anchor:
  lon: -114.46224726
  lat: 42.55205978666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000f220e28b9b9d5cc033ff4355a74645400f14d3e0919d5cc0b1097ab9994645406f3ce98e8f9d5cc0fd80ac4c9d464540cdc2e803939d5cc05ad3612aa2464540082351c3929d5cc0f47d82d5a246454089682a7a969d5cc0863f1e55a8464540e30f502b969d5cc0c185e1c8a8464540c5df9b4b969d5cc089eaad81ad4645400c303dab969d5cc0fae70e07ae46454031b3cf63949d5cc0b7a4598fb14645406254ade0929d5cc023337271af464540eb0fde68919d5cc0345074b8b14645401926aebe959d5cc019c8b3cbb7464540f220e28b9b9d5cc05904b5ceae464540f220e28b9b9d5cc00e5f7017ab464540f220e28b9b9d5cc033ff4355a7464540
  bbox:
  - -114.4626188
  - 42.5515663
  - -114.4618871
  - 42.552484
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001233 — Bickel School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937-38 red-brick Colonial Revival school, V plan: diagonal NW primary facade across corner, two classroom wings parallel to streets, two stories (one-story auditorium inside V + library/gym projection), flat roof, main entry terra-cotta surround, Tuscan columns/pilasters, semicircular balcony, Palladian window above, pediment outline, two oculus windows, double-banked windows flanking, wings three sets of five windows each floor, end entrances with columns/balcony, rear auditorium five arched windows, belt course. Photos NW + SE.

## Match decision

score 33.7 just under 34 but nearest 6.3m (assumptive, flagged); 2450m2 outline is merged V complex, model inset V prism.
Candidate d9c6b704-8a5c-44aa-9b5f-711a8e943501 v2 score 33.7, dist 6.3m, area 2449.5m2, height None, evidence ['dist 6.3m']; assumptive flagged (score<34, nearest<=25m).
Anchor = footprint ring vertex-mean (-114.46224726, 42.55205978666666), never the NRHP point [-114.46221462899996, 42.55203315400007].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 8.2 m / total 12.2 m from nomination stories/dimensions and photo proportion.
Wall [0.54, 0.27, 0.2, 1], roof [0.31, 0.28, 0.26, 1], accent dark glass, texture brick — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Merged outline inset; fire escapes/lettering not modelled; wing interiors not modelled. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Rebuilt at documented scale inset from the merged outline: two distinct two-story classroom wings parallel to the streets, diagonal NW primary block, one-story auditorium inside the V and one-story library/gym projection at the east wing end; primary facade with terra-cotta entry, Tuscan columns/pilasters, semicircular balcony with iron rail, Palladian window, pediment outline and two oculi, double-banked flanking windows; three sets of five windows per floor on street facades, sets of five on inner-V facades, five arched auditorium windows; end entrances with columns/balconies; tall brick chimney. Merged outline remains footprintProblem too-big; massing does not fill it.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 90001233 — Bickel School — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 2.0/2.0/1.5/3.5/2.5 = 2.3
Verdict: HELD
Largest discrepancy: The V plan is a single sprawling flat-roof polygon with no diagonal primary facade, balcony, Palladian window or oculi.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Only the red-brick colour and a vague V footprint survive. The merged 2,450 m2 outline is modelled as one blob roof (extent far beyond a readable school), classroom wings are not distinct two-story blocks parallel to the streets, the one-story auditorium inside the V and library/gym projection are not differentiated, street facades lack three sets of five windows per floor (sparse narrow singles instead), end entrances with columns/balconies are absent, belt course/terra-cotta trim is minimal, and the chimney is a stub. This is the weakest model in the tranche.

## Fix instructions (next round)

- Rebuild as two distinct classroom wings plus diagonal NW primary block and one-story auditorium inside the V, at documented scale.
- Model primary facade: terra-cotta entry, Tuscan columns/pilasters, semicircular balcony, Palladian window, pediment outline, two oculi, double-banked flanking windows.
- Restore sets-of-five window rhythm on street and inner-V facades and five arched auditorium windows.
- Record footprintProblem too-big; inset massing must not fill the merged outline.

Final scores: 3/3/2.5/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Diagonal NW primary block is a warped wedge with balcony/Palladian/oculi composition not legible; merged outline caps footprint fit.
footprintProblem: too-big
