---
nrhp_ref: '73000746'
name: Clay County Courthouse
state: kansas
county: clay
city: Clay Center
address: 5th and Court Sts.
gers_id: 5ba17c50-01c9-419b-a5c0-0e2f590137a0
overture_version: 1
status: finished
held_reason: null
lon: -97.125564725
lat: 39.3767603
eave_height_m: 10.6
total_height_m: 19.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000746
sculpt: sculpt.py
anchor:
  lon: -97.125564725
  lat: 39.3767603
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002fcf94e70b4858c079ed2d4036b04340df13909b064858c026efd23c36b04340eb347799064858c0e700c11c3db043400650e7e50b4858c03aff1b203db043402fcf94e70b4858c079ed2d4036b04340
  bbox:
  - -97.1257266
  - 39.3766552
  - -97.1254028
  - 39.3768654
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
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

# 73000746 — Clay County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge scores 3/4/3/4/3 = 3.4 HELD, footprintProblem: too-big (see JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Romanesque stone courthouse, full basement+attic, ~80x60ft, main tower 65ft (19.8m). Rough-hewn banded stone, smooth bands at floor/roof lines, shingled hip roof converging at central clock tower with pyramidal roof, smaller pyramidal corner roofs, projecting gabled entrance features each side flanked by square stone spires, stone dormers on corner/clock towers, basement+1st rectangular sash with monolithic lintels, 2nd large semicircular-arched windows, semicircular-arched ground entrances S/W/N. Photo west facade viewed.

## Match decision

Chosen named GERS score 115.0 point-in-footprint dist 0 area 648.9m2, margin 96.2 over Clay County Museum neighbour; footprint 27.9EWx23.2NS includes entrance projections/corner towers vs stated 80x60ft core. Identity confident.
Anchor = footprint ring vertex-mean (-97.125564725, 39.3767603), never the NRHP point
(-97.12558560899998, 39.37680159900003). Candidate score 115.0, dist 0.0 m,
area 648.9 m², sources OpenStreetMap.

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.9×23.2 m block on footprint axes
   (u=EW, v=NS, angle 0°), roof/tower/pavilion massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign/tablet bands
   as documented; lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): tall narrow clock tower projecting from west facade centre with steep pyramidal cap + finial (replacing squat central pyramid), projections pulled inside footprint, corner blocks slimmed, dormers moved to corner towers, slender spires flanking entrance gables. Regression check vs stage 3: window regularity/bay rhythm preserved, no complexity added without evidence; verified no-arg run writes candidate.gltf and render checked.

Heights eave 10.6 m / total 19.8 m from nomination form and
photo proportion (see sculpt.py docstring). Wall [0.72, 0.62, 0.48, 1], roof [0.32, 0.3, 0.3, 1],
texture stone. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 73000746 Clay County Courthouse

Scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Clock tower is a squat, broad central pyramid; the photo shows a tall, narrow tower projecting from the west facade centre, rising well above the hip roof to a steep pyramidal cap with finial.
footprintProblem: too-big

Evidence: Section 7 (80x60 ft, 65 ft tower, banded rough-hewn stone, hip roof to central clock tower, pyramidal corner roofs, gabled entrance features flanked by square stone spires, stone dormers on corner/clock towers, rectangular basement/1st sash, large semicircular-arched 2nd windows, arched entrances S/W/N) and west-facade photo, compared with candidate render and sculpt.py.
Critique: Massing/roof 3 — hip, corner pyramids and entrance pavilions present, but tower form/position and oversized corner blocks distort the silhouette; pavilions project beyond the footprint on all four sides although the footprint already includes projections. Openings/bays 4 — regular rhythm, arched 2nd floor over rectangular 1st/basement, arched entrances on three sides; counts plausible. Features 3 — clock discs, bands and dormers present, but dormers sit on the main roof slopes rather than corner/clock towers and the spires read as small chimneys atop pavilion corners rather than flanking the stone gables. Materials/color 4 — tan stone, pale trim bands, dark shingled roofs match. Footprint fit 3 — named footprint, point-in, identity confident, but modelled projections overshoot it.
Regression/detail check: Window regularity good, no irregular/overlapping openings; silhouette details checked — finial present but tower cap too broad/low, spires and dormers misplaced as above, no signage expected, no chimneys documented or modelled.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + west-facade photo (cache-ks2-4) vs stage-5 render, compared with stage-3.
Final scores: 3.5/4/3.5/4/3.5 = 3.7
Verdict: PASS
Largest discrepancy: clock tower is now tall/narrow projecting west with clock and finial, but its pyramidal cap is still broad and entrance spires read as small chimneys rather than square stone spires flanking the gables.
footprintProblem: none
Critique: massing/roof 3.5 (hip, slimmed corner pyramids, tower form corrected), openings/bays 4 (arched 2nd over rectangular 1st/basement, arched entrances, regular), features 3.5 (clock discs, bands, corner-tower dormers; spires simplified), materials/color 4 (tan banded stone, pale trim, dark roofs), footprint fit 3.5 (named point-in, projections now inside footprint, prior overshoot resolved).
Regression/detail check: window regularity preserved vs stage-3, no irregular overlaps; finial/tower cap/dormers checked, no signage/chimneys expected.
