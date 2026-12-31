---
nrhp_ref: '00001644'
name: Morton Mansion
state: wyoming
county: Converse
city: Douglas
address: 425 Center St.
gers_id: 4437145c-2cc8-4ee1-80e9-d168111b88a2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.3816332
lat: 42.7592093
eave_height_m: 7.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001644
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3816332
  lat: 42.7592093
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 01030000000100000005000000b75219106b585ac0f99683ea30614540e5f857456e585ac0ed5e93da306145403f13ab506e585ac085364aa82a614540b75219106b585ac085364aa82a614540b75219106b585ac0f99683ea30614540
publishable: false
---

# 00001644 - Morton Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round,
hash-identical to candidate). Rendered from NE photo viewpoint (north front +
east side) to `render.png`. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD stage 3 (mean 2.8) / stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 + Photos PDF viewed: 1903, 3-storey wood-frame Late Victorian, cross-gabled steep asphalt roof, north front gable and west gable with cornice returns/triple windows/apex brace, pedimented E/W dormers, wraparound N/E porch (half-hip roof, diamond-pattern rail, tapered square columns, dentil entablature, pediment over north entry), 2-storey canted east bay, 1/1 sash + stained-glass transom, two corbeled red-brick chimneys, stone foundation.

## Match decision

Accepted top candidate: name-sim 1.00 'Morton Mansion', 11.1 m from NRHP point, 340.4 m2 rectangle 16.2x21.1 m at 425 Center St / SW corner Center+Fifth. **footprintProblem: none material - rectangle includes porch strips; main block inset accordingly, split estimated from photos. Anchor unverified.**

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Independent judge: HELD, mean 2.8 (Massing 3.0, Openings 3.0, Features 2.5,
   Materials 2.5, Footprint 3.0); largest discrepancy = wraparound porch read
   as flat slabs on thin posts, not half-hip/tapered columns/diamond rail.
5. Fix round addressing judge fixes 1-5: true half-hip porch roofs (N+E) with
   dentil entablature, tapered square columns on piers, diamond X-rail bays,
   triangular entry pediment + plaque block, enclosed east porch windows,
   canted bay hip cap + lower side windows, rear half-hip porch, west exterior
   stair with pipe posts/rail/landing door, gable cornice returns, apex beams
   + diagonal braces, rafter tails, imbricated-shingle gable strips, larger
   pedimented dormers (east moved north of bay), stained-glass transom band,
   red-brick chimneys with corbel caps (accent recoloured; openings darken
   with it), stone-coloured foundation/decks. Candidate = stage 5,
   PENDING-REJUDGE. Regression/detail check: openings kept regular 1/1 rhythm,
   triple gable windows retained; porch/dormer/chimney/pediment silhouettes
   checked against Section 7 + photos; no unevidenced features added (plaque
   is a plain block, no lettering geometry).

## Palette / heights

3-storey house; eave 7.8 m, cross-gable ridge 11.2 m from photo proportions (Overture ML height 6.45 m is below eave, not used).

## Gaps

Exact main-block/porch split inside rectangle estimated; siding colour pale cream assumed from B/W photos (painted wood, colour not stated); imbricated shingles/transom/diamond rail are simplified bands/diagonals, not texture; west stair flight/landing position estimated from photo; fence/walkway/hitching pad not modelled. footprintProblem: none.

## Judge reviews

# 00001644 Morton Mansion — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos, README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 5a8633739f8bcf1bfc23baeb2cc329c4a4ae4b7dd12bc0919e0e9008130c0cab).

## Evidence summary
1903 three-storey wood-frame Late Victorian house at 425 Center St: steep cross-gabled asphalt roof (north front and west gables), cornice returns, triple gable windows, projecting apex with cross brace and exposed rafter tails, imbricated shingles, pedimented east/west dormers, partially enclosed wraparound north/east porch with half-hip roof, diamond-pattern rail, tapered square columns, dentil entablature and pediment over north entry, two-storey canted east bay (first floor inside porch), 1/1 sash and stained-glass transom, rear porch, west exterior stair to third storey, stone foundation. Named footprint accepted 11.1 m from NRHP point; rectangle includes porch strips and the main-block/porch split is estimated.

Identity flag: correct
footprintProblem: none

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 3.0 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.8 < 3.5 and Features/Materials < 3, although footprint fit is 3.0. Ship with honest quality noted; iterate.

## Largest discrepancy
The signature wraparound porch reads as flat dark slabs on thin posts with a sparse straight rail, not a half-hipped roof on tapered square columns with diamond-pattern cross-bracing, dentil entablature, enclosed east portion, and a triangular pediment over the north entry (modelled only as a trim box). This is the building's most distinctive feature and it is not recognisable as documented.

## Other discrepancies
- Gable apex braces, exposed rafter tails, cornice returns, and imbricated shingle gable/dormer cladding are absent; dormers are small generic forms.
- East bay is a boxy prism projecting through the porch rather than a canted two-storey bay integrated with the enclosed porch.
- Rear half-hip porch and the prominent west exterior stair to the third-storey entry, both photographed, are unmodelled.
- Chimneys render near-black/blue (dark accent material), not corbeled red brick; pale-cream siding is assumed from B/W photos and stone foundation is only a pale trim band.
- Window rhythm is approximate and uniformly black; stained-glass transom and sash subdivision do not read. Panelisation diagonals in the render are artifacts, not counted, but opening placement itself is only approximate.

## Fixes
1. Rebuild porch as a true half-hip roof with tapered square columns, diamond cross-braced rail panels, dentil entablature, enclosed east section, and triangular entry pediment.
2. Add gable cornice returns, apex brace/rafter tails, imbricated-shingle gable and dormer faces, and correct dormer proportions from photos.
3. Rework east bay as canted, integrated with porch enclosure; add rear porch and west exterior stair.
4. Make chimneys red brick with corbelled caps, foundation stone-coloured, and verify/flag siding colour; refine sash/transom openings per facade.
5. Re-render from north-front and east-side photo viewpoints for re-judge.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer), against README evidence summary, stage-3 judge above, `render.png` (NE, north front + east side), and `sculpt.py` geometry. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 c56760df1ef81bfbd628e4e3adfb85f2dbdd25f295a031c5f6c8070c00389de4). No NPS fetch needed; cached evidence sufficient.

Identity flag: correct
footprintProblem: none

Verified: named footprint at 425 Center St, 11.1 m from NRHP point; modelled extent (u approx. -8.05..8.15 incl. west stair/porch, v -10.5..10.55 incl. rear/north porches) fills the 16.2 x 21.1 m rectangle, so no material footprint problem. The main-block/porch/stair split inside that rectangle remains estimated from photos and the anchor is unverified, which caps Footprint at 3.0 rather than higher.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 3.0 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.3 < 3.5, although no category is below 3 and footprint fit is 3.0. Ship with honest quality noted; iterate.

## Largest remaining discrepancy
Materials/opening colour and surface striping: recolouring the shared accent to red brick made every sash/door render dark maroon rather than dark glass/painted sash, the stone foundation and porch decks render dark roof-grey/brown rather than stone, and pale-cream siding is still assumed from B/W photos. Compounding this, the imbricated-shingle gable strips and the north-facade siding lines run uninterrupted across the triple gable windows and other openings, so the signature gable detail reads as banding over the windows instead of cladding around them.

Improved vs stage 3 (mean 2.8 -> 3.3), per-fix:
1. Porch rebuild — improved materially: true half-hip N/E porch roofs, stepped tapered square columns on piers, X/diamond rail bays, dentil entablature, enclosed east porch with windows, and triangular north-entry pediment all read in the render; X-rail is a simplification of diamond pattern and the plaque is a plain block, acceptable at this scale.
2. Gable/dormer detail — partly improved: cornice returns, apex beams/braces, rafter tails and larger pedimented E/W dormers are present in geometry, but dormers merge into the dark roof in render and imbricated strips cross the triple windows (see above).
3. East bay / rear porch / west stair — improved: canted two-storey bay with hip cap integrated with enclosed porch, rear half-hip porch, and west exterior stair with landing/door are now modelled; bay front is still broad/flat and stair/rear-porch placement within the footprint strips is estimated.
4. Chimneys/foundation/sash — mixed: two red-brick chimneys with corbel caps now read correctly, but foundation/decks are dark not stone, openings turned maroon with the accent, and the stained-glass transom is only a dark band; sash subdivision still does not read.
5. Re-render — done from NE photo viewpoint; west stair/dormer and rear porch cannot be verified from this single view and rest on `sculpt.py`.

Regression/detail check: openings keep a regular 1/1 rhythm and triple gable windows are retained, not over-complicated in count; the over-complication is surface striping crossing openings. Silhouette details checked against evidence: porch half-hip/pediment, dormers, chimneys and bay cap are evidenced and present; no unevidenced feature added. Panelisation diagonals in the render are artifacts, not counted.

Next fixes:
1. Decouple opening/glass colour from brick accent (dark glass, painted sash/door), make foundation/decks stone-coloured, and verify or explicitly flag siding colour from a colour source.
2. Break imbricated/siding strips around gable and facade openings; lighten dormer faces/pediments so dormers read against the roof.
3. Add sash meeting-rail/transom subdivision at least on north/east fronts; render west and south views to verify stair, west dormer/gable and rear porch.
