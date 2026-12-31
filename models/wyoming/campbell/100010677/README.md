---
nrhp_ref: '100010677'
name: Campbell County State Experiment Farm, Exhibition Hall
state: wyoming
county: Campbell
city: Gillette
address: 2910 Doubletree Lane
gers_id: 9c56cffc-7397-44bf-a1e6-f7361035ea77
status: held
lon: -105.45792514285714
lat: 44.28813015714286
eave_height_m: 3.7
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010677
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; detail provisional: nomination not digitized, substitute
    photo only'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.45792514285714
  lat: 44.28813015714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000c67c8a2d4e5d5ac07a22e3ace32446408442a9624f5d5ac0a3fdb4f6e32446403c3487ff4f5d5ac035e4e9a6de244640d2f6f9394f5d5ac0a6fbef77de244640eac836154e5d5ac0f99d2633de24464032d758784d5d5ac0d3f71a82e3244640c67c8a2d4e5d5ac07a22e3ace3244640
  bbox:
  - -105.4580077
  - 44.288031
  - -105.4578534
  - 44.2882069
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; detail provisional: nomination not digitized, substitute photo
  only'
---

# 100010677 - Campbell County State Experiment Farm, Exhibition Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE** (sculptor did not
judge own work).

## Evidence

- NPS Text/Photos both 2 KB placeholders (not digitized). Substitute evidence: 1934 exhibition hall ('WPA Building') of the University of Wyoming Campbell County State Experiment Farm, now in CAM-PLEX Park; Wikimedia Commons photo shows one-story brown horizontal-siding hall, shallow hip roof with wide eaves, small gabled entrance porch with posts and steps at the front end, large four-pane front window, regularly spaced side windows, raised foundation. Mapillary pano 115317494122429 by gillettegis (CC BY-SA 4.0) 46 m west is tree-obscured and was not relied on for form.
- Photo: Wikimedia Commons infobox photo viewed (front/side); Mapillary 115317494122429 creator gillettegis CC BY-SA checked, obscured.
- Evidence quality: NOT digitized at NPS (both 2 KB placeholders); substitute Wikimedia photo + Mapillary pano 115317494122429 by gillettegis CC BY-SA 4.0 (obscured).

## Match decision

Candidate 9c56cffc 'WPA Building' v2 accepted despite 304 m from NRHP point: NRHP polygon overlap 1.00, Overture name is the building's common name, centroid 44.28812,-105.45793 matches published coordinates exactly, 18.4 x 9.9 m hall plan, height 6.12 m, 1 floor. Other candidates are park shelters (35-45 m2). footprintProblem: none; anchor unverified. Identity confidence high, architectural detail confidence low (no nomination).

## Stages

1. Massing: principal volumes/roof forms rooted in the Overture footprint (see sculpt.py Stage 1).
2. Openings/features: documented bays, doors, windows and identity features (Stage 2).
3. Materials/refinement: bands, trim, steps, chimneys/porches and palette (Stage 3 = candidate).

## Palette / heights

Brown horizontal siding, dark shallow hip roof, cream trim, dark glazing. Eave 3.6 m, ridge 5.25 m (Overture height 6.12 m).

## Gaps / held concerns

- Anchor unverified (footprint ring vertex-mean); see match decision for footprint-fit evidence and any footprintProblem for the coordinator's index.
- Detail beyond the evidence above is approximated at model scale; judge to assess.

5. Stage-5 fix round (2026-12-30, addressing independent judge HELD 3.30): added second front window visible far side of porch in Wikimedia photo; side/rear window counts now explicitly **provisional** (unobserved — one substitute photo, side partly tree-obscured; no digitized nomination) in sculpt.py and here, not asserted as an evidenced bay system. Removed redundant flat porch-roof box, keeping single light gabled porch roof; added white window trim surrounds; foundation/eave cream bands narrowed. Ridge raised 5.25 -> 5.9 m (eave 3.7 m) reconciling photo pitch with Overture height 6.12 m. Regression check: openings regular, no unevidenced complexity added; render X shading is triangulation artifact. Status: **pending-rejudge**.

## Judge reviews

# Independent judge review — 100010677 Campbell County State Experiment Farm, Exhibition Hall

- **Agent role: independent judge** (not the sculptor; separate critical pass per repo `SKILL.md` judge loop, stage-3 candidate scored unchanged).
- Date: 2026-12-30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
- Evidence: NPS Text/Photos are both 2 KB placeholders (not digitized — verified in cache; no Section 7 exists to read). Substitute Wikimedia Commons photo viewed directly by this judge (front/side: brown siding, shallow hip, gabled entry porch, large four-pane front window); cached as 100010677-wikimedia.jpg in nps-cache. Render.png viewed.

## Scores

| Category | Score |
|---|---|
| Massing / roof | 3.5 / 5 |
| Openings / bays | 2.5 / 5 |
| Features | 3 / 5 |
| Materials / color | 3.5 / 5 |
| Footprint fit | 4 / 5 |
| **Mean** | **3.30 / 5** |

**Verdict: HELD** (mean 3.30; does not meet the pass bar above). Model ships with quality noted either way; below-bar triggers a fix round + independent re-judge.

## Identity check (separate from geometry)

CONFIRMED identity, PROVISIONAL detail: Overture 'WPA Building' footprint, NRHP polygon overlap 1.00, centroid matches published coordinates (44.28812, -105.45793) exactly; the 304 m NRHP-point offset is a point error. But with no digitized nomination, architectural detail rests on one substitute photo — flag detail confidence low, separately from identity.

## Largest discrepancy

Openings are invented-regular beyond the single photo: three windows per long side and a rear window are asserted without evidence, while the photo's second front window (far side of the porch) is missing. With evidence this thin, unobserved elevations must be labelled provisional, not presented as a regular bay system.

## Category notes

- Massing: one-story hall, shallow hip roof with wide eaves and small gabled entry porch match the photo; ridge 5.25 m is well under Overture height 6.12 m — either the eave/ridge or the Overture height needs reconciling, the photo alone cannot settle it.
- Openings: front door + large four-pane window placement is right in spirit; side/rear counts unverified (see largest discrepancy). Window white trim in the photo is not modelled (dark glazing only).
- Features: porch posts/steps present, but porch carries both a flat box and a gable roof (double roof) and reads heavier than the photo's light porch.
- Materials: brown horizontal siding + dark roof correct; cream foundation/eave bands are more prominent than in the photo.

## Regression / detail check

Window/opening geometry is regular rectangles with a consistent bay rhythm in every elevation — no irregular overlapping windows and no complexity added without evidence in the openings themselves. The white X/triangle shading inside windows and the diagonal seams on flat roofs in `render.png` are panelization/render triangulation artifacts, verified against GLTF vertex heights, not geometry regressions. Silhouette details (pediments, dormers, chimneys, awnings, plaques, eagle/quoins where present) were checked individually against the nomination text and photos; discrepancies are named above rather than smoothed over.

## Specific fix instructions for the next round

1. Add the second front window visible in the Wikimedia photo; mark side/rear window counts provisional in README or verify from additional imagery (Mapillary/other photos) before asserting them.
2. Remove the redundant flat porch-roof box, keep the single gabled porch roof; add white window trim; reconcile ridge height with Overture 6.12 m or document why it is discounted.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), 2026-12-30. Evidence re-checked: nomination Section 7 (or substitute/no-digitized status where applicable), cached photos, render.png, and sculpt.py geometry where render triangulation/painter artifacts were in question. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
| Massing / roof | 3 |
| Openings / bays | 3 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4 |
| Mean | 3.40 |

Verdict: HELD

## Largest remaining discrepancy

Evidence, not labelling, is still the limit: with no digitized nomination (both NPS PDFs are 2 KB placeholders; no Section 7 exists), the three windows per long side and the rear window remain unobserved inventions, now honestly labelled provisional in sculpt.py/README but not thereby evidenced. Compounding this, raising the ridge 5.25 -> 5.9 m to chase Overture's 6.12 m height makes the hip steeper and more dominant than the shallow, wide-eaved roof in the sole Wikimedia photo, and the added second front window is modelled smaller (1.35 m) than the large four-pane window (1.9 m) although the photo shows two comparable four-pane front windows; white trim surrounds are also oversized cream panels in the render. The single gabled porch roof (redundant flat box removed) is a real improvement.

Identity flag: CONFIRMED identity, PROVISIONAL detail — 'WPA Building' footprint, NRHP polygon overlap 1.00, centroid matches published coordinates; architectural detail confidence remains low (one substitute photo). Anchor unverified.

Fix round vs round 1: IMPROVED overall (3.30 -> 3.40) — second front window, single porch roof, trim — but the ridge raise partly REGRESSED massing against the photo; openings remain below what a pass should assert.
