---
nrhp_ref: '96001631'
name: Church of Saint Anthony
state: wyoming
county: Natrona
city: Casper
address: 604 S. Center St.
gers_id: f3d65d3e-0f26-44af-8576-e222fc92f352
status: held
footprint_problem: too-big
lon: -106.325551
lat: 42.8438862
eave_height_m: 8.0
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001631
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; merged outline, NW polygon identity unverified, anchor unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.325551
  lat: 42.8438862
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000012000000b2d1de85d2945ac0e663d23a056c45407c314a86d2945ac0d9f79793066c45401178bbb9d3945ac04438c192066c4540dbd726bad3945ac0e49f19c4076c4540689da7f0d6945ac04fe042c3076c4540689da7f0d6945ac00e05227a086c4540a26131eada945ac0e4857478086c45400da25ae9da945ac0dbc1887d026c454091442fa3d8945ac070815f7e026c454091442fa3d8945ac00589edee016c454033422e27d7945ac09a48c4ef016c4540cd06f41dd7945ac01cb1169f026c45401be95619d7945ac0bd0402f8026c454094e3a9a2d3945ac0e783aff9026c4540c9833ea2d3945ac0c3c771f1016c454071f95976d2945ac0588748f2016c45402317f77ad2945ac07524f2b8036c4540b2d1de85d2945ac0e663d23a056c4540
  bbox:
  - -106.3258615
  - 42.843809
  - -106.3253456
  - 42.8440087
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; merged outline, NW polygon identity unverified, anchor unverified
---

# 96001631 - Church of Saint Anthony

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view (east front + south side)) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos in shared Wyoming NPS cache 2026-12-30 (already cached; no new NPS fetch); Section 7 continuation read, exterior photos viewed. 1919-20 Romanesque Revival brick/marble church, tile roof, concrete foundation. East narrow two-story gabled narthex, ridge through nave/apse, lower shed wings, nave taller/wider north, square SE bell tower above all. Marble pedimented arched entry, twin oak doors, circular St Anthony relief, steps/stepped marble-capped wall, rose window, pilasters, arched corbel table, dentilled cornice, cross; wing arch windows. Tower twin elongated arch stained-glass south/east, shorter south pair, recessed panels, open belfry arches with balconets, terra-cotta belt, dentilled cornice, tiled pyramid, white cross. Nave arch windows in recessed panels between pilasters (five south), NE wing three arch windows, side-gabled transept with two arch + circular windows/cross per end, ell chimneys, west apse gable and one-story mansard addition with arch windows/entries. Rectory/grotto/Pieta excluded. Photos viewed: east front, front+south, south, north detail, rear+south, west rear+north, interiors (1996).

## Match decision / footprintProblem evidence

Top candidate Overture-named (name-sim 1.00, 10.6 m), 42.1x22.1 m envelope, merged polygon: nave/transept/tower/narthex wings + west mansard addition + NW lower block beyond described apse; masses modelled separately inside it, NW block as lower addition. footprintProblem: too-big (single value). Anchor merged-ring vertex-mean, unverified.

## Stages

1 Massing: nave/narthex gables, shed wing, tower+pyramid, transept, west mansard addition, NW block, ell chimneys. 2 Openings: arched entry/rose, wing/tower/belfry arches, nave/transept/west arch windows and circular windows, entries/steps. 3 Materials: corbel/cornice bands, belt course, pilasters, concrete base, crosses. Render viewed vs front+south photo: tower, rose, nave rhythm and transept read correctly.

## Palette / heights

Red/charcoal brick, dark tile roofs, dark stained glass, pale marble/terra-cotta trim. Heights photo-estimated: nave eave 8.0 m ridge 12.4 m, narthex ridge 13.0 m, tower cornice 17.2 m, cap/cross 21.0 m.

## Gaps / unmodelled complex members

Marble relief/columns, header-bond and triangular brick patterns, balconets, lamp fixtures, stained-glass leading and interior altars not modelled; NW merged block form provisional. No Mapillary needed.

## Judge reviews

# Judge review — 96001631 Church of Saint Anthony

Independent judge: a separate agent who did not sculpt this model, judging
very critically against nomination Section 7 + photos and `render.png`
(sculpt.py inspected for hidden elevations/material factors).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing a fix round,
not withheld.

Candidate verification: `candidate.gltf` == `rounds/stage-3.gltf`,
sha256 `f1a36dfd2bf6565eb3ea02638acf8a7f82491a19646f4869699de4326b171ea3`
(both files).

## Evidence viewed

Cached NPS files only (no new NPS fetch, no Overpass): Section 7 text
(`96001631.txt`, continuation pp. 8-12) and photo sheet
(`96001631-sheet.jpg`: east front, front+south, south side, north detail,
rear+south, west rear+north, interiors, 1996). Section 7: 1919-20
Romanesque Revival church, brick (red shades with charcoal, stretcher
bond) and marble, tile roof, concrete foundation/full basement. East
facade: narrow two-story gabled narthex, ridgeline carried through nave
and apse, lower shed-roofed wings either side, nave taller/wider to the
north, square SE bell tower interrupting the nave roofline and extending
above all rooflines; twin-leaf oak doors in a marble pedimented
semi-circular arched entry with fluted composite columns, tiled roof and
circular marble relief of Saint Anthony and the Child; cement steps
either side fronted by a stepped marble-capped brick wall; stained-glass
rose window above; brick pilasters (header-bond centres) with lamp
fixtures, arched corbel table, dentilled projecting cornice, cross on
the narthex peak; each narthex wing one narrow elongated arched stained-
glass window (south wing recess bricked in with twin windows). Tower:
twin narrow elongated arched stained-glass windows south and east from
nave eave to belfry base, shorter matching south pair below, recessed
panels between corner pilasters, open belfry arch each side with ornate
iron balconet, terra-cotta belt course, dentilled cornice, tiled
pyramidal roof, white cross. North/south nave: arched stained-glass
windows in recessed panels between pilasters under arched corbel tables
(five on the south), NE wing three arched windows, side-gabled transept
(ridge slightly below nave) with two arched windows + circular window +
corbel table + dentilled cornice + white cross per gable end, massive
brick ell chimneys beyond the intersecting ridges, transept/mansard
arched entrances. West: two-story apse gable with recessed panel,
triangular brick pattern, corbel table, dentilled cornice, white cross;
one-story mansard-roofed addition with arched windows, dentilled cornice,
tile roof. Rectory, grotto and Pieta statue excluded from the nomination.

## Identity / footprint check

Identity is confident (Overture-named, name-sim 1.00 per README; form,
tower position and address agree with Section 7/photos). The footprint
is a merged 42.1 x 22.1 m envelope: per README it contains the church
masses plus the west mansard addition and an NW lower block beyond the
described apse. The model fills that NW area with an invented flat-roofed
block ~19.8 x 5.5 m that has no Section 7 counterpart at that size/form,
so part of the modelled volume is footprint-filling rather than
documented church, and the merged-ring anchor is unverified.

footprintProblem: too-big

(The sculptor wrote the invalid value `merged-footprint`; it is mapped
here to the allowed value `too-big` because the matched polygon extends
beyond the documented church into the NW block. This JUDGE.md is the only
file touched; README/index still carry the invalid value for the
coordinator to fix.)

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 2.0 |
| Footprint | 2.5 |
| **Mean** | **2.70** |

Verdict: HELD

Pass-bar assessment: fails the bar — mean 2.70 < 3.5, features/materials/
footprint < 3 (massing and openings alone reach 3). HELD = below bar,
needs a fix round, not withheld (ship-everything).

Scoring notes: massing is the strongest category — nave/narthex gables,
SE tower with pyramidal cap, transept, west addition and ell chimneys all
read — but the tower cap is broad and low, the west mansard is modelled
as a large hip roof, the south narthex wing/bricked twin recess is
absent (tower occupies the SE), and the invented NW block flattens the
north-west silhouette. Openings: counts are broadly right (five south
nave arches, tower twins, transept pairs + circular windows, NE wing
three), but tower twins are over-long slits (8.2-14.6 m in code), belfry
arches are single dark rectangles rather than open arches with
balconets, the rose is a solid dark disc with no tracery/ring, and the
entry is a small dark arch. Features: corbel tables/cornices are pale
slab bands, pilasters are same-material boxes that do not read, and the
marble pedimented entry with columns/relief, stepped marble-capped wall,
lamp fixtures and dentils are missing or illegible; crosses are present.
Materials is the weakest category (see below).

## Largest remaining discrepancy

Colour/material identity: in `render.png` the church is uniform pale
taupe-grey with a dark-brown roof — it does not read as the red/charcoal
brick Romanesque Revival church with marble/terra-cotta trim that
dominates every nomination photo. The glTF wall factor in code is
red-brown [0.42, 0.20, 0.14], so something in the texture/render path is
washing the brick out; as shipped and rendered, the candidate fails the
single most recognisable material fact in Section 7, and the pale slab
bands in place of arched corbel tables compound it.

## Specific fixes

1. Fix the brick rendering so walls read red/charcoal brick in the
   candidate render (diagnose texture multiply vs wall factor), with
   marble entry/trim and terra-cotta belt in pale contrast and tile roofs
   distinct from wall; re-render front+south to match the photo.
2. East front: build the marble pedimented arched entry (twin oak doors,
   fluted columns, tiled pediment, circular relief disc), steps either
   side with stepped marble-capped brick wall, rose window as a ringed/
   traceried disc, header-bond pilasters and lamp fixtures; add the
   south narthex wing with its bricked-in twin recess.
3. Tower: narrow/raise the pyramidal cap to photo proportion, shorten
   the elongated twins to the eave-to-belfry span with recessed panels
   and corner pilasters that read, open belfry arches with balconets on
   all four sides, dentilled cornice under the cap.
4. Replace pale slab bands with arched corbel-table rhythm + dentilled
   cornice on narthex, nave, transept gables, apse and mansard addition;
   make nave pilasters/recessed panels legible between the five south
   (and north) arched windows.
5. West end: apse gable with recessed panel/triangular brick pattern and
   a true one-story mansard addition (not a large hip); verify ell
   chimney size/position against rear photos — they currently render as
   pale towers.
6. Footprint: remove or shrink the invented NW flat-roofed block to its
   documented extent, seek a split/corrected footprint in latest
   Overture, and replace the invalid `merged-footprint` value with
   `too-big` in README/index/extras; do not fill the merged polygon with
   undocumented volume.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix): cached Wyoming NPS Section 7
text + photo sheet (east front, front+south, south, north detail,
rear+south, west rear+north, interiors) re-viewed, stage-5
`render.png` and `sculpt.py` build5 inspected; no Overpass, no new NPS
fetch. Candidate verified: `candidate.gltf` == `rounds/stage-5.gltf`,
sha256 `50cabdc20597727629101877d20860ce3af17af77d67d6768adc54841efa803f`.

Identity: confident — Overture-named (name-sim 1.00), 604 S. Center
St.; form, SE tower position and address agree with Section 7/photos.
The 42.1 x 22.1 m polygon remains merged, extending beyond the
documented church to an NW block (possibly the excluded rectory);
stage 5 rightly removes the invented NW volume and does not fill the
polygon, but the merged-ring anchor is unverified and the model will
not fill/root in its matched footprint.

footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| **Mean** | **3.60** |

Verdict: HELD

Pass-bar assessment (mean >= 3.5, no category < 3, footprint >= 3):
mean passes (3.60) but footprint fails (2.5 < 3), so the bar as a
whole fails. HELD = below bar, needs a further round, not withheld
(ship-everything); a provisional/merged footprint is not passed on
appearance. Notes: brick washout is fixed (red/charcoal brick reads,
dark tile roofs distinct, pale marble/terra-cotta trim), marble
pedimented entry with columns/twin oak leaves/relief disc/steps and
stepped walls, ringed traceried rose, south wing bricked twin recess,
narrower raised tower cap, shortened tower twins in recessed panels,
belfry arches with balconets, corbel-table/dentil rhythm, legible
pilasters, true mansard west addition and brick ell chimneys all read
or are present in code. Deductions: brick renders uniformly dark
maroon with little red/charcoal variation, tower twins still read as
over-long slits and belfry arches/balconets are small dark slots,
entry/relief/lamps are cramped at render scale, south pilasters and
recessed panels barely read, and the tower cap remains broad against
the photos.

## Largest remaining discrepancy

The merged too-big footprint: with the invented NW block removed the
church no longer fills its matched polygon and the merged-ring anchor
is unverified, so map rooting — not appearance — is what still holds
it; visually, the over-long tower twins and uniformly dark brick are
the largest remaining errors.

Regression vs stage 3 (2.70 HELD: 3.5/3.0/2.5/2.0/2.5): no regression;
massing +0.5, openings +0.5, features +1.0, materials +1.5, footprint
unchanged at 2.5; mean 2.70 -> 3.60, still HELD on footprint alone.
