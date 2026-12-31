---
nrhp_ref: '80004052'
name: Odd Fellows Hall
state: wyoming
county: Sheridan
city: Big Horn
address: Jackson St.
gers_id: ce7c4526-8535-409c-b287-7044a1ea939e
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; reassigned merged outline, identity not certain; east neighbour
  modelled with invented form from outline only
lon: -106.9912420875
lat: 44.680193675
eave_height_m: 6.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004052
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; reassigned merged outline, identity not certain; east neighbour
    modelled with invented form from outline only
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.9912420875
  lat: 44.680193675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000006156838b70bf5ac00f14d3e01157464007616ef772bf5ac0bb1578dd11574640dde1c0f572bf5ac0e744717d0e5746406dbf21f96fbf5ac03a43cc800e574640027ff8f96fbf5ac0e6e214c20f574640b0b4e78d6ebf5ac01062c2c30f574640d933958f6ebf5ac086e81038125746402cb6ee8b70bf5ac05c696336125746406156838b70bf5ac00f14d3e011574640
  bbox:
  - -106.991392
  - 44.6801297
  - -106.9911227
  - 44.6802435
publishable: false
---

# 80004052 - Odd Fellows Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix
round); candidate hash equals stage 5.
Rendered with `pipeline/render_gltf_png.py` (`render.png`, fixed isometric
view) and compared with the nomination photos. No generic generator, no
photo textures. Index/county README are the coordinator's; not touched
here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**. Nomination PDFs cache-first from NPS
pdfhost (fetched sequentially 2026-12-30, no 429); Mapillary not needed.

## Evidence (Section 7 read; 1980 photos viewed)

- 1894 two-storey white frame clapboard false-front hall, 20 x 46 ft
  (original 20 x 30 ft + 1901 east extension 16 ft), front west to
  Johnson/Main St, three interlocking rings at the false-front top, two
  6-over-6 upper front windows, south door + nine 6-over-6 windows, two
  east-end windows (one per floor), brick chimneys north and south,
  wood-shingle gable roof, strengthening-rod bolt squares on the second
  floor, rock/concrete foundation. Johnson Street district addendum:
  one-storey shed addition north, two-storey shed-roofed porch south
  (added 1980, after the nomination photos).

## Match decision / footprintProblem evidence

Point-in-footprint candidate `2153c793` (70.5 m2, 13.5 x 5.4 m, close to
46 x 20 ft) **rejected**: it sits isolated ~78 m south of the Johnson
Street district building cluster. **Reassigned** to named candidate
`ce7c4526` "Odd Fellows Hall" (225.8 m2) within that cluster: exact name
+ district position convergence. FootprintProblem: merged outline - the
west block is 14.6 m EW (= 46 ft hall length) and 11.5 m NS (20 ft hall +
north shed + south porch), while the east block (to x +9.6 m local) is a
merged neighbour and is left **unmodelled**; anchor unverified.
Coordinator: record reassignment + merged-east-block evidence in index
`footprintProblem`. Identity confidence moderate-high, not certain.

## Stages

1. Massing: hall body, false front, gable roof, north shed, south porch.
2. Openings/features: front windows + three rings (discs), south/north/
   east windows, door, twin brick chimneys.
3. Materials/refinement: cornice/foundation bands, porch rails, rod-bolt
   squares, chimney caps. Candidate = stage 3.

## Palette / heights

White clapboard, grey-brown wood-shingle roof, brick chimneys.
Eave 6.4 m, ridge 8.0 m, false front 8.2 m, chimneys 8.68 m.

## Gaps

- East merged neighbour form/height estimated from outline only; identity
  confidence moderate-high, not certain. South porch form from district
  addendum text only (post-1980, not in 1980 photos).
- Interior hall/stair not modelled.

## Judge reviews

# 80004052 Odd Fellows Hall — Stage 3 Judge Review

Independent judge note: I am not the sculptor. This is an independent critical
judge pass on the stage-3 candidate only; no geometry was changed.
`candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf`
(md5 1afc0a5b5836842f7b1603166f83502e for both).

## Evidence summary

Cached nomination Section 7 and 1980 photos were read/viewed, plus the
Johnson Street district addendum noted in the README: 1894 two-storey white
frame clapboard false-front hall, 20 x 46 ft (original 20 x 30 ft plus 1901
east extension of 16 ft), front west to Johnson/Main St, three interlocking
rings at the false-front top, two 6-over-6 upper front windows, south door
plus nine 6-over-6 windows, two east-end windows (one per floor), brick
chimneys north and south, wood-shingle gable roof, strengthening-rod bolt
squares on the second floor, rock/concrete foundation; later one-storey shed
addition north and two-storey shed-roofed porch south (added 1980, after the
nomination photos). README, render.png and sculpt.py were checked; triangular
shards on walls are triangulation/render artifacts, but the red porch deck,
oversize chimneys and obscured south elevation are real geometry/materials.

Identity flag: reassigned
FootprintProblem recommendation: one-of-several

The point-in-footprint candidate was rejected as an isolated building outside
the district cluster and the model was reassigned to the named 225.8 m2
outline in that cluster. That outline merges the hall's west block with an
east block left unmodelled as a merged neighbour, identity confidence is
moderate-high rather than certain, and the anchor is unverified. A reassigned
identity on a merged, partially unmodelled footprint must not be passed on
the hall component's appearance.

## Scores

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 2.0 |
| Mean | 2.50 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.50 is below 3.5, Massing/Features/Materials
are below 3, and Footprint 2.0 is below the required footprint >= 3. Ship
everything with this quality noted; do not withhold the model.

## Largest discrepancy

Footprint/identity: the model occupies only the west portion of a merged
outline while the east block — a substantial part of the footprint the map
will draw — is left unmodelled, on a reassigned match whose own README calls
identity not certain. On the map this will read as a hall floating in a larger
building footprint, which is precisely what the footprint gate must hold.

## Other discrepancies

- The later south two-storey porch, taken from addendum text only, dominates
  the model: a brick-red deck slab (wrong material — it reads as a red roof/
  floor plane) under an oversize dark shed roof on thin columns, obscuring
  the documented south door and nine 6-over-6 windows that are the hall's
  principal side elevation in the 1980 photos.
- Chimneys are huge square brick-red stacks; the photos show tall, comparatively
  slender dark exterior stacks on the north and south sides. Their caps and
  accent colour exaggerate them further.
- The west false front — the defining face — is barely legible in the render:
  the three interlocking rings are three small discs, not interlocking rings,
  and the two upper 6-over-6 windows lack sash division.
- North shed addition and rod-bolt squares are present in code but token-sized;
  white clapboard is right, while the red deck/chimney accent palette is not
  supported by the white hall with wood-shingle roof in the evidence.
- Hall body dimensions (about 14 x 6.1 m) correctly follow 46 x 20 ft, but
  that correctness is inside an outline nearly three times the hall's area.

## Fixes

1. Settle identity/footprint first: verify the named outline against the
   Johnson Street district cluster and latest Overture; either rematch to a
   hall-only footprint or explicitly model/label the east merged neighbour as
   a separate volume so the footprint is accounted for. Until then keep
   footprintProblem `one-of-several`, anchor unverified, and held status.
2. Rebuild the south porch from evidence with wood/white materials (no red
   deck), a shallower shed roof, and posts/rails that leave the south door
   and nine windows visible; label its post-1980 date in the README.
3. Slim the north/south chimneys to the photographed stack proportions and
   darken them to the photographed tone.
4. Model the three rings as interlocking ring geometry on the false front and
   add 6-over-6 sash division to front/south/east windows.
5. Re-judge independently after the footprint fix; component fixes alone
   cannot pass this model.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer); no geometry changed.
Verified `candidate.gltf` byte-identical to `rounds/stage-5.gltf`
(md5 8dc717f895b07fff4d4c67838e391b08). Checked README/JUDGE/render.png/
sculpt.py against cached nomination text, 1980 photos and the district
addendum noted in the README.

Identity flag: reassigned
footprintProblem: one-of-several

The reassignment to the named 225.8 m2 merged outline in the district
cluster is unchanged, identity confidence remains moderate-high not
certain, and the anchor is unverified. Modelling the east merged neighbour
as a separate low volume accounts for the footprint area but invents its
form, height, roof and windows from the outline only. A reassigned, merged
case must not pass on the hall component's appearance.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.80 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.80 < 3.5 and Footprint 2.0 < 3, although
no other category is now below 3. Ship with quality noted; do not withhold.

## Largest remaining discrepancy

Footprint/identity, unchanged in kind from stage 3: a reassigned hall inside
a merged outline whose east block is now an invented white neighbour volume
with a flat dark shed roof and guessed windows. The map will draw that
neighbour as if evidenced, while the hall's own identity on this outline
remains not certain.

Improved/regressed vs stage 3 (mean 2.50 -> 2.80): improved, with one new
risk (invented neighbour detail). Per-fix: (1) east neighbour modelled as a
separate volume so the footprint is accounted for — partly done, but form
estimated from outline only and not labelled in the geometry itself;
identity/footprint not settled; (2) south porch rebuilt wood/white with
cream deck (red deck gone), shallower shed roof, upper rail only — partly
done, the large dark porch roof on thin columns still dominates and obscures
the south door and nine 6-over-6 windows, and its post-1980 date is only in
README text; (3) chimneys slimmed to slender dark exterior stacks — done,
close to the 1980 photos; (4) three rings modelled as interlocking ring
geometry (14-segment loops) and 6-over-6 sash bars added front/south — done
in code, rings still tiny and barely legible on the false front; (5)
independent re-judge — this section.

Regression/detail check: south/front/east opening rhythm remains regular, no
irregular overlapping windows; sash bars are regular. Detail pass: false
front, rings, rod-bolt squares and north shed remain token-sized, white
clapboard/wood-shingle palette is now correct, and the neighbour's windows/
roof are unevidenced complexity that must not be read as surveyed detail.

Next fixes if HELD: (1) settle identity/footprint against the Johnson
Street district cluster and latest Overture — rematch to a hall-only
footprint or evidence/label the east neighbour's actual form, keeping
one-of-several + unverified anchor until then; (2) lighten/shrink the south
porch roof so the documented south elevation reads; (3) enlarge rings to
photographed scale/position on the false front; then re-judge.
