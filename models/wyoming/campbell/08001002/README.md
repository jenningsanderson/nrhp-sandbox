---
nrhp_ref: 08001002
name: Gillette Post Office
state: wyoming
county: Campbell
city: Gillette
address: 301 S. Gillette Ave.
gers_id: c1ff7104-595c-4b58-9c43-38106a1af79f
status: finished
lon: -105.50353006923076
lat: 44.292031769230775
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001002
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.50353006923076
  lat: 44.292031769230775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000d80638ce37605ac0176c7e575f2546409645bcd037605ac0cd3747c263254640efcfa0fc38605ac0387870c1632546405a10cafb38605ac00f5b1f7b62254640fa04f5d239605ac07a9b487a622546408fc4cbd339605ac038a682e563254640759e67a23e605ac02669a3df63254640ecff779f3e605ac0dbf7a8bf5e254640b91567b139605ac0ed3488c55e2546401835a9b239605ac04c93ad896025464089c2781739605ac0e052848a60254640f502a21639605ac0edecd0555f254640d80638ce37605ac0176c7e575f254640
  bbox:
  - -105.5038229
  - 44.291954
  - -105.5034061
  - 44.2921111
publishable: true
held_reason: null
---

# 08001002 - Gillette Post Office

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE** (sculptor did not
judge own work).

## Evidence

- 1935 PWA five-bay red-brick Classical Revival post office, mostly one story with two-story west facade, flat roof, concrete foundation, sandstone trim; rectangular main block approx. 52 x 75 ft, east mailing vestibule 11 x 21 ft and 45 x 10 ft loading dock with cantilevered roof on six beams; asymmetrical entrance at left of facade, six concrete steps, double ten-lite doors, five-lite round-arch transom, triangular sandstone pediment with dentils, eight-over-eight windows with sandstone sills/keystones, four four-over-four second-story windows, sandstone cornice/coping, red brick chimney at rear.
- Photo: Nomination Text PDF embedded photos viewed (front looking NE at west facade; rear loading dock): dark red brick, flat parapet roof, taller facade block, white-trimmed tall windows, east dock canopy.
- Evidence quality: digitized Text with embedded photos; Photos PDF is 1.9 KB placeholder (not digitized separately).

## Match decision

No candidates in matches file: NRHP point (-104.9075, 44.4607) is ~50 km NE of 301 S. Gillette Ave. Rematched in the coordinator's raw Overture 2026-12-16.0 tiles to c1ff7104 named exactly 'Gillette Post Office' v2 at the address: main block 24.0 x 17.4 m (documented 75 x 52 ft = 22.9 x 15.8 m, footprint slightly generous) plus east loading-dock projection, flat roof_shape, height 5.85 m. Name+address+size+plan convergence; footprintProblem: none material beyond ~1.5 m plan generosity, anchor unverified.

## Stages

1. Massing: principal volumes/roof forms rooted in the Overture footprint (see sculpt.py Stage 1).
2. Openings/features: documented bays, doors, windows and identity features (Stage 2).
3. Materials/refinement: bands, trim, steps, chimneys/porches and palette (Stage 3 = candidate).

## Palette / heights

Red common-bond brick, sandstone trim/coping, dark flat roof, white door/window trim (accent dark glazing). Eave 4.8 m, facade parapet 7.4 m (Overture height 5.85 m is between the two).

## Gaps / held concerns

- Anchor unverified (footprint ring vertex-mean); see match decision for footprint-fit evidence and any footprintProblem for the coordinator's index.
- Detail beyond the evidence above is approximated at model scale; judge to assess.

5. Stage-5 fix round (2026-12-30, addressing independent judge HELD 3.20): rebuilt east end as documented — 11x21 ft mailing vestibule (3.4x6.4 m) plus OPEN 45x10 ft concrete dock platform (13.7x3.0 m, 0.9 m high, no side walls) under cantilevered canopy on six posts standing on the platform; two double doors + 6/6 windows on vestibule faces and 6/6s on exposed main east wall (Section 7). North/south elevations now six regular 8/8 each plus facade-end second-story 4/4 each side. Entry pediment is now triangular; chimney moved to rear east/south-end position in rear photo; sandstone bands narrowed/subdued. Regression check: openings remain regular rectangles, no unevidenced complexity; render X/diagonal shading is triangulation artifact, not geometry. Status: **pending-rejudge**.

## Judge reviews

# Independent judge review — 08001002 Gillette Post Office

- **Agent role: independent judge** (not the sculptor; separate critical pass per repo `SKILL.md` judge loop, stage-3 candidate scored unchanged).
- Date: 2026-12-30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
- Evidence: Nomination Text PDF Section 7 read in full (Photos PDF is a 1.9 KB placeholder; embedded Text photos viewed: west front streetscape, east rear/loading dock). Render.png viewed (SE/rear three-quarter).

## Scores

| Category | Score |
|---|---|
| Massing / roof | 3 / 5 |
| Openings / bays | 3 / 5 |
| Features | 3 / 5 |
| Materials / color | 4 / 5 |
| Footprint fit | 3 / 5 |
| **Mean** | **3.20 / 5** |

**Verdict: HELD** (mean 3.20; does not meet the pass bar above). Model ships with quality noted either way; below-bar triggers a fix round + independent re-judge.

## Identity check (separate from geometry)

CONFIRMED (not assumptive): Overture footprint c1ff7104 is named exactly 'Gillette Post Office' at 301 S. Gillette Ave.; name+address+plan converge. The NRHP locator point ~50 km NE is erroneous and must not be used for placement — that is a point error, not an identity doubt. Anchor unverified.

## Largest discrepancy

The east loading dock is modelled as a solid walled block (8.8 x 14.9 m to 3.1 m) under a canopy. Section 7 and the rear photo show an 11 x 21 ft mailing vestibule plus an OPEN 45 x 10 ft concrete dock covered by a cantilevered roof on six beams — the open, canopied dock is the rear elevation's defining feature and the model fills it in.

## Category notes

- Massing: two-story west facade strip + one-story flat-roofed main block reads correctly; main block 24.0 x 17.4 m is ~1.1-1.6 m generous vs documented 52 x 75 ft (15.8 x 22.9 m). Flat roof is genuinely flat in the GLTF (panel-seam diagonals in the render are not a hip).
- Openings: west five-bay asymmetry (entrance at north/left, four 8/8 below four 4/4) is correct and regular. But north and south elevations get only 4 windows each vs six 8/8 documented on each, and the second-story 4/4 near the facade on north/south is missing.
- Features: pediment is a plain box, not triangular with dentils; plaque, six steps, chimney present. Chimney sits on the south slope area rather than at the far east/rear as described/photographed.
- Materials: red brick + sandstone trim/coping + dark flat roof is the right palette; cream bands are broader/brighter than the sandstone courses in the photos.

## Regression / detail check

Window/opening geometry is regular rectangles with a consistent bay rhythm in every elevation — no irregular overlapping windows and no complexity added without evidence in the openings themselves. The white X/triangle shading inside windows and the diagonal seams on flat roofs in `render.png` are panelization/render triangulation artifacts, verified against GLTF vertex heights, not geometry regressions. Silhouette details (pediments, dormers, chimneys, awnings, plaques, eagle/quoins where present) were checked individually against the nomination text and photos; discrepancies are named above rather than smoothed over.

## Specific fix instructions for the next round

1. Rebuild the east end as vestibule (3.4 x 6.4 m) + open dock platform (13.7 x 3.0 m) with cantilevered canopy on six beams/posts and no dock side walls; put the double doors + 6/6 windows on the vestibule faces.
2. Add the missing north/south windows to reach six 8/8 per side plus the facade-end second-story 4/4 on each side, keeping the regular bay rhythm.
3. Make the entry pediment triangular; move/verify the brick chimney to the rear (east) position in the photo; tone the sandstone bands down.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), 2026-12-30. Evidence re-checked: nomination Section 7 (or substitute/no-digitized status where applicable), cached photos, render.png, and sculpt.py geometry where render triangulation/painter artifacts were in question. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
| Massing / roof | 3.5 |
| Openings / bays | 4 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3 |
| Mean | 3.50 |

Verdict: PASS

## Largest remaining discrepancy

The plan is still oversized and the dock canopy is over-scaled: the main block is modelled 24.0 x 17.4 m against the documented approx. 52 x 75 ft (15.8 x 22.9 m), and the canopy is a 7.1 x 14.5 m slab reaching back over the vestibule to the main east wall, whereas Section 7 / the rear photo show a cantilevered roof over the 45 x 10 ft dock. The open dock, six posts, vestibule doors/6/6s, six 8/8s per side plus facade-end 4/4s, triangular pediment and rear (south-east) chimney are now correct in sculpt.py (render diagonals/X-shading are triangulation artifacts, verified against the flat-roof boxes in code), but brick remains saturated and dentils/keystones/lamp are absent. This is a borderline pass, not a comfortable one.

Identity flag: CONFIRMED — Overture footprint named 'Gillette Post Office' at 301 S. Gillette Ave.; the ~50 km NRHP locator-point error is not an identity doubt. Anchor unverified.

Fix round vs round 1: IMPROVED (3.20 -> 3.50); the round-1 largest discrepancy (solid dock block) is genuinely fixed, with no regression in opening regularity.
