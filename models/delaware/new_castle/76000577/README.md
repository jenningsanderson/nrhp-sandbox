---
nrhp_ref: '76000577'
name: Friends Meetinghouse
state: delaware
county: new_castle
city: Wilmington
address: 4th and West Sts.
gers_id: 9bc6df10-ee50-45b5-969e-03a69da92fd8
overture_version: 2
status: finished
lon: -75.55430146
lat: 39.74216412
eave_height_m: 7.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000577
anchor:
  lon: -75.55430146
  lat: 39.74216412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3bef8fd76e352c0a125d93400df4340e5e1f3797be352c04b0169ff03df4340dda51eb37de352c03ddc69c6fdde4340bc82233779e352c09200dafbf9de4340c3bef8fd76e352c0a125d93400df4340
  bbox:
  - -75.5545471
  - 39.7420039
  - -75.5541377
  - 39.7423095
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 76000577 — Friends Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'six-bay, two-story, brick facade laid in Flemish bond. There are double doors in the second and fifth bays. These doors and the side doors each have porticos with hipped roofs supported by a pair of tapered Ionic columns'; 'two interior end chimneys'; 'north and south three-bay gable ends are pedimented... A double door with pillared portico and a small gallery door are in both ends'; 'windows on the first floor have twelve-over-twelve light sashes while the second-floor and attic windows are eight-over-twelve... four-panelled shutters'; 'one-story, nineteenth-century wing is to the west... In 1951 an annex was added to this wing'; 'heavy tile roof'. Photo p.1 viewed: six-bay east facade, two door porticos, shuttered windows, steep roof.

## Match decision

Top candidate chosen: Overture name 'Wilmington Friends Meeting House', score 57.3, dist 1.9 m, area 647.8 m2. Identity confident. Footprint is a single 24x26.7 m rectangle merging main block + west wing/annex; decomposed into main v-10.7..5.5 and one-story west annex v5.5..16.1 (split inferred, flagged).

Chosen GERS 9bc6df10-ee50-45b5-969e-03a69da92fd8 v2, score 57.3, dist 1.9 m,
area 647.8 m2, Overture height 6.22580099105835, name 'Wilmington Friends Meeting House',
evidence ['dist 1.9m', "name-sim 0.77 'Wilmington Friends Meeting House'"]. NRHP point [-75.55436626799997, 39.74202354500005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55430146, 39.74216412), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main six-bay two-story block u-14.4..9.6 v-10.7..5.5, steep gable roof with pedimented gable ends, two facade door porticos (bays 2 and 5), end door porticos, shuttered sash windows, interior end chimneys; one-story west wing/annex with centre-gable roof.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porticos as documented; lettering not modelled.

Heights: eave 7.6 m, total 12.6 m. Two-story facade eave 7.6 m, steep tile roof ridge 12.2 m, chimneys 12.6 m from Photo p.1 (facade from east); Overture height 6.23 m below ridge, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

# Judge review — 76000577 Friends Meetinghouse (tranche NJ10, separate critical judge)

Final scores: 4.0/4.0/4.0/3.5/3.5 = 3.8
Verdict: PASS
Largest discrepancy: The one-story west wing/annex split inside the merged rectangular footprint is inferred, so the annex massing/roof is the least evidenced part.
footprintProblem: merged

Identity confidence: high — Overture name 'Wilmington Friends Meeting House' 1.9 m away; footprint merges main block with west wing/annex.

Justification: Massing/roof 4.0 — six-bay two-story main block under a steep gable with pedimented ends and interior end chimneys, plus lower one-story annex, matches Photo p.1 proportions. Openings/bays 4.0 — doors in bays 2 and 5, shuttered sash windows above/below in regular rhythm, three-bay gable ends with centre door and attic window. Features 4.0 — hipped door porticos on paired columns on facade and both ends, pale four-panel shutters, cornice band. Materials/color 3.5 — brick palette with pale shutters/trim and brownish heavy tile roof. Footprint fit 3.5 — merged 24x26.7 m rectangle decomposed plausibly and flagged; annex boundary unverified.
