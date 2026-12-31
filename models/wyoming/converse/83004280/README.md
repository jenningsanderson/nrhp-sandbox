---
nrhp_ref: '83004280'
name: Hotel Higgins
state: wyoming
county: Converse
city: Glenrock
address: 416 W. Birch
gers_id: 8d8ad694-8317-45db-8745-8b679a7f472a
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; solid footprint vs documented U-plan; court/wing depths invented
  inside outline
footprint_problem: wrong-shape (solid footprint vs documented U-plan; reassigned named
  footprint)
lon: -105.8730965
lat: 42.8617192
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004280
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; solid footprint vs documented U-plan; court/wing depths invented
    inside outline
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.8730965
  lat: 42.8617192
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000006db9443fe4775ac02c76453a4d6e454085fb123be4775ac05e5441fb476e4540234e8292dd775ac0584f5205486e45400c0cb496dd775ac0bb302d454d6e4540f31fd26fdf775ac0fcf1a8424d6e45407cbec172df775ac012b23dc4506e45400399f8fee1775ac02af40bc0506e4540455a74fce1775ac01434773e4d6e45406db9443fe4775ac02c76453a4d6e4540
  bbox:
  - -105.8733061
  - 42.8615717
  - -105.8728987
  - 42.8618398
publishable: false
---

# 83004280 - Hotel Higgins

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared/iterated. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD at stage 3 (judge mean 2.8) / stage 5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos; Section 7 read, photos viewed (1919 historic + 1982 Liz Stambaugh, SW/SE/front/rear). 1916-17, 2.5-story U-shaped hotel, hipped roof with two pent dormers, exposed eaves, seven-bay front, central single door, six large double-hung windows with shutters on primary facade only, one-story covered entry, one-story rectangular rear addition; originally lap siding brown/white trim, green asbestos siding 1953-54; 11-ft ceilings inside.

## Match decision / footprintProblem evidence

REASSIGNMENT flagged: top candidate a1da188d (unnamed, dist 10.5 m, 406 m2) rejected. Chosen 8d8ad694, Overture-named 'Hotel Higgins' (name-sim 1.00, dist 46.8 m, 742 m2, main block 33.2x17.8 m + north rear bump): exact name + wide 7-bay front + rear-addition bump converge; 416 W. Birch front modelled on south face. footprintProblem: footprint is a solid rectangle where the nomination says U-shaped — recessed centre/entry modelled inside the footprint, so footprint fit is partial. Anchor unverified.

## Stages

1 Massing: two hipped wings, recessed centre, rear 1-story addition. 2 Openings/features: 7-bay front windows, entry porch+steps, pent dormers, side/rear windows, chimney. 3 Materials: front shutters, eave/foundation bands, vertical hotel sign. Render (SW) viewed and iterated: front windows narrowed, dormers raised/enlarged after first render buried them.

## Palette / heights

Muted green asbestos siding, white trim, dark shingles, dark shutters/sign. Eave 7.0 m, ridge 9.6 m, rear addition 3.6 m — photo-estimated (2.5 stories, 11-ft ceilings).

## Gaps / unmodelled complex members

U-plan courtyard depth inferred; rear addition height/form approximate; interior Victorian ornament not modelled. No Mapillary needed.

## Stage 5 fix (HELD at stage 3, mean 2.8; PENDING-REJUDGE)

Judge largest discrepancy addressed inside the unchanged solid footprint: the documented U-plan recess is deepened from 3.2 m to 6.0 m, the two wing hips are separated with a lower recessed centre roof and visible court, and the one-story covered entry is rebuilt as a volume in the court (deck, four posts, thick hipped roof with fascia, steps, side rails). Pent dormers rebuilt prominent (3.6 m wide shed dormers with wide sash on both wing front slopes), front sash widened/lightened with thin dark shutters on the primary facade only, vertical sign rebuilt as a light panel blade with dark border and letter ticks (lettering itself not modelled), rear addition made a distinct one-story volume (trim bands, regular rear windows), exposed-eave brackets added. footprintProblem: wrong-shape remains -- the embedded Overture footprint is a solid rectangle where Section 7 documents a U-shaped building; the U is modelled inside it and the mismatch is flagged, not resolved; no defensibly better footprint was evidenced, so FOOTPRINTS is unchanged. Regression/detail check: seven-bay front rhythm regular (six shuttered windows + central door), side 3x2 and rear windows regular, no overlapping openings, dormers/signage/chimney checked against the 1982 photos; render.png re-rendered from the southwest front viewpoint and a rear check view compared (rear addition distinct). Remaining gaps: courtyard depth inferred, sign lettering not modelled, interior Victorian ornament not modelled. `candidate.gltf` equals `rounds/stage-5.gltf` (hash-identical, fresh no-arg run verified).

## Judge reviews

# 83004280 Hotel Higgins — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos (1919 historic; 1982 Liz Stambaugh), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 d0d1f27a07ef459ea96287dcc448c1f4e53aa6ea1b67cac45254710187d13107).

## Evidence summary
1916–17, 2.5-story **U-shaped** hotel, hipped roof with two pent dormers, exposed eaves, seven-bay front with central single door and six large double-hung shuttered windows on the primary facade only, one-story covered entry, one-story rectangular rear addition; green asbestos siding (1953–54) over original lap siding. Match reassigned from the top unnamed candidate to an exact Overture-named footprint 46.8 m away; that footprint is a solid rectangle, not a U.

Identity flag: reassigned
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.8 < 3.5, Features below 3, footprint 2.5 < 3. Merged/solid footprint contradicting the documented U-plan must not pass on facade appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
The solid rectangular footprint versus the documented U-shaped plan: the modelled recess is shallow and roofed over by merged hip masses, so the building reads as one deep slab block rather than two wings around a recessed centre/entry court as in the 1982 front photos. Footprint fit is therefore partial at best despite the exact name match.

## Other discrepancies
- Pent dormers are tiny shed-like slits buried in the roof slope, not the prominent pent dormers in nomination/photos.
- Front windows are too tall/narrow and near-black, with shutters as heavy black slabs; photo windows are large, lighter, double-hung with visible sash division.
- Covered entry is a thin flat canopy on sticks, not the one-story covered entry volume with steps/railings in photos; vertical hotel sign is an unreadable black slab.
- Rear one-story addition does not read as a distinct lower rectangular volume in render.
- Wall colour in code is muted green (correct direction); pale render is a texture-averaging artifact, not scored as white siding — but no siding/asbestos panel character reads.

## Fixes
1. Deepen the U recess to photo depth, separate the two wing hip roofs with a visible valley/recess, and keep the entry volume inside the court; document how the solid footprint is being interpreted or seek a better footprint.
2. Rebuild pent dormers at photo size/position on the correct slopes.
3. Widen/lighten front sash, thin the shutters, and give the entry porch posts, roof thickness, steps and rails; make the sign a light panel or omit the black slab.
4. Make the rear addition a distinct one-story volume and re-render front (south) and rear views.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached Section 7/photos, README, render.png and sculpt.py. `candidate.gltf` verified hash-identical to `rounds/stage-5.gltf` (md5 cf14156843f62d6ac285a80e95778954), distinct from stage 3.

Identity flag: reassigned
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.0 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.0 < 3.5 and footprint 2.5 < 3 (no category below 3 otherwise). A solid footprint contradicting the documented U-plan must not pass on facade appearance; the U is modelled inside an unchanged solid outline and that mismatch is flagged, not resolved.

## Largest remaining discrepancy
Footprint/plan: the embedded outline is a solid rectangle where Section 7 documents a U-shaped hotel. The deepened recess and separated hips now read in render, but the model's court depth and wing depths are invented inside a footprint that does not contain the court, so footprint fit remains partial despite the exact name match.

Improved vs stage 3 (2.8 → 3.0), no regression in mean. Per-fix: recess deepened 3.2→6.0 m with lower centre roof — effective, court/entry now legible; covered entry rebuilt as volume with posts/hipped roof/steps/rails — effective; pent dormers rebuilt 3.6 m wide — only partly effective, in render they remain small dark slits sunk in the roof slopes, not prominent pent dormers; front sash widened/lightened with thin shutters, primary facade only — effective, seven-bay rhythm reads; sign as light panel with ticks — better than black slab, lettering absent; rear addition distinct volume and eave brackets — coded, rear not verifiable from the front render, brackets barely read.

Regression/detail check: seven-bay front (six shuttered windows + central door) and side windows regular, no overlapping openings; silhouette checked — two hip wings, entry roof, chimney and sign present, dormers are the weak silhouette detail versus 1982 photos. No added complexity without evidence.

Next fixes: 1. Seek/verify a U-shaped footprint or document the solid-outline interpretation with imagery evidence; keep footprintProblem until then. 2. Raise/enlarge pent dormers so they project and read on both front slopes. 3. Add sign lettering or a readable HIGGINS/HOTEL panel; strengthen siding/asbestos panel character and eave brackets. 4. Re-render front and rear photo views for re-judge.
