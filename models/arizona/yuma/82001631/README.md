---
nrhp_ref: '82001631'
name: Double Roof House
state: arizona
county: yuma
city: Yuma
address: 553 4th Ave.
gers_id: 066ed1be-2a64-4b6b-b268-02aa6819f3b6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62422817
lat: 32.71694773
eave_height_m: 3.0
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001631
sculpt: sculpt.py
anchor:
  lon: -114.62422817
  lat: 32.71694773
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000316dee9ef2a75cc0a004ec59c65b40400b5d8940f5a75cc0eecf4543c65b40407181ba37f5a75cc0607df266c35b404025c2d034f2a75cc066b0f380c35b4040d7df6d39f2a75cc077e79a13c55b404048afbc9af2a75cc024e93f10c55b4040316dee9ef2a75cc0a004ec59c65b4040
  bbox:
  - -114.624344
  - 32.7169007
  - -114.6241581
  - 32.7169907
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001631 — Double Roof House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front and side from northwest)

c.1911 one-story symmetrical frame cottage, rectangular plan 25 ft wide x 50 ft deep, double roof gabled ridge perpendicular to street: vented air space between lower weather roof and upper board-and-batten roof, crossed lattice tying upper/lower roofs, shed-roof porch across front on four turned posts, central entry flanked by rectangular windows, shingled exterior walls. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `066ed1be-2a64-4b6b-b268-02aa6819f3b6` v4, score 39.7, dist 0.3 m,
area 156.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 39.7, dist 0.3 m, area 156.8 m2, footprint 17.4x9.9 m vs documented 15.2x7.6 m incl. porch; dimension/orientation convergence good, east side of 4th Ave front west. Identity probable. Margin vs next candidate score: 14.6.
Anchor = footprint ring vertex-mean (-114.62422817, 32.71694773), never the NRHP point
(-114.62434575399999, 32.71694304400006).

## Model / stages / palette / heights

1. Massing: modelled walls u -10.7..6.5 m (east), v -5.0..4.6 m (north) about the
   anchor, front west; lower gable + raised upper board-and-batten gable with lattice ties, shed porch west on four posts.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): crossed lattice ties modelled as diagonal lattice filling the vented air space on both eaves, upper board-and-batten roof raised clear of the lower weather roof, shingled-wall tone deepened, front windows enlarged. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.0 m / total 6.0 m: One story + double roof from sheet/photo; Overture height 4.7 m between lower/upper roofs, total estimated to upper ridge.
Palette WALL [0.54, 0.44, 0.35, 1], ROOF [0.48, 0.44, 0.4, 1], ACCENT [0.28, 0.29, 0.3, 1], texture clapboard,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001631 (independent, az2-2 Yuma)

Scores: 3/3/3/2/4 = 3.0
Verdict: HELD
Largest discrepancy: Upper board-and-batten roof is a twisted oversailing slab and crossed lattice ties are reduced to tiny pegs, losing the defining double-roof construction.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001631-Text.txt / img/82001631-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001631.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Footprint dimensions/orientation converge well and lower+upper gables plus front shed porch are attempted, but shingled walls render as plain beige/clapboard, central entry/flanking windows are weak, and lattice/air-space reading fails. Detail check: lattice is structural identity, not decoration; restore crossed ties.

## Re-judge (stage-5, independent)

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Crossed lattice ties remain a thin eave strip and the upper board-and-batten roof still reads as an oversailing slab; front shed porch on four turned posts and central entry/flanking windows are barely legible in the render.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001631-Text.txt / img/82001631-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Double-roof massing now clearly reads with the upper roof raised clear of the lower weather roof, footprint dimensions/orientation converge well, and shingled-wall tone is deepened. Lattice is present on both eaves but small, windows render as bowties, and the front elevation is not established by this view.
Regression check: No complexity without evidence: lattice/air-space restoration is the documented identity, no chimney/signage invented; panelization bowties regress opening regularity vs stage-3.
