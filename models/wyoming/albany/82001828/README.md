---
nrhp_ref: '82001828'
name: Centennial Depot
state: wyoming
county: Albany
city: Centennial
address: WY 130
gers_id: 59ec2f61-0ce6-4c98-b3cd-d96c7a8cc0af
status: finished
held_reason: null
footprint_problem: wrong-building
footprint_evidence: wyoming-matches.json NRHP point (-106.13761, 41.29681) falls in
  unnamed footprint f061d1a3-de2d-4977-b1d2-007c7de533fe (score 90.0 point-in, 10.5x18.6
  m N-S, 188.9 m2), which cannot be the long E-W depot in the 1982 nomination photos;
  named 'Centennial Depot' footprint 59ec2f61-0ce6-4c98-b3cd-d96c7a8cc0af v2 (OpenStreetMap,
  27.0x9.9 m E-W, 267.1 m2, 57.8 m east) matches the photo form and was used
lon: -106.136753825
lat: 41.2967693
eave_height_m: 3.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001828
sculpt: sculpt.py
anchor:
  lon: -106.136753825
  lat: 41.2967693
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 01030000000100000005000000bd9580f3bd885ac0a273c817fea544400d51853fc3885ac0960dc6e3fda544405517f032c3885ac05081ddfafaa544403afc7fe6bd885ac05ce7df2efba54440bd9580f3bd885ac0a273c817fea54440
  bbox:
  - -106.136917
  - 41.2967218
  - -106.1365906
  - 41.2968168
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 82001828 - Centennial Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified, sha256 9604e3f3d0db07adf65539a40b0fe37dbdd1c965bf39ef7d9e0b4186d350dbda). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NW view) and visually compared with the nomination photos; hip steepened after first render. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage 5 below), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and addendum read, photos viewed (1982 views looking west/south: long depot with CENTENNIAL sign on west end, entrance steps/platform, projecting bay with own hipped roof and door beside it). 1907 Laramie, Hahn's Peak & Pacific depot, moved January 1975 several hundred feet to a two-acre site south of WY 130 and east of the tracks, now Nici Self Museum. One-story frame, shingle siding, hipped roof re-shingled in cedar, railroad-tie foundation, double-hung windows with protective bars, protruding bay window for viewing trains, three original entrances sealed, new door at former loading dock; painted white above and green below for many years (originally bright yellow with maroon trim).

## Match decision / footprintProblem evidence

**The supplied top match is the wrong building.** `wyoming-matches.json` records[82001828] point (-106.13761, 41.29681) falls inside unnamed footprint `f061d1a3-de2d-4977-b1d2-007c7de533fe` v1 (score 90.0, point-in-footprint), a 10.5x18.6 m north-south rectangle — incompatible with the long east-west depot in both nomination photos. The named "Centennial Depot" footprint `59ec2f61-0ce6-4c98-b3cd-d96c7a8cc0af` v2 (OpenStreetMap, 27.0x9.9 m E-W, 57.8 m east) matches the photo form and museum site and was used. footprintProblem is the single value `wrong-building`, recording the supplied match failure; identity of the reassigned footprint is firm by name + form. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: one-story block inside the footprint rectangle, hipped roof, south bay projection, north entrance platform. 2 Openings/features: north door/steps/railing and waiting-room windows, bay windows, door east of bay, south windows and loading-dock door, end windows, two chimneys. 3 Materials: dark-green lower walls with white upper (photo paint scheme), trim string course and frieze, CENTENNIAL sign board on west end, corner boards, eave brackets.

## Palette / heights

White clapboard above, dark green below, dark shingle hip. Heights photo-estimated: eave 3.4 m, hip ridge 6.3 m, chimneys 6.6 m (no Overture height on the footprint).

## Gaps / unmodelled

Exact bay side (modelled south, away from the north entrance platform in photo 1) and exact window counts on the south elevation are inferred from the two views; Interior ticket office/waiting room and museum exhibits out of scope (lettering and window bars added at stage 5). No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix round (2026-12-30, pending re-judge)

Judge HELD 3.30 fixes, hand-edited in `sculpt.py` behind `stage>=5`
(stages 1-3 regenerated byte-identical; `candidate.gltf` ==
`rounds/stage-5.gltf`, cmp-verified, sha256 above; FOOTPRINTS and
footprint-ring vertex-mean anchor unchanged): (1) CENTENNIAL sign now
carries green block lettering on the west-end board, legible in
`render-west.png`; (2) chimneys rebuilt as broader capped brick stacks
(roof material, green accent removed), hip ridge lowered to 5.95 m so
the stacks read above it as in both photos; (3) green lower band raised
1.15 -> 1.38 m (photographed lower third) and carried round the bay;
(4) south view rendered (`render-south.png`, plus SW `render.png`):
bay with hipped cap and door east of it check against photo 2 — bay
side remains **inferred** (modelled south, away from the north entrance
platform; neither photo caption fixes the bay compass side), south
window counts likewise inferred; (5) protective window bars added on
north/south/bay/west windows, north rhythm reset to photo 1 (narrow,
narrow, wide east of the door, dark board west of it). Status:
**PENDING RE-JUDGE**, publishable false. JUDGE.md untouched.

## Judge reviews

# Judge review — 82001828 Centennial Depot (stage 3)

Independent judge (did not sculpt this model), 2026-12-30. Very critical
pass against nomination Section 7/addendum and the 1982 photos (NPS cache
sheet viewed), README, sculpt.py and render.png (NW view). Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything rule:
HELD means below the bar and needing another fix round, not withheld.
Judge touched only this JUDGE.md; sculpt.py/README not edited.

## Scores (0-5)

| Massing | Openings | Features | Materials | Footprint | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.0 | 3.5 | 3.5 | **3.30** | **HELD** |

## Evidence / identity / footprintProblem

Evidence: 1907 one-story frame depot, shingle siding, hipped cedar-shingle
roof, railroad-tie foundation, double-hung windows with protective bars,
protruding bay window, sealed original entrances, new door at former
loading dock, white above / green below; photos show the long E-W block,
CENTENNIAL sign on the west end, entrance steps/platform, and the bay
with its own hipped roof and a door beside it.

Identity: FIRM after reassignment. footprintProblem = `wrong-building`
for the supplied match: the NRHP point falls in unnamed N-S footprint
f061d1a3 (10.5x18.6 m), incompatible with the photographed long E-W depot.
The modelled named "Centennial Depot" footprint 59ec2f61 (27.0x9.9 m E-W,
57.8 m east) matches name, form and museum site; the reassignment is
correct and is not an identity doubt. Anchor is the footprint ring
vertex-mean, never the NRHP point (verified flag still false).

Candidate verification: candidate.gltf == rounds/stage-3.gltf,
byte-identical (cmp clean), sha256
f6fb86f7772a3c0329d7c0145155b372086bb4610ad839e661714f2c397b6d8a.
Model span 27.5 x 13.5 m, height 6.6 m.

## Largest remaining discrepancy

The depot reads correctly as a long hipped block, but its identity
features are weak at render distance: the CENTENNIAL sign is a blank
board with no lettering, the two chimneys are tiny dark-green stubs
instead of the brick stacks visible in both photos, and the projecting
bay (modelled south, inferred — not visible in the NW render) cannot be
checked against photo 2 from the supplied view. The green lower band
also sits lower than the photographed dark lower third.

## Regression / detail check

Stage 3 adds the green/white split, string course, frieze, sign board,
corner boards and eave brackets over stage 2 openings; no geometry
regression seen. Windows stay regular rectangles. Bay and platform
project beyond the footprint outline (bay to y=-5.7, platform to y=+6.1
vs outline +/-5.25), which is why footprint fit is 3.5, not higher,
despite the correct reassigned footprint. South window counts and bay
side remain inferred, as the README honestly labels.

## Specific fixes for next round

1. Make the west-end CENTENNIAL sign legible (lettering or at minimum a
   contrasting sign panel at photo height/proportion).
2. Chimneys: brick material, taller/broader stacks at photo positions;
   remove the green accent material from them.
3. Raise the green lower band toward the photographed lower-third split.
4. Render a south view matching photo 2 so the bay, its hipped cap and
   the door east of it can be judged; confirm bay side against evidence
   or keep it labelled inferred.
5. Add protective window bars or explicitly keep them as a documented
   omission; check north window rhythm against photo 1.

## Re-judge stage 5 — 2026-12-31

Independent re-judge (did not sculpt). Audit first: `candidate.gltf` ==
`rounds/stage-5.gltf`, byte-identical (md5
ddd536eacbfda8e62c22ea4d8c7dc19e; sha256
9604e3f3d0db07adf65539a40b0fe37dbdd1c965bf39ef7d9e0b4186d350dbda,
matching README). Fix present in code and renders (west/south views
supplied); span unchanged 27.5 x 13.5 m, height 6.6 m. Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule: HELD means below the bar and needing another fix round, not
withheld. Judge touched only this JUDGE.md.

| Massing | Openings | Features | Materials | Footprint | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 3.5 | **3.50** | **PASS** |

Evidence / identity: 1907 one-story frame depot, hipped cedar-shingle
roof, shingle siding white above / green below, protruding bay with
own hipped cap and door beside it, double-hung windows with protective
bars, CENTENNIAL sign on west end, entrance platform/steps, two
chimneys. Identity FIRM after reassignment to named "Centennial Depot"
footprint 59ec2f61 (27.0x9.9 m E-W). footprintProblem is the single
allowed value `wrong-building`, recording only the supplied point-in
match (unnamed N-S footprint f061d1a3, 10.5x18.6 m, incompatible with
the photographed long E-W depot); it is not an identity doubt about
the modelled footprint. Anchor is the footprint-ring vertex-mean,
never the NRHP point.

Stage-5 check: CENTENNIAL lettering is now legible green block type on
the west end (`render-west.png`); green band raised to the photographed
lower third and carried round the bay; south view confirms bay, hipped
cap and door east of it; protective bars and reset north rhythm are in
code (bars read as mullion-weight lines at render distance).

Largest remaining discrepancy: the two chimneys, though broader and
capped and now reading above the lowered 5.95 m ridge, are still dark
roof-material stacks rather than the brick stacks in the photos, and
the broad hip still makes the walls read squat. Bay side (modelled
south) and south window counts remain inferred, honestly labelled —
neither photo caption fixes the bay compass side.

Regression check: no regression against stage 3 — span/height and
footprint/anchor unchanged, sign/bars/band added without disturbing
massing or openings; windows remain regular rectangles, no
over-complication. Bay/platform still project past the footprint
outline, holding footprint fit at 3.5.
