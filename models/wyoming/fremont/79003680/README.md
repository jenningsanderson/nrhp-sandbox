---
nrhp_ref: '79003680'
name: Welty's General Store
state: wyoming
county: Fremont
city: Dubois
address: 220 Ramshorn St.
gers_id: f6adc15e-fa54-437b-a77a-f7450159fdf1
status: held
held_reason: 'pending independent judge; complex-partial 1-of-2: gas station unmodelled
  no defensible identity; merged outline larger than nominated lot'
footprint_problem: too-big
lon: -109.6337747
lat: 43.5334113
eave_height_m: 3.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003680
sculpt: sculpt.py
anchor:
  lon: -109.6337747
  lat: 43.5334113
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b0000005996f9588b685bc04b6d4eca49c44540953b7d4e8b685bc0203e552a4dc4454097c3938293685bc01434773e4dc445400809ac7793685bc0655f686446c44540c0e0e4c894685bc0f1129cfa40c445403920538891685bc07acecc823fc4454075f9201590685bc0e2c8039145c44540b1451cfc8e685bc03c42171e45c44540c98a86318e685bc01dad6a4947c445405f0b7a6f8c685bc0707db32847c445405996f9588b685bc04b6d4eca49c44540
  bbox:
  - -109.6340811
  - 43.5331882
  - -109.6335026
  - 43.5336073
publishable: false
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: 'pending independent judge; complex-partial 1-of-2: gas station unmodelled
    no defensible identity; merged outline larger than nominated lot'
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003680 - Welty's General Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, judged HELD 2.6), `stage-5.gltf` (judge fix; no stage-4, judge gate); `candidate.gltf` byte-identical to stage 5 (hash-verified, sha256 `6ec487fd8e6d521ddac71d2f4bff4f84e9e73d9df81578654a88e7118a7e0a33`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az -90 north facade) and visually compared with 1967/1979 photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **HELD (stage 3), stage-5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed as contact sheets (1898, 1916, 1922, 1925 exhibits; 1967 Loretta Smith due-south facade; 1979 interiors). Log store: 1889 original 42x18 ft log store rebuilt 1898 as rear addition to 1897 Hays-Yeomans log building (centre lengthwise room N-S flanked by two log lean-to wings, central entry, double windows each side); 1915 street-level front with indented central doorway; 1922 longer log storefront, projecting log roof beams, log portico full length, central indented double door with flanking display windows; separate gas station later immediately west; wings enlarged 1949-early 1950s (east sporting-goods/hardware, west clothing/gift). Original dirt/sod roof integral to original buildings. 1967 photo: very wide low log front, central north gable, broad sloped wing roofs, full-length portico.

## Match decision / footprintProblem evidence

Top candidate f6adc15e accepted as root only: exact name, point-in-footprint, score 115. footprintProblem: **too-big** — 1260.0 m2, 46.7x46.3 m merged/oversize. Its north block (u-18.4..22.0, v-1.4..21.7) is the enlarged store and is modelled as central section + east/west wings + portico; the south-western lobe (to u-24.7, v-24.7) takes in the rear addition and other merged fabric, stage 5 models only the documented rear addition inside it (below), rest unfilled. Adjacent named Amoretti, Welty, Helmer & Co. Bank footprint east (aa2438b1) is a different building; unnamed block west (4a89706a, 6.7x13.2 m) may be the later gas station but identity/contributing status is not defensible from the match set, so it is not modelled: **complex is explicitly 1-of-2 contributing buildings**, gas station flagged unmodelled rather than inventing its identity/form (Section 7 gives only 'immediate west', no dimensions). Anchor = ring vertex-mean, unverified.

## Stages

1 Massing: east/west wings with gable roofs, tall central section with north-facing gable, full-length portico deck/roof, rear addition + connector in SW lobe. 2 Openings/features: display windows, central double door, gable window, log portico columns, side/rear windows, chimneys. 3 Materials: projecting log portico beams, sign boards, log-end corner stacks, eave trim (judged HELD 2.6).
5 Fix (PENDING-REJUDGE): rear addition shrunk from 14.5x16.0 m to documented 42x18 ft = 12.8x5.5 m (u -16.5..-3.7, v -9.0..-3.5) with sod/dirt-toned roof distinct from dark wing roofs, invented rear connector removed, rest of SW merged lobe left unfilled; central gable steepened/raised (eave 3.9 m, ridge 10.8 m, ~51°) to 1979 proportions; central double door + flanking display windows recessed to v=16.4, 1.6 m behind wing fronts at v=18.0, between log entry piers/returns (indented entry); stone texture replaced with horizontal log coursing (`clapboard` line texture — shared `plain_texture` has no log kind, its horizontal lines are the log-course reading, not stone); all three invented chimneys and all sign boards removed; portico columns thickened (r 0.16→0.24) and projecting beam ends enlarged. Gas station assessed and kept flagged unmodelled (see above) — no defensible footprint/identity in the evidence available. Render viewed: steep central gable now dominates the wide porticoed front as in 1979 Photo 11/12; recessed door reads behind the portico.

## Palette / heights

Weathered brown log walls (horizontal log-course texture), dark wing/portico roofs, sod-toned rear-addition roof, dark display glass. Portico/wing eave ~3.6-3.8 m, wing ridges 6.4 m, central gable ridge 10.8 m — photo-estimated.

## Gaps

Merged SW lobe contents beyond the documented rear addition unmodelled; gas-station second contributing building unmodelled/flagged (1-of-2); overall store scale fitted to merged north block, not documented (Section 7 gives no overall dimensions); anchor unverified, footprintProblem `too-big` kept. No Mapillary needed (NPS sufficient).

## Regression / detail check (stage 5 vs stage 3)
No documented form removed: wing/portico/display rhythm retained; complexity only removed (chimneys, signs, connector, inflated rear mass) or corrected to evidence (gable pitch, indented door, log texture). Regular display windows unchanged, not over-complicated. Silhouette: steep central gable restored, invented chimney/sign silhouette gone. Largest discrepancy remains partial complex + merged footprint/anchor, honestly flagged.

## Judge reviews

# Judge review — 79003680 Welty's General Store (stage 3)

Independent critical judge: a separate agent who did not sculpt this model
(not the sculptor, not a same-agent second pass), 2026-12-30. Judged against
the cached nomination Section 7 text and photos in the shared Wyoming NPS
cache, plus README.md, sculpt.py, render.png, and rounds/. No NPS fetch was
needed (cache-first evidence was present); no Overpass used. Judge touched
only this JUDGE.md.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
2a030c764037675e4330a9d043f09f4eedb44af37bce673e0d592921ff578543 for both).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule noted: HELD means below the bar and needing another fix round, not
withheld. A complex-partial model (second contributing building unmodelled)
and an oversize merged footprint with an unverified anchor are not passed
on appearance alone.

## Scores (0-5)

| Massing | Openings | Features | Materials | Footprint | Mean |
|---:|---:|---:|---:|---:|---:|
| 3.0 | 3.0 | 2.5 | 2.5 | 2.0 | 2.60 |

**Verdict: HELD** — mean 2.60 < 3.5, features/materials < 3, footprint 2.0 < 3.

## Evidence summary

Section 7 (read in cache): log store with a layered history — 1889 original
42 x 18 ft (12.8 x 5.5 m) log store dismantled and rebuilt in 1898 as a rear
addition to the 1897 Hays-Yeomans log building (centre lengthwise room
running north-south flanked by two log lean-to wings, central entry, double
windows each side); 1915 street-level front projecting north with an
indented central doorway; 1922 longer log storefront with projecting log
roof beams and a log portico running the entire length, central indented
double door with flanking display windows retained; a separate gasoline
station later built immediately west of the store; wings enlarged
1949–early 1950s (east sporting-goods/hardware, west clothing/gift). The
original dirt/sod roof remains integral to the original buildings. Verbal
boundary: 120 ft east-west x 140 ft north-south lot. No overall store
dimensions are given.

Photos (contact sheet viewed): 1898/1916/1922/1925 exhibits show the log
front evolving, projecting beams and full-length portico by 1922–25, and
the separate gas station to the west; the 1967 Loretta Smith due-south
facade shows a very wide, low log front with a central north gable and
broad sloped wing roofs; 1979 Junge fronts show the central gable steep and
tall, log walls, entrance and signage beneath it. Interiors confirm a large
open store volume.

Model/render: north-facade render shows the wide low front, central gable
with a gable window, full-length portico on log columns, projecting beams,
display-window rhythm (4 + 4 wing windows, 2 flanking the central double
door) and broad wing roof planes — the 1967 silhouette is recognisable.
The pale wall wash in render.png is a render artefact: the glTF/sculpt
wall factor is weathered brown (0.36, 0.27, 0.19), scored as such. The
texture applied to those walls, however, is "stone", not log.

## Identity flag

CONFIRMED store, PROVISIONAL complex completeness. The footprint carries
the exact name, point-in-footprint, so the store's identity is strong. But
the listing has a second contributing building (the later gas station
immediately west, per Section 7 and the README's NumCBldg note) which is
unmodelled: the unnamed block west of the store may be it, but its
identity/contributing status is not defensible from the match set, and the
adjacent named bank footprint east is a different building. This is
therefore a complex-partial model — one of two contributing buildings —
however good the storefront looks.

footprintProblem: `too-big`

That is the single allowed value recorded for this building. Evidence:
1,260.0 m2 merged/oversize outline, 46.7 x 46.3 m — larger than the
120 x 140 ft (36.6 x 42.7 m) nominated lot in both dimensions. The enlarged
store is modelled inside the outline's north block (~40 x 23 m) and a rear
block inside the south-western merged lobe, with the rest of the lobe left
unfilled. The anchor is the merged-ring vertex-mean, `verified: false`.
Neither the store's exact extent within the north block nor the contents
of the SW lobe are verified, so footprint fit is well below 3.

## Largest discrepancy

Incompleteness compounded by the merged footprint: the second contributing
building (gas station west of the store) is missing entirely, while inside
the oversize outline the rear addition is over-modelled — a 14.5 x 16.0 m
block for the documented 42 x 18 ft (12.8 x 5.5 m) 1889 store, roughly
triple its documented footprint area, filling the SW lobe with invented
mass. The model thus simultaneously omits a contributing building and
inflates a documented one, inside an outline bigger than the nominated
lot, on an unverified anchor. That cannot pass on the strength of the
storefront render.

## Other discrepancies

- Central gable is too shallow and low: modelled 11 m wide, eave 4.4 m to
  ridge 8.2 m (~35° pitch), where the 1979 photos show a steep, tall,
  almost A-frame central gable dominating the front.
- Central double door is flush/proud of the wing fronts (v=18.6 vs wings
  at v=18.0); Section 7 and the photos have it indented/recessed since
  1915. The defining indented entry reads backwards.
- Materials: log walls carry a "stone" texture; horizontal log coursing
  does not read, and the integral dirt/sod roof build-up is not
  distinguished from the dark shingle-toned wing roofs.
- Invented/unevidenced detail: three chimneys and three sign boards
  (central + both wings) appear in sculpt.py with no nomination/photo
  basis cited; signage is unlettered. Complexity added without evidence
  counts as a defect.
- Overall store scale (39.5 m frontage, 18.5 m deep wings/centre) is
  fitted to the merged outline's north block, not to any documented
  dimension — Section 7 gives none — so size itself is unverified.
- Portico columns/beams are present but thin; the projecting log beams
  read as diagonal ticks rather than the heavy log ends in the 1922 photo.

## Fixes for next round (in order)

1. Resolve the complex: identify the second contributing building
   (gas station) defensibly — footprint, position west of the store,
   form from Exhibit 4 — and model it, or record explicitly why it cannot
   be modelled; do not present the store alone as the whole listing.
2. Shrink the rear addition to its documented 12.8 x 5.5 m and leave the
   rest of the SW merged lobe honestly unfilled; verify the store's extent
   within the north block against the 120 x 140 ft lot. Keep
   footprintProblem `too-big` until the outline/anchor is verified.
3. Steepen and raise the central gable to the 1979 photo proportions.
4. Recess the central double door behind the wing fronts (indented entry)
   with its flanking display windows.
5. Replace the stone texture with horizontal log coursing; distinguish
   sod/dirt roof areas; remove or evidence the chimneys and wing sign
   boards; thicken portico columns and projecting beam ends.

## Regression / detail check

Stage 1 (massing) -> stage 2 (display windows, door, columns, chimneys)
-> stage 3 (projecting beams, sign boards, log-end corner stacks, eave
trim) compared via sculpt.py build stages, rounds/ file growth and
render.png; candidate = stage 3 (hash-verified above). No geometric
regression in the sense of documented form removed, but there is a detail
regression by addition: stage-3 sign boards and stage-2 chimneys are
unevidenced, and the log-end corner stacks are crude blocks that do not
read as saddle-notched log ends. Silhouette check: the central gable —
the building's signature silhouette element — is materially understated
in pitch/height, while invented chimneys add silhouette elements the
evidence does not support. Regular display windows were not
over-complicated. Held on partial-complex incompleteness, merged-footprint
fit, and materials/features below the bar.

## Re-judge (stage 5)

Independent re-judge, 2026-12-30: separate agent who did not sculpt or fix
this model. Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`6ec487fd8e6d521ddac71d2f4bff4f84e9e73d9df81578654a88e7118a7e0a33` for both,
`cmp` clean). Judged from README evidence, sculpt.py, render.png and the
stage-3 review above; judge touched only this JUDGE.md.

Identity: CONFIRMED store (exact-name, point-in-footprint),
complex-PARTIAL — 1 of 2 contributing buildings; the gas station
immediately west is unmodelled because no defensible footprint/identity
exists in the match set, and that incompleteness is not passed on
appearance.

footprintProblem: `too-big` — the single allowed value. 1,260.0 m2 /
46.7 x 46.3 m merged outline, larger than the 120 x 140 ft nominated
lot; store fitted to the north block at undocumented overall scale,
anchor `verified: false`.

| Massing | Openings | Features | Materials | Footprint | Mean |
|---:|---:|---:|---:|---:|---:|
| 3.5 | 3.5 | 3.0 | 3.0 | 2.0 | 3.00 |

**Verdict: HELD** — pass bar is mean >= 3.5, no category < 3, footprint
>= 3; mean 3.00 < 3.5 and footprint 2.0 < 3 (ship-everything: held for
another round, not withheld).

Per-fix regression/detail check (stage 5 vs stage 3): rear addition
shrunk to documented 12.8 x 5.5 m, invented connector removed, rest of
SW merged lobe honestly unfilled — inflated mass gone, no documented
form lost; central gable steepened/raised (ridge 10.8 m, ~51 deg) and
now dominates the wide porticoed front in the render as in the 1979
photos — signature silhouette restored; central double door and
flanking display windows recessed 1.6 m behind wing fronts between log
piers — indented entry now reads the right way; stone texture replaced
with horizontal log coursing and sod-toned rear roof distinguished from
dark wing roofs, though the sod reading is only a wall-brown tone;
all three invented chimneys and all sign boards removed — complexity
reduced to evidence, no regression; portico columns (r=0.24) and
projecting beam ends thickened and legible. Regular display windows
unchanged, not over-complicated; log-end corner stacks remain crude
blocks. Overall store scale still fitted to the merged north block,
not documented.

## Largest remaining discrepancy

Partial complex on a merged oversize outline: the second contributing
building (gas station) is missing entirely, the contents of the SW lobe
beyond the documented rear addition are unknown/unmodelled, and the
store's extent/scale within the north block is unverified on an
unverified anchor — the storefront render cannot cure any of that.

Next: (1) identify/model the gas station defensibly (footprint west of
the store, form from the exhibits) or obtain evidence it cannot be
modelled — 1-of-2 cannot pass; (2) verify store extent against the
120 x 140 ft lot and verify the anchor; (3) strengthen log/sod material
reading beyond tone (coursing scale, sod roof build-up).
