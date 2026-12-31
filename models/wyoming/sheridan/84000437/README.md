---
nrhp_ref: '84000437'
name: Big Red Ranch Complex
state: wyoming
county: Sheridan
city: Ucross
address: Off U.S. 14/16
gers_id: 5d89457f-4b9e-473d-8043-a733bdcfd3aa
status: held
lon: -106.52713766666666
lat: 44.56508083333333
eave_height_m: 6.3
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000437
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; complex-partial: contributing ornate outhouse unmodelled;
    east porch projects east of outline, anchor unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.52713766666666
  lat: 44.56508083333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000700000088855ad3bca15ac0d367075c574846404b395fecbda15ac0d367075c57484640ab4198dbbda15ac0e31934f44f4846401d1d5723bba15ac0b39597fc4f484640d656ec2fbba15ac069e55e60564846409fc728cfbca15ac069e55e605648464088855ad3bca15ac0d367075c57484640
  bbox:
  - -106.527217
  - 44.56494
  - -106.527047
  - 44.565166
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: contributing ornate outhouse unmodelled; east
  porch projects east of outline, anchor unverified'
---

# 84000437 - Big Red Ranch Complex

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round);
candidate hash = stage-5 hash (verified). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the evidence below. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 + Specific Features read; Jan 1983 Photos viewed (house from E/SE/S, outhouse, barn distance). 1882 two-storey 5,000 sq ft plain Victorian frame house, red clapboard, predominantly hipped wood-shingle roof, three wood porches (west front 22x7 ft, south 22x7 ft, east at north end 17x7 ft), four internal brick chimneys, 7x3 ft 4/4 first-floor and 5x3 ft 2/2 second-floor windows with per-elevation counts, NW kitchen/post-office wing leg.

## Match decision / footprintProblem

Chosen 5d89457f (304.6 m2, polygon-overlap 0.46, v4): only candidate at house scale; body + west/south porch strips fill its 13.2x21.7 m main rectangle and NW leg. Rejected fbaba684 (104.6 m2), d72a0db0 (73.5 m2), 2957f3cc (132.2 m2) as too small for a 5,000 sq ft two-storey house, and 5feca3bd (465.7 m2, 21.2x22.3 m) as the documented 70x66 ft barn. footprintProblem: east porch (documented 17x7 ft) projects east of the outline; identity complex-partial, anchor unverified. Coordinator: record footprintProblem/complex-partial in index.

## Stages

1 massing: main body, hipped roof, NW wing, three porches with columns, four chimneys. 2 openings: Specific Features window counts/sizes per elevation, three doors. 3 materials/refinement: foundation band, white corner boards, eave brackets, porch steps. Candidate = stage 5, HELD pending rejudge.

5 fix round (judge largest discrepancy + fixes 2,4,5): NW intersecting
gable-front wing raised to full two-storey height (eave 6.3 m, ridge
8.55 m, paired west-gable windows + attic window) instead of the low
stage-3 leg, per Jan 1983 west-front photo; east porch kept at
documented 17x7 ft projecting east of the outline (footprintProblem
wrong-shape recorded, not shrunk to fit); porch column/pilaster counts
corrected (west 4 columns, south 4 columns + 2 pilasters + 3 brick
steps, east 2 columns + 1 pilaster + 2 brick steps), wood decks and
fascias; west/south/east doors moved clear of counted windows; 4/4
sash bars added to 7 ft windows vs 2/2 on 5 ft windows, south upper
2x 7 ft + 3x 5 ft on a regular rhythm; chimneys regrouped on the main
ridge line + wing junction; unsupported eave brackets and white corner
boards removed; wood-shingle roof tone lightened. Regression/detail
check: window counts per Specific Features retained, openings regular,
no dormers/unevidenced ornament added, silhouette = hipped main +
full-height gable wing + 4 chimneys as photographed. Contributing
outhouse NOT modelled: its SE-yard position is not evidenced precisely
enough to place on the map, so complex-partial + HELD stand.

## Palette / heights

Red clapboard, dark wood-shingle roof, brick chimneys/doors, white porch columns/trim. Eave 6.3 m, ridge 8.9 m, chimneys 9.55 m.

## Gaps

Contributing ornate outhouse (SE yard, position unevidenced) and
non-contributing barn unmodelled (complex-partial). Wing extent
(v=3.6..9.41) and chimney positions photo/footprint-inferred;
kitchen/post-office leg identity uncertain; east porch outside the
outline (footprintProblem wrong-shape), anchor unverified.

## Judge reviews

# 84000437 Big Red Ranch Complex — Stage 3 Judge

Independent judge: I was not the sculptor. This is a separate critical review of the unchanged stage-3 candidate against the nomination and photographs. `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (`cmp` clean). Triangulated panel lines and bow-tie window shading in `render.png` were treated as render/panelisation artifacts, not geometry; `sculpt.py` was checked to confirm actual dimensions and placements.

Identity flag: complex-partial
footprintProblem: wrong-shape

## Evidence summary

Section 7 and Specific Features describe an 1882, two-storey, 5,000 sq ft plain Victorian frame house in red clapboard with a predominantly hipped wood-shingle roof, three wood porches (west front and south, each about 22×7 ft; east at the north end, 17×7 ft), four internal brick chimneys, tall 7×3 ft 4/4 first-floor windows and 5×3 ft 2/2 second-floor windows with per-elevation counts, and a kitchen/post-office addition. The nominated complex also includes the contributing ornate frame outhouse in the southeast yard; the altered barn is described as non-contributing/not part of the nominated property. January 1983 photographs show the house from east/southeast/south, the outhouse, and the barn at distance; a prominent gable-front wing intersects the hipped main block in the closer views. The README/sculpt record the chosen 304.6 m² outline, rejection of smaller neighbours and of the 465.7 m² barn candidate, an unverified anchor, and that the east porch projects east of the outline.

## Scores

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.8 is below 3.5; Massing, Features and Footprint are below 3; footprint fit 2.5 is below the required 3. The contributing outhouse is unmodelled and the outline does not contain the documented east porch, so component appearance cannot pass this model. It still ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest discrepancy

The model reads as one long, monolithic hipped block (11.1×19.6 m main walls) with a low subordinate northwest gabled leg, whereas the photographs show a more articulated house in which a full-height gable-front wing intersects the hipped block and breaks up the silhouette. The northwest wing in `sculpt.py` is only 4.6 m to eave / 6.0 m to ridge against the main 6.3 m eave, and in the render it is largely swallowed by the main roof, so the principal massing relationship is wrong.

## Other discrepancies

- The contributing ornate outhouse is absent; the model is therefore only the principal house, not the nominated complex as described.
- The east porch (documented 17×7 ft, two columns and a pilaster, two brick steps) is modelled projecting east of the Overture outline, and the south porch deck also extends beyond the main wall line; the outline shape does not account for all three documented porches.
- Porch roofs are thin dark shed planes on sparse columns with pale decks; they do not convincingly reproduce the independent wood porch roofs, column/pilaster rhythm, or brick steps in the photographs. East porch uses three columns rather than two columns plus a pilaster.
- Window counts follow Specific Features in code, but doors on the west and south elevations sit immediately against/overlapping the regular window rhythm, and the dark undivided window planes give no readable 4/4 versus 2/2 sash pattern or white trim.
- Four chimneys are present, but their positions are asserted rather than demonstrated from the photographs, and one chimney emerges awkwardly through the main roof slope in the render.
- Eave brackets and white corner boards are added without clear nomination/photo support; foundation and porch decks are an undifferentiated pale trim colour.
- Red clapboard, dark shingle roof, brick chimneys and white porch columns are broadly right, hence the higher Materials score, but the red is flat and the roof reads near-black rather than wood shingle.

## Fixes

1. Rework massing from the photographs: make the intersecting gable-front wing full two-storey height with its own eave/ridge relationship to the hipped block, instead of a low leg appended to a rectangular block.
2. Resolve the outline/porch conflict explicitly: either rematch/re-derive the footprint so west, south and east porches sit in their documented positions, or keep the honest footprint score below 3 and record why the east porch lies outside it. Do not shrink documented porches to fit a wrong outline.
3. Model the contributing outhouse as a separate small resource in the southeast yard (decorative shingles, three-hole frame form), or keep the complex-partial flag and HELD verdict.
4. Rebuild porches with correct column/pilaster counts, independent roof thickness/pitch, and brick steps; move west/south doors so they do not collide with counted windows.
5. Give windows readable sash divisions and trim distinguishing 7×3 ft 4/4 first-floor from 5×3 ft 2/2 second-floor units; verify chimney positions against photographs and remove unsupported brackets/corner-board emphasis.

## Re-judge (stage 5)

Independent critical re-judge: I was not the sculptor/fixer. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 `9e71330bbc3fc92b1e3a5f4160849d3e9be448f4fb619f4860562d355bc13bb7` for both) and differs from stage 3. Re-read Section 7/Specific Features and the January 1983 photographs in the cached NPS evidence, plus README, `sculpt.py`, and `render.png`; triangulated panel lines/bow-tie window shading in the render were treated as panelisation artifacts, with dimensions checked in code.

Identity flag: complex-partial
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.0 |

Verdict: HELD

Pass-bar assessment: fails. Mean 3.0 is below the required 3.5 and footprint fit 2.5 is below the required 3 (no category other than Footprint is below 3). This is a complex-partial model — the contributing ornate outhouse is still unmodelled, the documented east porch still projects east of the outline, and the anchor is unverified — so it must not pass on the principal house's improved appearance. It ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest remaining discrepancy

The nominated complex is still incomplete and mis-rooted in plan: only the principal house is modelled, the contributing three-hole ornate outhouse in the southeast yard is absent, and the 17×7 ft east porch sits outside the chosen outline. Until the outhouse is placed from evidence (or its absence remains an explicit complex-partial hold) and the outline/porch conflict is resolved, neither identity nor footprint fit can reach the pass bar, however much the house itself improved.

Improved/regressed vs stage 3: improved overall, mean 2.8 → 3.0, with no category regressing (Massing 2.5→3.0, Openings 3.0→3.0, Features 2.5→3.0, Materials 3.5→3.5, Footprint 2.5→2.5). Per-fix assessment: (1) Full-height gable-front NW wing — substantially fixed: eave 6.3 m/ridge 8.55 m with paired west-gable windows now breaks the hipped silhouette as photographed, though its extent (v=3.6..9.41) and kitchen/post-office identity remain inferred and it is largely swallowed behind the main hip in the southeast render; the main block still reads as a long monolith. (2) Outline/porch conflict — not fixed, honestly retained: east porch kept at documented size outside the outline, footprint score correctly held below 3. (3) Contributing outhouse — not done; complex-partial/HELD correctly retained. (4) Porches — improved: west 4 columns, south 4 columns + 2 pilasters + 3 brick steps, east 2 columns + 1 pilaster + 2 brick steps, wood decks/fascias, and doors moved clear of counted windows; porch roofs remain thin shed planes on sparse columns. (5) Windows/chimneys/ornament — partly fixed: 4/4 sash bars on 7 ft units vs 2/2 on 5 ft units, south upper rhythm regularised, unsupported eave brackets/white corner boards removed, roof tone lightened from near-black, chimneys regrouped on the ridge/wing junction; but chimney positions remain photo-inferred, only three of the four documented doors are modelled, the northeast-porch/post-office window alterations in Specific Features are not distinctly represented, and the 2×3 ft attic window is placed on the wing's west gable face whereas the text puts it on the north side.

Regression/detail check: no regression found. Window counts/sizes per Specific Features are retained and regular (no irregular overlapping openings), doors no longer collide with the window rhythm, no dormers or unevidenced ornament were added, and the silhouette — hipped main block, full-height intersecting gable wing, four brick chimneys, three porches — matches the photographs better than stage 3. Remaining detail defects are the misplaced attic window, missing fourth door/northeast-porch windows, and thin porch roofs noted above.

Next fixes if HELD: (1) Model the contributing outhouse in the southeast yard from evidenced position/form, or keep complex-partial HELD explicitly. (2) Resolve the footprint so all three documented porches sit within a verified outline (rematch/re-derive; do not shrink porches), and verify the anchor. (3) Correct the attic window to the north elevation, add the fourth door and the northeast-porch/post-office windows per Specific Features, and verify chimney positions against the photographs. (4) Give porch roofs convincing independent thickness/pitch and column/pilaster substance.
