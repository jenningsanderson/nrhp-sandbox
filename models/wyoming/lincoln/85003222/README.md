---
nrhp_ref: '85003222'
name: Rock Church
state: wyoming
county: Lincoln
city: Auburn
address: Second W and First S Sts.
gers_id: e3ec77a7-bfe3-43d3-86a9-523e5c8245b0
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; provisional: outline 3.5x documented area, likely merged footprint'
lon: -111.00166755000001
lat: 42.791596600000005
eave_height_m: 3.4
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003222
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 2.5
  - 1.5
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; provisional: outline 3.5x documented area, likely
    merged footprint'
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -111.00166755000001
  lat: 42.791596600000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000064100eac19c05bc0dba6785c546545402da924fc1cc05bc04cec9051546545400f4b5ef81cc05bc018f9abb65165454046b247a819c05bc0a7b393c15165454064100eac19c05bc0dba6785c54654540
  bbox:
  - -111.0017691
  - 42.7915562
  - -111.001566
  - 42.791637
publishable: false
---

# 85003222 - Rock Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

1889 rough-cut irregular-coursed stone church, simple rectangle 30x15 ft (9.1x4.6 m), 3 bays each side with concrete sills/lintels, front central door with radiating-stone arch above inscribed Auburn Ward, fairly steep gable roof with paneled overhang and gable molding, corbelled brick end chimney, earth-tone beige-rose-brown stone, originally double wooden doors with glass above. Photos: steep shingle gable, tall narrow boarded side windows, small arched niche above front door, rear door offset, chimney at rear gable peak.

## Match decision

Top candidate accepted with strong footprintProblem: NRHP point 1.3 m from footprint, but outline 16.5x8.8 m / 147 m2 is 3.5x documented 9.1x4.6 m / 42 m2 - likely merged with adjacent structure or OSM overdraw (adjoining 70 m2 and 200 m2 outlines nearby; Mapillary search 400 m returned 0 images, checked 2026-12-30). Modelled at documented size centred on footprint anchor, identity confidence moderate, anchor unverified; coordinator to flag footprintProblem in index.

## Stages

1. Massing: principal volumes/roof forms from Section 7 dimensions and footprint outline.
2. Openings/features: documented doors/windows/bays and identity features.
3. Materials/refinement: bands, foundation/plinth, steps, trim details. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Beige-rose-brown rough stone, dark wood shingles, boarded pale openings (accent dark). Eave 3.4 m, ridge 6.6 m, chimney 7.3 m (photo proportion).

## Gaps

- Heights without documented values are photo-proportion estimates, labelled above.
- Anchor unverified; footprint-fit evidence in Match decision for coordinator index/footprintProblem handling.

## Stage 5

Stage 5 fix (2026-12-30): footprint fit is the largest discrepancy and is NOT
resolved by geometry -- the Overture outline (147 m2) is 3.5x the documented
30x15 ft church (42 m2) and likely merged/overdrawn; the model deliberately keeps
documented size (NRHP canonical) centred on the anchor, and footprintProblem must
be recorded prominently in the county index by the coordinator (rematch/split is
outside this building dir). Geometry fixes: rough-cut coursing lines + staggered
joints, corner strips and cream plinth removed, tall narrow pale boarded side
windows with concrete sills/lintels, front double door with inscribed panel and
dark arched niche ringed by radiating stones, slim corbelled chimney, panelled
eave fascia. Render from front+side photo viewpoint. Status: **PENDING-REJUDGE**.

## Judge reviews

# JUDGE — 85003222 Rock Church

Independent judge (not the sculptor), 2026-12-30. Very critical pass per repo
SKILL.md judge loop. Evidence: nomination Section 7 (cache Text PDF/txt) and
Photos viewed; render.png and sculpt.py inspected. No sculpt.py/README edits.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule applies: HELD means below bar / iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 2.5 | 2.5 | 1.5 | 2.60 | **HELD** |

## Identity check (separate from geometry)

PROVISIONAL / moderate — flagged separately. NRHP point 1.3 m from footprint, but outline is 3.5x documented area and likely merged/overdrawn; model centred at documented size on unverified anchor, Mapillary returned 0 images. Identity plausible by point, not confirmed by footprint form.

## Evidence summary

Section 7: 1889 rough-cut irregular-coursed stone church, simple rectangle 30x15 ft, three bays each side with concrete sills/lintels, front central door with radiating-stone arch above inscribed 'Auburn Ward', fairly steep gable roof with panelled overhang/gable moulding, corbelled brick end chimney, beige-rose-brown stone, originally double wooden doors with glass above. Photos viewed: steep shingle gable, tall narrow boarded side windows, small arched niche above front door, rear door offset, chimney at rear gable peak.

## Largest discrepancy

Footprint fit: modelled 9.1x4.6 m church sits inside a 16.5x8.8 m / 147 m2 outline (documented 42 m2), so on the map it will not root in its footprint; secondarily the Auburn Ward arch merges into a black door blob and walls are smooth brown, not rough-cut irregular-coursed stone.

## Regression / detail check

Regression/detail: stage-3=candidate; three side bays and steep gable are correct, but openings render as black bowties vs pale boarded windows; chimney is oversized black box with pale cap, not corbelled brick; protruding corner strips and cream plinth triangles are unevidenced complexity; arch/inscription and concrete sills/lintels illegible.

## Specific fixes (next round, in order)

1. Resolve footprint: rematch/split merged outline or record footprintProblem prominently; do not claim footprint-rooted fit at 3.5x area.
2. Stone material: beige-rose-brown variation/coursing cue, remove corner strips and cream plinth.
3. Pale boarded tall side windows x3/side with concrete sills/lintels; front double door with distinct radiating arch/niche above.
4. Slim corbelled brick chimney at rear peak; panelled eave overhang/gable moulding.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30, very critical pass per
SKILL.md. Evidence: nomination Section 7 and photos viewed from NPS cache,
stage-5 render.png viewed (render artifacts — triangulation/shading — not
counted as geometry), rounds/stage-5.gltf = candidate.gltf verified.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 1.5 |
| **Mean** | **2.70** |

Verdict: HELD

Identity flag: PROVISIONAL / moderate identity flag remains: NRHP point near footprint, but outline is 3.5x documented area, likely merged/overdrawn; model at documented 30x15 ft size on unverified anchor.

Improved/regressed: Improved vs stage 3 (2.60 → 2.70) in openings/features detail (boarded windows, arch, chimney, corner strips/plinth removed), but footprint fit unchanged and coursing regularity is a minor regression in material reading; still well below pass bar.

## Largest remaining discrepancy

Footprint fit remains unresolved by design: the documented 42 m2 church sits inside a 147 m2 Overture outline, so it will not root in its GERS footprint on the map until rematch/split or a prominent footprintProblem record — geometry cannot fix this. Within the model, the Auburn Ward arch is now an oversized tall lancet-like black niche (the photos show a small semicircular niche high in the gable) with token radiating stones, and the rough-cut irregular-coursed beige-rose-brown stone reads as regular horizontal siding lines on uniform tan walls, with the gable triangle left smooth.
