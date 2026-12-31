---
nrhp_ref: '73001938'
name: Pahaska Tepee
state: wyoming
county: Park
city: Cody
address: 2 mi. E of E entrance to Yellowstone National Park on U.S. 14
gers_id: ad28592e-47ed-4a23-9877-8f6dd71f9b98
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; documented T-plan length compressed by rectangle footprint
footprint_problem: wrong-shape
footprint_evidence: nearest candidate a17fe2de (12.4 m, 78 m2) is a small cabin and
  named 'Pahaska Tepee Lodge' 7af0bd80 (95 m west, 684 m2) is the modern central lodge;
  candidate ad28592e (34.5 m, 317 m2, 18.1x18.5 m) centroid (-109.96300, 44.50284)
  matches published NRHP coordinates 44.502847,-109.962997 for the original lodge,
  but its rectangle fills the documented T-plan notches and compresses the 83.5 ft
  (25.5 m) length
lon: -109.9629976
lat: 44.5028414
eave_height_m: 6.0
total_height_m: 9.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001938
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; documented T-plan length compressed by rectangle footprint
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.9629976
  lat: 44.5028414
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000500000096c6d402a07d5bc0c92a5bda5f4046407d19d69ea37d5bc08e40bcae5f4046409a498a7ea37d5bc061e86c5c5a4046407f56f4e29f7d5bc09cd20b885a40464096c6d402a07d5bc0c92a5bda5f404640
  bbox:
  - -109.9631116
  - 44.5027576
  - -109.9628837
  - 44.5029252
publishable: false
---

# 73001938 - Pahaska Tepee

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 c071ac36d2728736e359f5eab955924e6fd509a0f48a36cef8b790806fd02715; `rounds/stage-1..3.gltf` preserved unchanged). Rendered with `pipeline/manual/render_fit.py` (`render.png` ENE az -22 elev 14; `render-2.png` rear/side az 157) and visually compared with the nomination east-front and side/rear photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, PENDING-REJUDGE** (stage-3 judge mean 3.00), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1972 side/rear view with external stair to an upper door and stone chimney, east front through trees, Elwell painting of the east front looking west). Original 1901-05 hunting lodge: two-story log structure 83.5x60 ft overall including porch, peak 29 ft, fronting east; middle of the front protrudes 30 ft beyond the front wall line at either end over a 43.5 ft length (T plan), one-story ends, dining hall the full length at the back, massive native-stone fireplace/chimney, wrap porch, corrugated-metal gable roofs, log walls, triple upper window in the east gable. The nomination stresses the original lodge is only one building in a large modern resort complex (modern central dining/gift building, 52 cabin units, dormitory/clubhouse, warehouse/laundry, manager's apartments/office, barns/corrals).

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[73001938] nearest candidate a17fe2de-946f-4112-80b0-0ee6f643857a (12.4 m, 78.0 m2, 9.6x8.5 m) is a small cabin, far under the documented 83.5x60 ft lodge. The named candidate 7af0bd80-3358-4104-9671-475ad7700200 "Pahaska Tepee Lodge" (95.1 m west, 684.2 m2, 32.8x35.5 m) is oversize against the documented plan and is the modern central lodge building, not the original. Candidate ad28592e-47ed-4a23-9877-8f6dd71f9b98 v2 (34.5 m, 317.4 m2, 18.1x18.5 m, OpenStreetMap + Microsoft ML Buildings, height 3.58 m) has centroid (-109.962998, 44.502841), matching the published NRHP coordinates 44.502847,-109.962997 for the original lodge, and its area is close to the T-plan area. Identity is firm by coordinates/area, but the rectangle fills the T notches and compresses the documented 25.5 m length to 18.5 m, hence footprintProblem: `wrong-shape` (single value). Stage 3 sculpted the T fitted inside the outline, length compressed; stage 5 supersedes that with the documented-length T centred on the anchor, extending beyond the outline (see Stage 5 section). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: two-story centre with east-facing gable, one-story north/south ends, front and end porch decks with shed porch roofs. 2 Openings/features: centre door, flanking and upper windows, triple gable window, end doors/windows, north/south two-floor windows, south upper door with external stair treads and rail, back dining-hall windows/rear door, porch log columns/rails/steps, massive stone chimney. 3 Materials: log-end corner stacks, eave trim, stone foundation bands, porch beam, gable sill band. Render (ENE) viewed and iterated once (end door/window orientation, chimney cap): T-plan protrusion, gable, porch and chimney read against the nomination photos; clapboard texture carries the log-course colour.

## Palette / heights

Brown log walls (clapboard texture for log courses), grey corrugated-metal roofs, light stone/trim, dark sash. Heights documented/photo: centre eave 6.0 m, peak 8.84 m (29 ft), stone chimney 9.72 m (stage 5); ends eave 3.3 m (Overture height 3.58 m reads as end/eave height).

## Stage 5 fix round (pending-rejudge)

Judge stage 3: mean 3.00 HELD (3.0/3.5/3.0/3.0, footprint fit 2.5);
largest discrepancy = ~27% length compression inside the near-square
rectangle. Fix per judge option: modelled at DOCUMENTED dimensions
centred on the anchor, flagged as exceeding the outline —
83.5 ft (25.45 m) overall length, centre protruding 30 ft (9.14 m)
beyond the end front line over 43.5 ft (13.26 m), 60 ft (18.29 m) wide
including porch, peak 29 ft (8.84 m); one-story ends now extend ~3.4 m
beyond the 18.5 m outline at each end (model bbox y ±13.1 m with roof
overhang vs outline ±9.3 m), T notches left empty, footprintProblem
stays `wrong-shape` (single value). Back dining-hall windows spread the
full length. Massive shouldered native-stone chimney at the documented
fireplace position (30 ft inside the front door): 3.2 m broad stone base,
shouldered upper, cap + flue to 9.72 m, clearly above the ridge, stone
courses. Strong horizontal log courses (proud bands every 0.44 m) on
centre + ends, corner log-end stacks at end corners, porch roofs
lightened (pale trim) and relieved. Renders viewed ENE + rear: long
low-ended lodge proportion, T protrusion with triple gable window, log
coursing and broad chimney cap read; rear view shows full-length dining
hall, external stair and south upper door.

## Gaps / unmodelled complex members

Modern resort complex unmodelled: central dining/gift building (the named 7af0bd80 footprint), 52 cabin units, dormitory, warehouse, office, barns/corrals. Main caveat is now the opposite of stage 3: documented-length model extends beyond the matched rectangle — honest against the nomination, flagged wrong-shape, and will overhang the footprint on the map until a true T outline exists in Overture. Interior (stone fireplace, Buffalo Bill suite) out of scope. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge review — 73001938 Pahaska Tepee

Independent judge: a separate agent who did not sculpt this model.
Judged critically against the nomination evidence recorded in README.md
(Section 7 + photos, NPS links therein), sculpt.py, and render.png
(ENE view).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing another fix
round, not withheld from shipping.
Verified: candidate.gltf == rounds/stage-3.gltf (cmp identical,
md5 fa93cc38a108c7551cfa57a13f4ef031).

## Evidence / identity

Evidence: original 1901–05 two-story log hunting lodge, 83.5x60 ft
overall including porch, peak 29 ft, fronting east; centre protrudes
30 ft beyond the end wall lines over a 43.5 ft length (T plan),
one-story ends, dining hall full length at back, massive native-stone
fireplace/chimney, wrap porch, corrugated-metal gable roofs, triple
upper window in the east gable. The original lodge is one building in a
large modern resort complex, which is correctly unmodelled.

Identity: FIRM by coordinates/area — candidate
ad28592e-47ed-4a23-9877-8f6dd71f9b98 (317 m2) centroid matches the
published NRHP coordinates 44.502847,-109.962997; the nearest candidate
is a small cabin and the named "Pahaska Tepee Lodge" footprint 95 m west
is the modern central lodge, correctly rejected. Anchor is the footprint
ring vertex-mean, unverified.

footprintProblem: `wrong-shape` (single value) — the 18.1x18.5 m
rectangle fills the documented T-plan notches and compresses the
83.5 ft (25.5 m) length to ~18.5 m. The documented T plan is sculpted
fitted inside the outline at compressed length.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.00** |

**Verdict: HELD** (mean < 3.5 and footprint fit < 3; ships anyway under
ship-everything, with this verdict recorded honestly).

The T protrusion, east gable with triple window, wrap porch with log
columns/rails, and one-story ends all read in the render. But the
~27% length compression makes the centre block dominate: it reads as a
compact two-story house with porch wings, not the long, low-ended
83.5 ft lodge of the nomination. The "massive" stone chimney renders as
a small pale box with a slab cap, barely above the ridge; log walls are
a flat dark brown with little course reading; the porch shed roof is
oversize and heavy against the front.

## Largest remaining discrepancy

Proportion/footprint shape: fitting the T inside a near-square
18.1x18.5 m rectangle that fills the T notches compresses the
documented 25.5 m length, squeezes the one-story ends, and leaves the
rectangle's notch corners empty — so neither the building's documented
proportions nor its footprint outline are faithfully represented. This
is a footprint-shape defect, not a detailing one, and it drives both
the massing and footprint-fit scores.

## Specific fixes for next round

1. Footprint: check the latest Overture release for a true T outline;
   if none, document the compression explicitly in the index and
   consider modelling at documented 83.5 ft length centred on the
   anchor (flagged as exceeding the outline) rather than silently
   compressing — do not fill the notches with building.
2. Rebalance massing within whatever outline is adopted: lengthen the
   one-story ends relative to the centre and lower their visual weight
   so the long-lodge proportion reads.
3. Chimney: make it massive native stone — broader, shouldered, stone
   tone/texture distinct from trim, clearly rising above the ridge.
4. Log material: stronger horizontal log-course reading and corner
   stacks; lighten/relieve the porch shed roof so the front wall and
   openings read behind it.
5. Re-render ENE plus a side/rear view to judge the external stair,
   upper south door, and back dining-hall windows, which this render
   cannot verify.

Judge did not edit sculpt.py or README.md; only this JUDGE.md was created.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Verified `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`c071ac36d2728736e359f5eab955924e6fd509a0f48a36cef8b790806fd02715`).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD still ships, recorded honestly.

Evidence actually read/seen: README.md and sculpt.py (header, stage-5
extras), nomination text extract and photos in the Wyoming NPS cache
(side/rear view with external stair and stone chimney, east front
through trees), and both renders viewed (`render.png` ENE,
`render-2.png` rear/side, plus crops). Nomination: 1901–05 two-story
log lodge, 83.5x60 ft overall including porch, peak 29 ft, fronting
east; centre protrudes 30 ft beyond the end wall lines over 43.5 ft
(T plan), one-story ends, dining hall full length at back, massive
native-stone fireplace/chimney, wrap porch, corrugated-metal gable
roofs, triple upper window in the east gable; the original lodge is one
building in a large modern resort complex, correctly unmodelled.

Identity: FIRM by coordinates/area — candidate
`ad28592e-47ed-4a23-9877-8f6dd71f9b98` centroid matches the published
NRHP coordinates; the nearest candidate is a small cabin and the named
"Pahaska Tepee Lodge" footprint 95 m west is the modern central lodge,
correctly rejected. Anchor is the footprint ring vertex-mean,
unverified.

footprintProblem: `wrong-shape` (single value) — the 18.1x18.5 m
rectangle still fills the documented T-plan notches and is ~7 m short
of the documented 83.5 ft (25.5 m) length. Stage 5 models the
documented-length T centred on the anchor, extending ~3.4 m beyond the
outline at each end with notches left empty: honest against the
nomination, but it overhangs the footprint it is matched to, so it is
not passed on appearance alone.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.20** |

**Verdict: HELD** (mean < 3.5 and footprint fit < 3; ships anyway under
ship-everything). The long, low-ended lodge proportion now reads in
both renders: two-story centre with east gable and triple window, T
protrusion, wrap porch with log columns/rails, one-story ends, and a
full-length rear dining-hall wall with spread windows, external stair
and south upper door. Strong horizontal log courses and corner stacks
carry the material. Deductions: the "massive" stone chimney still reads
in both renders as a small pale slab-capped box barely above the ridge
(its broad base is hidden in the roof), and the lightened porch shed
roof is now an oversize cream plane, heavier and paler than the
corrugated-metal roofs it should match.

### Largest remaining discrepancy

Footprint shape, now inverted from stage 3: instead of a compressed T
inside a near-square rectangle, the documented 25.5 m T overhangs the
18.5 m outline at both ends while the rectangle's notch corners stay
empty. That is the more honest modelling choice and is flagged
`wrong-shape`, but on the map the model does not root in its footprint
until a true T outline exists in Overture; the pale chimney cap is the
largest purely visual shortfall.

Regression check vs stage 3 (3.0/3.5/3.0/3.0/2.5, mean 3.00): massing
3.0 -> 3.5 (documented length/proportions restored), materials
3.0 -> 3.5 (log coursing), openings and features unchanged (chimney
and porch-roof criticisms only partly answered), footprint fit
unchanged at 2.5 (compression traded for overhang). No regression in
gable, porch rhythm, stair or rear openings; mean 3.00 -> 3.20, verdict
remains HELD.
