---
nrhp_ref: '86003088'
name: Eastburn, J., Barn
state: delaware
county: new_castle
city: Newark
address: Pleasant Hill Rd. SW of Corner Ketch Rd.
gers_id: ca1dec36-b962-44ac-9065-e1135c1450c1
overture_version: 2
status: held
lon: -75.73155158333333
lat: 39.73550951666667
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003088
anchor:
  lon: -75.73155158333333
  lat: 39.73550951666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000005a3629bbcfee52c087eccdb925de43403b8a73d4d1ee52c056b8e52329de4340edb5453ed4ee52c0ab387aa125de4340a094ff7fd2ee52c024a35e4b23de4340ee5f5969d2ee52c08483bd8921de43405a3629bbcfee52c087eccdb925de4340
  bbox:
  - -75.7317043
  - 39.7353985
  - -75.7314289
  - 39.7356305
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003088 — Eastburn, J., Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photo 18 (barn from west) viewed. 'The barn is the only contributing building on this site... bi-level, stone structure with a frame front wall and a recessed stable wall. The walls on three sides are constructed of light-colored fieldstone with large, roughly dressed, rectangular fieldstone quoins. The frame wall has been re-sided with board and batten... The barn measures 37 feet by 52 feet. It stands in its original form with very few alterations... shed roof on the southeast long wall, which was added in the 1930's to shelter sheep.' Upper tripartite plan entered via large double doors; solitary northeast gable-end door; central double doors in lower level. Photo 18: blank stone SW gable, dark gable roof, white double doors in NW frame front wall, low white shed roof SE.

Match decision: Top candidate chosen: score 111.7, point-in-footprint, name 'J. Eastburn Barn', 279.9 m2. Footprint main rectangle ~16.2x11.7 m matches 52x37 ft text dimensions, plus SE sheep-shed strip. Identity confident.
Chosen GERS ca1dec36-b962-44ac-9065-e1135c1450c1 v2, score 111.7, dist 0.0 m,
area 279.9 m2, Overture height 5.141010761260986, name 'J. Eastburn Barn', class None,
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.87 'J. Eastburn Barn'"]. NRHP point [-75.73147294699999, 39.735544161000064] (never the anchor).
Anchor = footprint ring vertex-mean (-75.73155158333333, 39.73550951666667), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Bi-level fieldstone barn, stone gables/long SE wall, board-and-batten NW frame front wall with centre double doors, gable roof ridge NE-SW, low shed-roofed sheep enclosure along SE long wall.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   battens/quoins/cupolas/porch as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.0 m. Eave 6.2/ridge 9.0 m from Photo 18 proportions over 37 ft width; Overture height 5.14 m below eave, not used as total.
Uncertainties: SE shed length/height inferred from footprint strip+Photo 18; lower-level door positions partly inferred; quoins suggested by corner bands only.

Stage-5 fix (fixer NF33, judge NJ30 HELD 3.3): largest discrepancy was SE sheep shed as full-length tall cream rectangle overfilling triangular footprint strip. Shed rebuilt as low lean-to prism on the footprint trapezoid (-7.26,-1.81),(-11.04,-6.39),(8.84,-5.96),(8.9,-1.8): walls 0-1.9 m, sloped roof 1.95 m outer to 3.2 m at barn wall (was 2.7/4.4 m), triangular end infills, shed doors lowered within wall, quoin posts narrowed. Render checked (cache-NC29/render-stage5-86003088.png): low shed with diagonal SW end, no longer dwarfing barn. candidate.gltf copied byte-equal to rounds/stage-5.gltf (cmp OK).

## Judge reviews

# Judge — 86003088

Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: SE sheep shed is a full-length tall cream rectangle overfilling the triangular footprint strip, dwarfing the low shed in Photo 18.
footprintProblem: too-big

Massing/roof 3.5: bi-level stone barn at text size 52x37 ft with NE-SW gable ridge and NW frame front wall; shed addition overscaled. Openings/bays 3.5: large NW double doors, lower central doors and solitary NE gable door match text; extra front/shed doors inferred, blank SW stone gable correctly blank. Features 3.0: quoins reduced to full-height cream corner posts; shed roof/walls merge into one cream mass. Materials/color 3.5: light fieldstone palette (0.58,0.54,0.47, stone texture), dark roof, brown board-and-batten front panel and pale shed are plausible from B&W photo/text. Footprint fit 3.0: main rectangle matches footprint, but rectangular shed overfills the diagonal/triangular SE strip of the footprint polygon.

Identity: confident — point-in-footprint, Overture-named 'J. Eastburn Barn', sole contributing building. Separate critical judge, did not sculpt; candidate rendered and compared with cache-NC29 Photo 18 and Section 7.

## Re-judge NR27 (stage-5, independent; did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Sheep shed is now low and footprint-shaped but still a featureless cream lean-to (walls and roof same trim) with three invented doors, and quoins remain full-height cream corner posts rather than large dressed fieldstone quoins.
footprintProblem: none

candidate.gltf verified byte-identical to rounds/stage-5.gltf (cmp OK) and rendered; compared with cache-NC29 Photo 18/Section 7 and prior JUDGE.md (3.5/3.5/3.0/3.5/3.0 HELD, footprintProblem too-big). Stage-5 fix verified: shed rebuilt as low lean-to prism on the footprint trapezoid (walls 0-1.9 m, roof 1.95→3.2 m, diagonal SW end), no longer overfilling/dwarfing, so footprint 3.0→3.5 and footprintProblem too-big→none; massing/roof 3.5 (52x37 ft bi-level stone barn, NE-SW ridge, blank SW gable). Openings/bays 3.5: NW double doors, lower central doors and solitary NE gable door documented; extra front/shed doors and NE loft window inferred, SW shed door clipped by diagonal end. Features stays 3.0: narrowed quoin posts, battens and sill band only suggest quoins/recessed stable wall, which is not actually recessed. Materials/color 3.5 from sculpt.py palette: light fieldstone WALL=[0.58,0.54,0.47] stone texture, dark roof, brown board-and-batten ACCENT=[0.32,0.26,0.20] front panel, pale trim shed plausible for B&W Photo 18. No regression vs stage-3 (shed strictly lower/better fitted); mean 3.4 remains below 3.5 pass bar. Identity: confident — point-in-footprint, Overture-named 'J. Eastburn Barn', sole contributing building.
