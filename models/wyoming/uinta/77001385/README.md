---
nrhp_ref: '77001385'
name: Uinta County Courthouse
state: wyoming
county: Uinta
city: Evanston
address: Courthouse Sq.
gers_id: a45dc557-0b45-4594-a0ed-57a796c40667
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; merged courthouse-square footprint; courthouse sub-rectangle
  inferred
lon: -110.9648074736842
lat: 41.26633584210526
eave_height_m: 8.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001385
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; merged courthouse-square footprint; courthouse sub-rectangle
    inferred
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.9648074736842
  lat: 41.26633584210526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001300000003f7f2f1bfbd5bc045c07c0d1ca24440a389c10dc2bd5bc0b59d00d41ea244404202ebddc4bd5bc09f9bec551aa244403d06d094c2bd5bc0d630e82917a24440c0ca468cc3bd5bc08a99d8d715a2444006b6eff6c5bd5bc0a137cb1b16a24440ede3b21bc7bd5bc03d02c98514a244407a6c70c7c0bd5bc0b3f5679a0ba24440c2210a1cbfbd5bc0bd4ffae70ea24440fefad7a8bdbd5bc0581af8510da24440d5dd8662bcbd5bc0ce7234a20fa24440fa8b8f05bbbd5bc0b2a778b70da244406db53d30b6bd5bc0422f922c16a24440f475cf70b9bd5bc087fdf9111aa24440cbcbab84b8bd5bc0ec32fca71ba244403381c75cbebd5bc0fa6b68b922a24440b6b86baebfbd5bc0b44f11f120a24440aa69728cbfbd5bc098d244e91ca2444003f7f2f1bfbd5bc045c07c0d1ca24440
  bbox:
  - -110.9652776
  - 41.2659791
  - -110.9642449
  - 41.2666847
publishable: false
---

# 77001385 - Uinta County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered (`render.png`,
render from west/north-west (Photo 1 viewpoint)) and compared with the nomination/substitute photos.
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence

Section 7 + Photos 1 (west/north faces of 1910 addition, looking southeast) and 2 (south face/original part) viewed: three stages -- 1873 jail 16' x 36'4", 1874 courthouse 54' x 40'4" High Victorian Italianate (stilted segmental arches, low-pitched roof, overscaled cornice and brackets), 1910 two-story brick addition 32'6" x 60'4" at front/west end, Georgian Revival (strict bilateral symmetry, classical pedimented portico with Ionic columns and entablature, corbelled brick quoins with egg-and-dart caps, semicircular fanlight over entrance, hipped roof covered with ceramic tiles); sandstone columns/capitals/sills, brick painted on earliest parts (text breaks off). Square altered: 1887 jail demolished 1976, new single-story public safety building + firehouse on square.

## Match decision

Top candidate `a45dc557` accepted on identity (point-in-footprint, exact Overture name 'Uinta County Courthouse', score 115) with **footprintProblem: 3,546 m2 outline merges the whole courthouse-square complex** (86 x 78 m bbox; public-safety/firehouse masses around the square), not the courthouse alone. Modelled courthouse only, placed in the outline's NW sub-rectangle (grid u -11.2..10.1, v 11.8..27.6; 21.3 x 15.8 m vs documented ~22 m three-stage length) -- placement inferred, unverified. Other square buildings unmodelled. Anchor (merged-ring vertex-mean) unverified.

## Stages

1. Massing: 1910 addition with tile hip + pedimented Ionic portico; inset 1874 original block with low hip behind.
2. Openings/features: symmetrical front with fanlight arch door, tall arched windows both floors, segmental-arch side/rear bays, portico steps.
3. Materials/refinement: quoins, cornice/belt/water-table bands, cornice brackets; brick + sandstone trim. Candidate = stage 3, PENDING-JUDGE.

5. Fix round (stage-3 judge HELD, mean 2.60; `rounds/stage-5.gltf` =
   candidate, **pending-rejudge**): flat-lintel rectangular windows on
   the 1910 addition (front symmetry + fanlight door retained),
   segmental arches only on the 1874 block; hips lowered and roof
   recoloured grey-brown ceramic tile distinct from brick, original
   block eave/roof reduced with overscaled bracketed cornice; portico
   rebuilt solid -- 2 Ionic columns, pilasters, entablature, attached
   triangular pediment, wide steps; quoins integrated as corner strips
   with caps, sandstone sills/water table. Skipped: merged-footprint
   placement resolution (rematch/coordinator decision).

## Palette / heights

Red-brown brick, ceramic-tile hip, sandstone trim/columns. Addition eave 8.2 m, hip ridge 10.6 m, pediment 10.8 m; original eave 7.6 m.

## Gaps

- Merged complex footprint; courthouse sub-rectangle placement inferred from outline + documented dimensions, not surveyed.
- Portico column count/pediment form from Photo 1 (partially obscured by memorial statue).
- Paint colour of earliest brick not stated in surviving text extract.

## Judge reviews

# Judge — 77001385 Uinta County Courthouse (Wyoming, Uinta County, stage 3)

Independent judge (not the sculptor), very critical, per SKILL.md judge loop.
Evidence: Section 7 + nomination photos viewed in the NPS cache
(`wyoming-2026-12-30/nps-cache/`; substitutes/not-digitized labelled where
applicable), README/sculpt.py read, `render.png` compared at the photo
viewpoint. Triangulation/render artifacts in the render were not counted
as geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.60** |

Verdict: HELD

Identity flag: FOOTPRINT-PROBLEM — building identity is correct (exact Overture name), but the 3,546 m2 GERS outline merges the whole courthouse-square complex; the courthouse is placed in an inferred NW sub-rectangle and other square buildings are unmodelled. Anchor (merged-ring mean) unverified.

## Largest discrepancy

Openings and roof contradict Photo 1/Section 7: the 1910 Georgian Revival addition has flat-lintelled rectangular windows, strict bilateral symmetry, corbelled quoins, a pedimented Ionic portico with fanlight, and a low hipped ceramic-tile roof, while the render gives tall arched windows to the addition as well as the 1874 Italianate block, two near-equal tall pyramidal hips in wall-brown so tile roof and brick merge, and a thin floating pediment. Quoins read as detached floating blocks. The three-stage hierarchy (1873 jail / 1874 block / 1910 front) is not legible.

## Fixes (next round, in order)

1. Use rectangular flat-lintel windows on the 1910 addition (segmental/stilted arches only on the 1874 original, per Photo 2 south face); enforce front symmetry and fanlight door.
2. Lower and differentiate the hipped ceramic-tile roof in colour/material from brick; reduce original-block height/roof pitch relative to the addition and show its overscaled bracketed cornice.
3. Rebuild portico as a solid pedimented Ionic portico (correct column count/spacing from Photo 1, entablature, steps) attached to the facade.
4. Integrate quoins into the corners (egg-and-dart caps), add sandstone sills/water table; resolve merged-footprint placement before claiming footprint fit.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical, per repo-root
SKILL.md judge loop. Evidence: README, prior JUDGE.md, sculpt.py,
render.png, and cached Section 7 / Photos 1-2. `candidate.gltf`
verified byte-identical to `rounds/stage-5.gltf` (sha256 87530b15...).
Render triangulation lines were not counted as geometry.
Ship-everything/honest-quality rules apply.

Identity flag: **merged** (footprint-problem) — building identity is
correct (exact Overture name, point-in-footprint), but the 3,546 m2
GERS outline merges the whole courthouse-square complex and the
courthouse sits in an inferred NW sub-rectangle with an unverified
merged-ring anchor; other square buildings are unmodelled. Flagged
separately from component quality.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.90 |

Verdict: HELD

Pass-bar assessment: fails the bar (mean 2.90 < 3.5 and footprint
2.0 < 3, though no other category is < 3), and HELD on the merged-
footprint placement gate.

## Largest remaining discrepancy

Placement/footprint: the model occupies an inferred sub-rectangle of
a merged complex outline, so footprint fit cannot be claimed.
Visually, the two hipped roofs still read as large dark pyramidal
slabs dominating the brick walls, and from this side viewpoint the
pedimented Ionic portico — the defining 1910 front — is edge-on and
thin, so the Georgian Revival front hierarchy (symmetry, fanlight,
pediment) is not actually demonstrated by the render.

Comparison vs stage 3 (mean 2.60, HELD): **improved**. Prior fixes:
(1) rectangular flat-lintel windows on 1910 addition, arches only on
1874 block, front symmetry/fanlight — addressed in sculpt.py and
legible on the side elevations (rectangular left, arched right);
(2) lower/differentiate ceramic-tile hip, reduce original block,
bracketed cornice — partly addressed: roof is now grey-brown and
distinct from brick and the original eave is lower, but both hips
remain tall/heavy vs Photo 1's low tile hip; (3) solid pedimented
Ionic portico attached, with steps — addressed in sculpt.py
(2 columns, pilasters, entablature, pediment), not verifiable as
solid/correct from the edge-on render; (4) integrated quoins with
caps, sandstone sills/water table — partly addressed (corner strips/
caps and bands present, still plain); merged-footprint resolution —
not addressed (coordinator rematch, explicitly skipped).

Regression/detail check: opening regularity and bay rhythm are good
in sculpt.py (symmetrical front, even side bays, consistent
head/sill lines per block); upper 1874 arches read almost
rectangular in the render, a legibility weakness, not irregular
geometry. Silhouette: no dormers/chimneys/signage documented or
invented, correctly; pediment silhouette cannot be judged edge-on
and needs a front three-quarter render. Quoins no longer float as
detached blocks. No complexity added without evidence beyond plain
trim bands standing in for egg-and-dart/bracket detail.

Concrete next fixes if HELD: (a) resolve the merged footprint —
rematch/split the courthouse from the square complex or keep
footprint HELD explicit with inferred placement; (b) lower/flatten
both hips further toward Photo 1 proportions and differentiate tile
material more from the dark roof slab; (c) render/judge from the
Photo 1 west/north-west three-quarter viewpoint so portico, pediment,
fanlight and front symmetry are actually visible, and correct column
count/spacing against that photo; (d) strengthen 1874 arch profiles
and quoin/cornice detail so the three-stage hierarchy reads.
