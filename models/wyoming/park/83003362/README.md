---
nrhp_ref: '83003362'
name: Norris Museum/Norris Comfort Station
state: wyoming
county: Park
city: Yellowstone National Park
address: Grand Loop Rd.
gers_id: 473b17cc-ab38-4231-869c-d6055b9737a9
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; comfort-station identity positional/provisional beside exact-name
  museum footprint
footprint_problem: unsure-match
lon: -110.703607
lat: 44.7265223
eave_height_m: 3.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003362
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; comfort-station identity positional/provisional beside exact-name
    museum footprint
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.703607
  lat: 44.7265223
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000c000000ad52d55f0aad5bc07702507b005d4640ad52d55f0aad5bc089e30a39005d46407ece38680aad5bc0c08c73e5fd5c46407254c95b09ad5bc084d0e6ddfd5c46405a12fb5f09ad5bc05b6bde27fd5c464032b32a1d07ad5bc0ba731717fd5c46404af5f81807ad5bc03ddc69c6fd5c46407be1293f04ad5bc0b42671b1fd5c4640aa65c63604ad5bc0d7c8096eff5c4640eaecbf2907ad5bc0f43dd983ff5c4640022f8e2507ad5bc02f0ed363005d4640ad52d55f0aad5bc07702507b005d4640
  bbox:
  - -110.7037602
  - 44.7264737
  - -110.7033822
  - 44.7265772
publishable: false
gers_ids:
- 473b17cc-ab38-4231-869c-d6055b9737a9
- 204ca731-0dec-4748-baa9-179c3e3ca43a
---

# 83003362 - Norris Museum/Norris Comfort Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5,
sha256 abd4f1770f1613b9e54a847e6736f951b1c802b35f1632885c948f421d987f18;
`rounds/stage-1..3.gltf` preserved unchanged). Rendered with
`pipeline/manual/render_fit.py` (`render.png`, SE museum + comfort station,
az 45 elev 14; `render-zoom.png` closer crop of the same render) and
visually compared with the nomination photos; texture carries the wall
colour (no near-white texture wash). No generic generator, no photo
textures, no Mapillary, no Overpass. Index/county README/JUDGE are the
coordinator's; not touched. Status: **HELD, PENDING-REJUDGE** (stage-3
judge mean 3.20), publishable false. Nomination Text+Photos from the
shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Museum 1929, Herbert Maier: about 94 x 20 ft E-W, 22 ft wide x 20 ft tall central foyer/breezeway framing the geyser-basin view, jerkinhead foyer roof, hip wing roofs with exposed log rafters, buttressed rubblestone foundation extending 1/3 up the wall, sill logs, frame walls with wood-shingle siding, wood casement/plate glass, west-end door with curved wrought-iron hinges, north masonry view platform and raised terrace. Comfort station c.1930s: 382 sq ft, one-story two-room horizontal-log building, rubblestone foundation, gable cedar-shingle roof with extended log rafters. Five 1981 photos viewed: south breezeway entrance, west end, back breezeway truss, comfort station.

## Match decision / footprintProblem evidence

All match candidates score 0 because the NRHP point (-110.706543, 44.726130) sits 225-262 m from the buildings. Searching the local Overture extract overture-wy-00039.json at the Norris Geyser Basin / Grand Loop Road position gives exact-name 'Norris Geyser Basin Museum' 473b17cc-ab38-4231-869c-d6055b9737a9 v1 (247.9 m2, 29.8 m E-W = documented 94 ft) plus small rotated footprint 204ca731-0dec-4748-baa9-179c3e3ca43a v1 (51.0 m2) about 38 m SE, consistent with the comfort station's verbal-boundary position SE of the museum and 382 sq ft allowing overhang. Both modelled; comfort identity inferred by position/size, not name. Stage-5 confirmation check: HABS lists "Norris Museum, Restrooms, Northwest of Steamboat Geyser & southeast of Museum" and NPS/Wikipedia describe the nearby comfort station (now bookstore) included in the nomination — position corroborated, but no citable source names this specific footprint, so it stays provisional. footprintProblem: `unsure-match` (single value; museum exact-name firm, comfort station provisional). Anchor is the footprint ring vertex-mean, unverified; never
the NRHP point.

## Stages

1 Massing: west/east hip-roof museum wings, tall central foyer with jerkinhead-like hip, rotated log comfort station with gable roof SE. 2 Openings/features: dark breezeway openings north/south, stone buttresses with log outlooker ends, wing casements, west-end door, north terrace/south slab, comfort doors/windows. 3 Materials: rubblestone foundation bands, sill-log and eave bands, exposed rafter tails, comfort log courses; texture carries the brown shingle/log colour.

## Palette / heights

Brown wood shingles/logs, dark shingle roofs, rubblestone foundation/buttresses, dark glazing. Wing eave 3.4 m photo-estimated, foyer ridge 6.1 m = documented 20 ft.

## Stage 5 fix round (pending-rejudge)

Judge stage 3: mean 3.20 HELD (massing 3.5 / openings 3.0 / features 3.0 /
materials 3.5 / footprint fit 3.0); largest discrepancy = provisional
comfort station at full 51 m2 under a too-certain label, jerkinhead/truss
simplified away. Fixes: (1) footprintProblem corrected to `unsure-match`
(single value) with provisional identity in held reason; comfort walls
shrunk to documented 382 sq ft (35.5 m2, scale 0.84 about centroid)
inside the 51.0 m2 outline, roof keeping the outline as overhang;
extended log rafter tails past both long eaves, ridge purlin ends, proud
log courses + corner stacks. (2) True jerkinhead foyer roof: E/W slopes
to a shortened N-S ridge, truncated vertical gablets, clip planes.
(3) Breezeway log trusses S+N outboard of the gablets (tie beam, top
chords, king + queen posts, diagonal braces, log posts framing the open
view slot — not glazed shut), purlin log ends, foyer/wing rafter tails
denser and larger, west-end curved wrought-iron strap hinges. Foyer stays
centred on the footprint's north bump/south step at documented 22 ft
width; wing asymmetry (8.6 m W / 14.4 m E) is the footprint's own, total
29.8 m = documented 94 ft, not re-centred against the outline.
Render viewed (SE + zoom crop): jerkinhead gablet + truss read over the
dark breezeway slot, comfort station reads as a smaller log building
under an overhanging gable with rafter tails.

## Gaps

Comfort-station identity remains positional inference (corroborated SE
position, unnamed footprint) — hence HELD/unsure-match until a citable
source confirms it; terrace retaining detail simplified; render frames
both buildings so the museum reads small (zoom crop supplied). No
Mapillary needed.

## Judge reviews

# JUDGE — 83003362 Norris Museum/Norris Comfort Station

Independent judge (did not sculpt this model), stage 3, very critical pass.
Evidence checked: README nomination Section 7 summary + five 1981 photo
descriptions, `sculpt.py`, `render.png` (SE, both buildings). No Overpass
used. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar / iterate and ship honestly
labelled, not withheld. A provisional identity is not passed.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`, sha256
`84057246603d90a81d62712d3ce2b2742f65e419fcf315006b26eddb1b8380fb`,
matching README.

## Evidence

Museum 1929, Herbert Maier: about 94 x 20 ft E-W, 22 ft wide x 20 ft tall
central foyer/breezeway framing the geyser-basin view, jerkinhead foyer
roof, hip wing roofs with exposed log rafters, buttressed rubblestone
foundation extending 1/3 up the wall, sill logs, wood-shingle siding, wood
casement/plate glass, west-end door with curved wrought-iron hinges,
north masonry view platform/terrace. Comfort station c.1930s: 382 sq ft,
one-story two-room horizontal-log, rubblestone foundation, gable
cedar-shingle roof with extended log rafters.

## Identity / footprintProblem

Split identity. Museum: STRONG — exact-name 'Norris Geyser Basin Museum'
GERS `473b17cc-ab38-4231-869c-d6055b9737a9` v1, 29.8 m E-W matching the
documented 94 ft (NRHP point 225-262 m off, correctly not used as anchor;
anchor is the footprint ring vertex-mean, unverified). Comfort station:
PROVISIONAL/positional only — small rotated footprint
`204ca731-0dec-4748-baa9-179c3e3ca43a` v1 (51.0 m2) ~38 m SE, inferred
from verbal-boundary position and size, not name-confirmed, and 51 m2 is
well over the documented 382 sq ft (~35.5 m2) even allowing overhang.
Recorded `footprintProblem: none` therefore understates the case: it is
fair for the museum outline but hides the comfort station's provisional
identity. A provisional component cannot pass.

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

**Verdict: HELD** (mean < 3.5; provisional comfort-station identity).

Museum massing is recognisable — long hip-roof wings, taller central
breezeway with dark N/S openings, pale rubblestone buttresses/foundation,
north terrace — but in the render it reads small and flattened: foyer is
off-centre between unequal wings (8.6 m west vs 14.4 m east), its
jerkinhead roof is approximated as a plain hip, breezeway is a featureless
dark rectangle (no log truss), casements are generic, and rafter tails/
sill logs are illegible at this framing. The comfort station, modelled
full-footprint in the foreground, reads as a plain gabled log box with
generic door/window and no extended rafters.

## Largest remaining discrepancy

The comfort station is an unnamed, positionally inferred footprint
modelled at 51 m2 against a documented 382 sq ft, presented under
`footprintProblem: none` — the pair's weakest-evidence half is labelled
as its most certain, and it dominates the render while the Maier museum's
defining jerkinhead foyer/breezeway truss is simplified away.

## Specific fixes for next round

1. Confirm or refute the comfort-station footprint from a citable source
   (NPS/Yellowstone records, current imagery with attribution); if it
   stands, shrink walls toward 382 sq ft within the outline and record
   the provisional identity in `footprintProblem`/held reason instead of
   `none`.
2. Give the foyer a true jerkinhead profile, centre it per the documented
   plan or evidence the wing asymmetry, and model the breezeway log truss
   / plate-glass rhythm so the entrance reads as a framed view, not a
   dark slot.
3. Add extended log rafters to the comfort station and west-end curved-
   hinge door detail; re-render closer on the museum for judging.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Verified `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`abd4f1770f1613b9e54a847e6736f951b1c802b35f1632885c948f421d987f18`).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD still ships, recorded honestly. A provisional
identity is not passed on appearance alone.

Evidence actually read/seen: README.md and sculpt.py (header, stage-5
extras), nomination text extract and 1981 photos in the Wyoming NPS
cache (south breezeway entrance, entrance truss view, west end), and
both renders viewed (`render.png` SE, `render-zoom.png`). Nomination:
museum 1929, Herbert Maier, about 94x20 ft E-W, 22 ft wide x 20 ft tall
central foyer/breezeway framing the geyser-basin view, jerkinhead foyer
roof, hip wing roofs with exposed log rafters, buttressed rubblestone
foundation extending 1/3 up the wall, sill logs, wood-shingle siding,
wood casement/plate glass, west-end door with curved wrought-iron
hinges, north masonry view platform/terrace; comfort station c.1930s,
382 sq ft, one-story two-room horizontal-log, rubblestone foundation,
gable cedar-shingle roof with extended log rafters.

Identity: SPLIT. Museum STRONG — exact-name "Norris Geyser Basin
Museum" `473b17cc-ab38-4231-869c-d6055b9737a9`, 29.8 m E-W matching the
documented 94 ft (NRHP point 225–262 m off, correctly not the anchor;
anchor is the footprint ring vertex-mean, unverified). Comfort station
PROVISIONAL/positional only — unnamed rotated footprint
`204ca731-0dec-4748-baa9-179c3e3ca43a` (51.0 m2) ~38 m SE, inferred
from verbal-boundary position and size; HABS/NPS corroborate restrooms
southeast of the museum but no citable source names this specific
footprint. The index/README value should therefore be `unsure-match`,
not the sculptor's original `none`: `none` is fair for the museum
outline but understates/hides the comfort station's provisional
identity, and stage 5 correctly records `unsure-match`.

footprintProblem: `unsure-match` (single value) — museum exact-name
firm, comfort-station footprint provisional. Comfort walls are now
shrunk to the documented 382 sq ft (35.5 m2) inside the 51.0 m2 outline
with the roof keeping the outline as overhang, which fixes the size
overstatement but not the identity uncertainty.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

**Verdict: HELD** (mean < 3.5; provisional comfort-station identity
cannot pass regardless; ships anyway under ship-everything). In the
zoom render the jerkinhead gablet and breezeway log truss (tie beam,
king/queen posts, braces, log posts) now read over the entrance, wing
casements and pale foundation band are in place, and the comfort
station reads as a smaller log building under an overhanging gable with
log courses, corner stacks and rafter/purlin ends. Deductions: the
breezeway behind the truss still reads as a dark glazed rectangle
rather than an open framed view slot, the rubblestone foundation reads
as a plain pale band with only one legible buttress pillar, the foyer
remains off-centre between unequal wings (8.6 m W vs 14.4 m E, the
footprint's own asymmetry), and the comfort door/window remain generic.

### Largest remaining discrepancy

Identity, not geometry: half of this listed pair rests on a positional
inference for an unnamed footprint. Stage 5 honestly labels it
`unsure-match` and sizes it to the documented 382 sq ft, but until a
citable source (NPS/Yellowstone records or attributed current imagery)
confirms that this footprint is the comfort station, the pair cannot
pass — however well the museum's jerkinhead/truss now reads.

Regression check vs stage 3 (3.5/3.0/3.0/3.5/3.0, mean 3.20): features
3.0 -> 3.5 (true jerkinhead, breezeway truss, denser rafter tails,
comfort rafters/courses, curved strap hinges); massing, openings,
materials and footprint fit unchanged in score. The comfort station no
longer dominates at full 51 m2 and its label no longer overstates
certainty. No regression in museum massing or wing rhythm; mean
3.20 -> 3.30, verdict remains HELD.
