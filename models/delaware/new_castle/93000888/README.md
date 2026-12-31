---
nrhp_ref: '93000888'
name: Meeteer House
state: delaware
county: new_castle
city: Newark
address: 801 Kirkwood Hwy., Mill Creek Hundred
gers_id: 798c58c3-d153-4617-8af8-33c9612d9ef7
overture_version: 2
status: finished
lon: -75.71849488000001
lat: 39.69570278
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000888
anchor:
  lon: -75.71849488000001
  lat: 39.69570278
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eaf7b30efded52c09a3798970dd94340026b3068fced52c0e90e62670ad943401583d1f6f9ed52c036785f950bd94340fd0f559dfaed52c0e7a095c50ed94340eaf7b30efded52c09a3798970dd94340
  bbox:
  - -75.7185704
  - 39.69563
  - -75.7183816
  - 39.6957633
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000888 — Meeteer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 1822-28 Federal frame dwelling, 2.5 story over raised basement, double pile, five-bay symmetrical south facade 39'6", weatherboard, beaded corner boards, rubble foundation, 6/6 sash (basement fixed), paneled door with transom/sidelights and temple-form surround, stone stoop, three 20th-c. gable dormers front, asphalt gable roof kicking at eaves, interior end chimneys both ends, box cornice, small 1-story rear addition, 19th-c. frame carriage house separate. Endwalls two windows/floor + attic windows. Rear asymmetrical, kitchen door east, four second-story windows, no dormers. Photos pp.1 facade,3 rear,13 carriage house viewed.

Identity confidence: confident — exact Overture name 'Meeteer House', score 40.5; 13.4 m facade vs documented 39'6" (12.0 m), orientation facade south. Chosen GERS 798c58c3-d153-4617-8af8-33c9612d9ef7 v2,
score 40.5, dist 24.5 m, area 152.6 m2,
Overture height 11.188149452209473, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Meeteer House",
evidence ['dist 24.5m', "name-sim 1.00 'Meeteer House'"]. NRHP point [-75.71810507299995, 39.695712263000075] (never the anchor).
Match decision: Top candidate kept (score 40.5>=34): exact name, 24.5 m, 152.6 m2. Footprint rectangle u-5.35..8.03/v-6.78..4.52 (ANG 17.4 deg); rear 1-story addition restored as shallow projection north of rectangle per Sec.7/Photo p.3, carriage house (separate candidate) not modelled.
Anchor = footprint ring vertex-mean (-75.71849488000001, 39.69570278), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.4 m. Eave 7.0 m (2.5 stories over raised basement), ridge 9.6 m, end chimneys 10.4 m from Sec.7 + Photos pp.1,3; Overture height 11.19 m exceeds ridge (likely trees), not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (fixer NF36, judge NJ33 HELD 4.0/4.0/2.5/3.5/4.0=3.6)
Largest discrepancy was the invented temple canopy on free-standing columns over the front door. Fix: canopy and columns removed; flat temple-form surround modelled against the facade per Sec.7/Photo p.1 (coupled pilasters, entablature, flat pediment triangle, four-pane sidelights, three-pane transom) with rubble stoop landing + steps. Documented 20th-c. rear porch added at the rear kitchen door (gable open-pediment roof on two posts + stoop/deck, Sec.7/Photo p.3). Related judge items: shutters completed (facade second-story louvered + endwall both floors, regular bays retained), endwall basement fixed sash added (west x1 toward rear, east x2), roof/chimney colour warmed to brown-grey [0.40,0.31,0.26] toward stretcher-bond brick (palette has no separate brick material; chimneys share roof tone). Render checked (pipeline render + z-buffer SE/NW in cache-NC34): no front canopy, flat surround and two-story shutter rhythm read on facade, rear post porch visible NW; pipeline painter-sort occlusion is pre-existing. `rounds/stage-5.gltf` byte-equal to candidate (`cmp` OK).

## Judge reviews

# Judge NJ33 (independent, did not sculpt) — 93000888 Meeteer House
Final scores: 4.0/4.0/2.5/3.5/4.0 = 3.6
Verdict: HELD
Largest discrepancy: Invented temple canopy on free-standing columns over the front door — Sec.7/Photo p.1 show a flat temple-form surround (coupled pilasters/pediment) and a rubble stoop, no porch; the documented post porch is at the rear kitchen door.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: 2.5-story five-bay double-pile gable block over raised basement, three front dormers, end chimneys, rear asymmetrical fenestration and 1-story rear addition match Sec.7/Photos pp.1,3; openings are regular (endwall basement sash omitted). Features fail the bar for the undocumented front canopy, roof-coloured (not brick) chimneys, and shutters only on the ground-floor facade. Materials scored from sculpt.py: off-white clapboard weatherboard, brown-grey asphalt roof, dark-green shutters are close. Footprint rectangle (13.4 m facade vs documented 39'6") plus rear addition just outside it is a good fit; carriage house not modelled.
Identity confidence: confident — exact Overture name, five-bay south facade and plan match Sec.7/photos.

## Re-judge NR30 (independent, did not sculpt/fix) — stage-5
Candidate verified byte-identical to rounds/stage-5.gltf (cmp OK); rendered candidate and compared with cache-NC34 nomination text/photos and prior JUDGE.md (NJ33 HELD 4.0/4.0/2.5/3.5/4.0 = 3.6).
Re-judge scores: 4.0/4.0/4.0/3.5/4.0 = 3.9
Verdict: PASS
Largest discrepancy: Contributing carriage house not modelled (separate footprint); within the house, asphalt roof and stretcher-bond brick chimneys share one brown-grey tone.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 fixes the prior largest discrepancy with no regression: invented front temple canopy/columns removed, flat temple-form surround (coupled pilasters, entablature, flat pediment, four-pane sidelights, three-pane transom) against the facade with rubble stoop per Sec.7/Photo p.1, documented gable post porch added at the rear kitchen door (Sec.7/Photo p.3), shutters completed on facade second story and both endwalls, and endwall basement fixed sash added. The 2.5-story five-bay double-pile gable block over raised basement, three front dormers, interior end chimneys, asymmetrical rear fenestration and 1-story rear addition remain regular and match Sec.7/Photos pp.1,3. Remaining defects are minor: rear second-story shutters and stoop side steps/railing omitted, beaded corner boards and eave kick not modelled. Materials scored from sculpt.py palette/texture, not the flat render: WALL [0.90,0.88,0.82] clapboard weatherboard and dark-green accent [0.10,0.14,0.11] shutters are close; ROOF warmed to [0.40,0.31,0.26] helps the brick chimneys but makes the asphalt roof browner than documented, hence 3.5. Footprint rectangle (13.4 m facade vs documented 39'6") plus rear addition just outside it remains a good fit.
Identity confidence: confident — exact Overture name 'Meeteer House', five-bay south facade, plan and dormers match Sec.7/photos.
