---
nrhp_ref: '100010113'
name: Scott A.M.E. Zion Church
state: delaware
county: new_castle
city: Wilmington
address: 629 E. 7th Street
gers_id: cc187651-e781-4d0b-871d-d51590307bb8
overture_version: 4
status: finished
lon: -75.5426333625
lat: 39.73994735
eave_height_m: 9.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010113
anchor:
  lon: -75.5426333625
  lat: 39.73994735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002392d739bce252c0547e0860b9de4340991e5e21bde252c0dceb4905bade4340ecff779fbee252c06224c511b5de43400dc17119b7e252c03bd164b5afde4340bbf9fce6b4e252c03d2e05ffb6de43408a6654cfb8e252c0d78a36c7b9de4340416c9f44bae252c0203537f0b4de4340a51133fbbce252c025be24dfb6de43402392d739bce252c0547e0860b9de4340
  bbox:
  - -75.5428847
  - 39.7397372
  - -75.5422914
  - 39.7400519
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010113 — Scott A.M.E. Zion Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate (geometry identical;
2-byte slug difference), pending judge. Status held pending independent judge.

## Evidence

NPS PDFs placeholder; Delaware SHPO form read (https://history.delaware.gov/wp-content/uploads/sites/179/2024/01/Scott-A.M.E.-Zion-Church-National-Register-Nomination-Form_SRB.pdf), Section 7 + photo log. Quoted: "tall, two-story, three-bay, parged brick church...Romanesque Revival...covered entry vestibule, a tripartite, Palladian-influenced window feature, arched stained glass windows...engaged brick pilasters and buttresses, and a brick corbel table"; hyphen "two-story, one-bay"; Community House "three-story, three-bay" projecting farther SW, "in-line with the row of attached brick rowhomes that continue to the northwest"; SE side "five bays...seven projecting stucco-ed buttresses". No Mapillary used.

## Match decision

Top candidate chosen (score 90 >= 34): GERS cc187651-e781-4d0b-871d-d51590307bb8 v4,
dist 0.0 m, area 857.3 m2, Overture height 5.245074272155762, floors None,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Identity confidence: probable — point-in-footprint but footprint merges neighbours (see problem).
NRHP point [-75.54244699999998, 39.73991300000006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.5426333625, 39.73994735), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos/log.
3. Materials/refinement: palette/texture, trim, signature features.

Form modelled: Church front-gable block with vestibule, tripartite arched feature, oculus, pilasters, SE 5-bay buttressed side + chimneys, rear bump-out; 2-story hyphen; 3-story Community House with regular windows/central doors; corbel bands throughout.
Heights: eave 9.0 m, total 12.8 m (see sculpt.py height note).
Render checked with pipeline/render_gltf_png.py; obvious errors fixed
(Parker glass-front/sign cone, St. Nicholas porch steps). Isometric renderer
triangulation shading artifacts remain on large wall planes.

## Uncertainties / footprint problems

857.3 m2 ML footprint merges attached rowhouses NW of Community House and its notch mismatches rear ells; NW strip of outline left unmodelled, splits inferred from bay counts. Anchor unverified — judge should scrutinise footprint fit.
No embedded photos; stucco color not stated (tan-grey assumed); heights from tall-2-story/3-story proportions; datestones/plaques not modelled.

## Stage 5 (fix round)
Judge HELD (3.1): merged 857 m2 footprint stretched church to
~19.6x26.2 m, overscaled for 3-bay front on 50x80 ft lot. Fix:
rescaled within footprint keeping SE corner/front plane — church
14.6 m wide (3 bays) x 22 m deep (5-bay SE side), hyphen 3.5 m
(1 bay, recessed front, full church length), Community House 10 m
(3 bays); NW footprint strip left unmodelled as neighbouring
rowhouses. All openings/pilasters/buttresses/chimneys repositioned to
new bay divisions (SE buttresses 1-2 close at SW corner per Sec.7,
chimneys above buttresses 3-4); added oval datestone, SE-buttress
plaques, hyphen rear door and Community House rear triple window from
Sec.7; Community House window heights now shrink by floor.
Regression check: tripartite feature, oculus, vestibule, corbel bands
and heights unchanged. candidate.gltf rebuilt no-args, copied
byte-identical to rounds/stage-5.gltf; render checked vs Sec.7
(no embedded photos in nomination).

## Judge reviews

# Judge review — 100010113 Scott A.M.E. Zion Church (NJ3, separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.5/3.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: The 857 m2 footprint merges attached rowhouses NW of the Community House and the church block is stretched to about 19.6 x 26.2 m, overscaled for the documented three-bay front on a 50 x 80 ft lot.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: probable — point-in-footprint at 629 E. 7th Street and the church/hyphen/Community House sequence is right, but the footprint is a merged row, so the building split is inferred from bay counts.

Justification: Delaware SHPO nomination Section 7 + photo log checked in cache-NC3 (NPS PDFs are placeholders, no embedded photos); candidate rendered to judge-scratch-NJ3/100010113.png and viewed. Massing 3.0: front-gable church, covered entry vestibule, 2-story hyphen and 3-story Community House are all present in the right order, but the church volume is too wide/deep and the hyphen/Community House are compressed against it, so proportions do not match a tall 2-story 3-bay church with 5-bay side. Openings 3.5: tripartite Palladian arched feature, narrow arched flank windows, circular gable window, SE 5 bays and regular Community House 3x3 windows are correct and regular; rear/NW openings are partly invented. Features 3.5: seven SE buttresses, front pilasters, corbel-table bands, vestibule and chimneys present; oval datestone/plaques absent. Materials 3.0: parged/stucco tan-grey is assumed (colour not stated) and stained glass is barely differentiated. Footprint 2.5: merged outline includes neighbouring rowhouses, its notch does not match the rear ells, and the NW strip is left unmodelled — footprint fit below the pass bar.

## Re-judge — stage 5 (NR9, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: The 857 m2 footprint still merges neighbouring rowhouses NW of the Community House, so the church/hyphen/Community House split is inferred from bay counts and the NW footprint strip is left unmodelled.
footprintProblem: merged

Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate (= stage-5, byte-identical) rendered to judge-scratch-NR9/100010113.png and compared with cache-NC3 Delaware SHPO Sec.7/photo log (NPS PDFs placeholders, no embedded photos) and prior JUDGE.md. Stage-5 fix verified: church rescaled to 14.6 m wide (3 bays, fits 50 ft lot front) x 22 m deep (5-bay SE side), hyphen 3.5 m full church length (documented extension), Community House 10 m/3 bays, SE corner and front plane kept; openings/pilasters/buttresses/chimneys repositioned to the new bays, oval datestone, SE-buttress plaques, hyphen rear door and Community House rear triple window added, Community House windows shrink by floor. Regression check: tripartite Palladian feature, oculus, vestibule, seven SE buttresses, corbel bands and heights unchanged; minor errors remain — corbel band also on rear elevation (Sec.7: except rear), NW second-storey exposed brick not differentiated, flat hyphen/Community House roofs inferred. Materials judged from palette/baseColor, not flat-render tan wall: WALL tan-grey [0.72,0.66,0.58] stucco texture (colour assumed, not stated), roof asphalt [0.27,0.27,0.29], trim cream [0.88,0.83,0.72], accent blue-grey [0.35,0.45,0.55] stained glass, now clearly differentiated in render.
Identity confidence: probable — point-in-footprint at 629 E. 7th Street and church/hyphen/Community House sequence correct, but merged footprint makes the split inferred.
