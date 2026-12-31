---
nrhp_ref: '83002332'
name: Newman, J. W. and Rachel, House and Bunkhouse
state: idaho
county: jerome
city: Jerome
address: E of Jerome
gers_id: e0a47278-1ffe-4abe-a097-ccaa0e522901
overture_version: 4
status: finished
held_reason: null
lon: -114.32525341666667
lat: 42.6646869
eave_height_m: 3.0
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002332
sculpt: sculpt.py
anchor:
  lon: -114.32525341666667
  lat: 42.6646869
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000add5c33cd0945cc0a47dbd0c10554540c5d27602d0945cc0ad6fbb2b1655454000a370e2d0945cc078e62f3e165545408f464fdbd0945cc0ad832804175545409576b4bbd1945cc077fa9c1617554540b8358efdd1945cc0396ba63110554540add5c33cd0945cc0a47dbd0c10554540
  bbox:
  - -114.3253168
  - 42.6645523
  - -114.3251959
  - 42.6647671
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002332 — Newman, J. W. and Rachel, House and Bunkhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

House: one-story approx 27x31 ft, shallow shingled gable roof narrow enclosed eaves, tongue-and-groove gable siding above one-story stone walls, interior red brick chimney, gable front centered door with narrow 1/1 sash each side, gabled overporch on steel pipes over concrete stoop, full-width frame addition approx 12 ft across rear with lower gable roof. Bunkhouse behind house on high basement approx 14x18 ft, shingled gable roof, shingles in gables, entrance offset left through low gable entrance hall approx 8x6 ft, 2/2 window on right and left walls. Photos: house from south, bunkhouse from west.

## Match decision

Nearest outline 9.9 m away, 9.9x23.8 m / 193 m2, merges house+rear addition+bunkhouse along N-S; both documented buildings modelled inset at documented scale within it, gap between them left open. Chosen e0a47278-1ffe-4abe-a097-ccaa0e522901 v4 score 30.1, dist 9.9 m,
area 192.8 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.3252534, 42.6646869), never the NRHP point
(-114.32543619699999, 42.66454145000006).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.0 m / total 5.2 m from documented dimensions
and photo proportion. Wall [0.35, 0.3, 0.24, 1], roof [0.34, 0.31, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Bunkhouse entrance hall simplified; house side fenestration plain where text silent.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002332

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Nearest outline (9.9x23.8 m, 193 m2) merges house, rear addition and bunkhouse, so the modelled gap/spacing and placement of the two buildings inside it are approximate and footprint fit is capped.
footprintProblem: too-big

House gable front with centred door, gabled overporch and lower rear addition, plus separate bunkhouse with entrance hall and basement window, follow the south/west photos; chimney is undersized and side fenestration is plain.

Fix round (stage-5): chimney enlarged/tallened, side and rear-addition fenestration added, bunkhouse front window added, separate 0.35 m plinths under house and bunkhouse with open gap between, showing two buildings inset in merged outline.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Spacing of house and bunkhouse inside the merged 9.9x23.8 m outline remains approximate (model fills the full outline length), and front sash are wider than the documented narrow 1/1 windows; mean below pass bar.
footprintProblem: merged

Re-judged candidate.gltf against Section 7 and south/west photos: chimney is enlarged, side/rear-addition fenestration and bunkhouse front window are present, and separate low plinths with an open gap show two buildings inset in the merged outline (slab-only about 19% of building plan), so footprint fit is no longer capped. Gable trim tint is heavy, overporch/bunkhouse entrance detail is plain, and openings/materials remain at 3.

Fix round (stage-6): house, rear addition and bunkhouse respaced at documented sizes inset in the merged outline with a clear 1.2 m gap just behind the house (bunkhouse corrected to 14 ft wide, entrance hall 8x6 ft offset left); front sash narrowed to the documented narrow 1/1 with pale frames, shouldered lintels, lug sills and meeting rails; gables and rear addition changed from heavy trim tint to wall material; quiet tight plinths, wall-material bunkhouse basement with coping course, overporch fascia/framed door/stepped stoop and framed bunkhouse entrance. Candidate = rounds/stage-6.gltf, reproduced by `python3 sculpt.py`.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Gable ends read as roof-textured hip-like slopes and the tongue-and-groove/shingle gables and frame rear addition are not materially distinct from the stone walls; the chimney is plain dark rather than red brick, and spacing inside the merged outline remains approximate.
footprintProblem: none

Stage-6 fix verified in z-buffered texture-aware front/end/plan renders of candidate.gltf (= rounds/stage-6.gltf): house, lower rear addition and bunkhouse are respaced at documented sizes with a clear open gap behind the house inside the merged outline, front sash are narrowed to framed 1/1 windows with shouldered lintels, lug sills and meeting rails flanking the centred door, and the overporch fascia/posts, framed door, stepped stoop, bunkhouse entrance, basement coping course and quiet plinths are visible. Side/rear/bunkhouse fenestration and the enlarged chimney remain without regression; materials and footprint fit stay at 3 for the generic coursed texture applied to gables/addition and the approximate merged-outline spacing.
