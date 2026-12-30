---
nrhp_ref: '79002608'
name: College Inn Bar
state: wyoming
county: Converse
city: Douglas
address: 103 N. 2nd St.
gers_id: fffbeebc-b6f5-4d4e-9656-96e58b54a328
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; merged footprint; bar strip position estimated, anchor unverified
lon: -105.3850181
lat: 42.7597306
eave_height_m: 7.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002608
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
    iteration continues; merged footprint; bar strip position estimated, anchor unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3850181
  lat: 42.7597306
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000d48041d2a7585ac0a0820d993c614540abd9b91fa6585ac0b7c4db943c614540b497c860a0585ac0ff8a46883c6145405578865fa0585ac0ce00721d3e614540901a6e1ba1585ac0f87f1f1f3e614540d1dbe918a1585ac0321ccf6740614540eeee5c73a2585ac0f15a536a40614540b94ec873a2585ac0a405c314406145408d7bf31ba6585ac07481261d40614540c31b881ba6585ac0df4b868840614540ecc20fcea7585ac0c709b88c40614540aa0194d0a7585ac0da38622d3e614540d48041d2a7585ac0a0820d993c614540
publishable: false
---

# 79002608 - College Inn Bar

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD (stage 3) — stage 5 PENDING-REJUDGE**.

## Evidence

Nomination description + Photos PDF viewed: 1906, rectangular 2-storey red-brick building with cut-stone trim and gable roof, 25 ft wide (standard downtown lot) x 100 ft street-to-alley; west front photo shows arched storefront with COLLEGE INN BAR sign, upper paired windows, pedimented parapet, projecting signs, plain south wall to alley, lighter neighbour building to north. Interiors not modelled.

## Match decision

REASSIGNED + MERGED: NRHP-point candidates are merged blocks east (865.6 m2 at 1.9 m, 1612.1 m2 at 4.1 m) contradicting 25x100 ft; named Overture footprint 'College Inn Bar' fffbeebc 86.8 m west accepted on name+address (west edge on 2nd St frontage, 103 N 2nd). **footprintProblem: merged/provisional - outline 37.1x13.5 m (440.4 m2) vs stated 7.6x30.5 m (232 m2); principal southern 25-ft strip x 100 ft modelled per photo (south alley wall), northern merged neighbour and east rear remainder unmodelled; strip position estimated, anchor unverified.**

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate was stage 3 (HELD); see Stage 5 below.

## Palette / heights

2-storey bar, eave 7.6 m, gable/pediment top 9.3 m from photo (Overture ML height 5.54 m below eave, not used).

## Gaps

Principal-strip position inside merged outline estimated from photo/dimensions, not surveyed; rear extent/roof behind pediment approximated; sign lettering as bands; interiors not modelled.

## Stage 5 fix round (HELD stage-3 mean 2.6, PENDING-REJUDGE)
Judge largest discrepancy (merged footprint, strip position estimated, footprintProblem: too-big) unresolved from cached evidence — flag kept honest, FOOTPRINTS unchanged, northern merged neighbour/east remainder still unmodelled. Fixes: west front rebuilt — paired upper windows (two pairs) with cut-stone lintels/sills/decorative panels, glass-block flanks, recessed central door, arched sign band, two stacked projecting blade signs, stone quoins/cornice, shallow pediment as gable end with central panel (rectangular block removed); unevidenced south-wall windows REMOVED (plain to alley as photographed), north party-wall windows removed, rear upper window removed (back door kept per text). Regression/detail check: regular paired rhythm, no dormers/chimneys invented, sign lettering still bands. Render is renderer's fixed isometric from rear/south (plain south wall visible); west front not visible in it. Candidate = stage 5 = rounds/stage-5.gltf (hash-identical, verified fresh no-arg run).

## Judge reviews

# 79002608 College Inn Bar — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination description and photos, README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 35e302a449e5c3bb6ceab2ca4d0168ea9b5072f48b8ac16275e67835abeaca9d).

## Evidence summary
1906 rectangular two-storey red-brick building with cut-stone trim and gable roof, 25 ft wide x 100 ft street-to-alley; west front with large arched COLLEGE INN BAR storefront, glass-block flanks, paired upper windows, pedimented parapet, projecting signs, plain south wall to alley, lighter neighbour to north. Match reassigned to named footprint whose merged outline is 37.1 x 13.5 m (440.4 m2) versus stated 7.6 x 30.5 m (232 m2); only an estimated southern 25-ft principal strip is modelled, northern merged neighbour and east rear remainder unmodelled, anchor unverified.

Identity flag: merged
footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.6 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.6 < 3.5, Openings/Features/Footprint < 3. A merged/reassigned footprint with estimated strip position must not pass on component appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
Footprint identity: the modelled strip has the documented 25 x 100 ft dimensions, but its position inside a merged outline nearly twice the stated area is estimated, not surveyed, and the rest of the named footprint is unmodelled. Placement on the map may therefore be offset from the real bar even though the strip proportions are right.

## Other discrepancies
- West front is a single dark arch with blank sign boxes: glass-block flanks, recessed doors, arched sign lettering band, and projecting sign shapes from the photo are not reproduced.
- Upper front windows are three generic slits rather than the photographed paired windows with stone trim; pediment is a rectangular block, not the shallow pedimented parapet profile.
- South wall, described/photographed as plain to the alley, is given three upper windows and a lower window without evidence.
- Cut-stone trim is reduced to continuous bands; rear roof form behind the parapet is approximated.

## Fixes
1. Verify principal-strip position within the merged outline against imagery/parcel frontage on 2nd St and the south alley wall; record offset evidence or rematch/split footprint.
2. Rebuild west front: arched storefront with glass-block flanks, recessed entry, sign band and projecting signs, paired upper windows with stone trim, shallow pediment profile.
3. Remove or evidence south-wall windows; keep south elevation plain as photographed.
4. Re-render from west-front photo viewpoint for re-judge.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached nomination description and photos, README, render.png, and sculpt.py geometry (render is fixed isometric from rear/south showing the plain south wall; the west front is hidden in it and was verified in sculpt.py). `candidate.gltf` verified md5-identical to `rounds/stage-5.gltf` (7bdb7b263f6c8e6db62fc07d59104775).

Identity flag: merged
footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.8 < 3.5 and Footprint 2.0 < 3 (no other category below 3). A merged/reassigned footprint with estimated principal-strip position must not pass on component appearance.

## Largest remaining discrepancy

Footprint identity, unchanged from stage 3: the modelled strip has the documented 25 x 100 ft dimensions, but its position inside a merged outline nearly twice the stated area (440.4 m2 vs 232 m2) is estimated, not surveyed; the northern merged neighbour and east rear remainder are unmodelled and the anchor is unverified. Placement on the map may therefore be offset from the real bar even though the strip proportions and west front now read correctly.

Improved vs stage 3 (mean 2.6 → 2.8), no regression in massing/footprint. Per-fix assessment:
- Paired upper windows (two pairs) with cut-stone lintels/sills/decorative panels: present in sculpt.py at regular paired positions with trim lintels, sills, and panels below, matching the west-front photo; verified in geometry since the render hides the west front.
- Glass-block flanks, recessed central door, arched sign band: glass-block accent flanks and arched storefront with sign band present; the door is on the same plane as the arch (recess depth not really modelled) and sign lettering remains a blank band.
- Two stacked projecting blade signs: present at the north end of the west front, blank accent boxes as before — form/placement improved, lettering absent.
- Stone quoins/cornice: quoins at both west corners and cornice trim present; quoins are a plausible reading of the photo's corner trim, not separately documented in text.
- Shallow pediment as gable end with central panel, rectangular block removed: gable-end triangle with central trim panel present; at eave 7.6 m to total 9.3 m over a 7.6 m width the pediment reads steeper than the shallow pedimented parapet in the photo, and rear roof form behind it remains approximated.
- Unevidenced south-wall windows removed (plain to alley), north party-wall windows removed, rear upper window removed (back door kept): verified in sculpt.py — south and north walls have no openings, east wall has only the back door, matching photo/text. This is the clearest fidelity gain.
- Residual: continuous trim bands (cornice, mid, base) wrap all elevations including the plain south wall, adding horizontal trim the photo does not show there; minor.

Regression/detail check: regular paired bay rhythm on the west front, no dormers/chimneys invented, no irregular/overlapping windows, silhouette is a plain gable/pediment with blade signs (no spire/finial/statue confusion). Complexity added is photo-based; the only unevidenced additions are the wrapping trim bands and blank sign lettering noted above.

Next fixes if HELD:
1. Verify principal-strip position within the merged outline against imagery/parcel frontage on 2nd St and the south alley wall; record offset evidence or rematch/split the footprint — only then reconsider Footprint score/verdict.
2. Shallow the pediment profile toward the photographed parapet, model door recess depth, and drop or evidence the trim bands on the plain south wall.
3. Re-render from the west-front photo viewpoint for re-judge.
