---
nrhp_ref: '76001955'
name: Nagle-Warren Mansion
state: wyoming
county: Laramie
city: Cheyenne
address: 222 E. 17th St.
gers_id: 962a2e6b-052c-4f04-a6f9-c64e8a13d718
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: 'smoke-house-no-footprint: checked wyoming-matches.json five candidates,
  none west of the carriage house; smoke house modelled small at the nomination-described
  relative position (west of carriage house), placement inferred/unverified, no GERS
  claimed; mansion+carriage footprints firm'
footprint_evidence: mansion top candidate 962a2e6b-052c-4f04-a6f9-c64e8a13d718 v1
  named Nagle-Warren Mansion (OpenStreetMap, 230.7 m2, score 115, point-in-footprint,
  name-sim 1.00), outline 14.5x19.3 m vs documented 45x63 ft (13.7x19.2 m); carriage
  house candidate a27f3387-ea5b-43cc-a0fe-025a230af7a2 v1 (142.3 m2, 18.7 m from NRHP
  point, immediately north/rear as described, 15.0x9.6 m); smoke house no candidate
  footprint (see footprint_problem)
lon: -104.8129104
lat: 41.135007
eave_height_m: 9.6
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001955.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001955.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001955
sculpt: sculpt.py
anchor:
  lon: -104.8129104
  lat: 41.135007
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 0103000000010000000f0000004bfb308c05345ac0a796adf545914440927c804905345ac04d31074147914440214e716605345ac041834d9d47914440155b9c8c05345ac005f5d2b9479144405059a89006345ac02d6810d54a9144401a434afd06345ac0c8d0b1834a91444032ca332f07345ac098045e1c4b9144405b8b602d08345ac075a4445c4a914440c6585cd207345ac0ecaccc4a49914440def3b2dc08345ac0b70fd484489144403e75519907345ac0d77ca6a84491444086274fb406345ac07127c75345914440fd43447b06345ac05fa230de45914440c1e677f505345ac00c76c3b6459144404bfb308c05345ac0a796adf545914440
  bbox:
  - -104.8131288
  - 41.1349078
  - -104.8128227
  - 41.1352437
publishable: false
gers_ids:
- 962a2e6b-052c-4f04-a6f9-c64e8a13d718
- a27f3387-ea5b-43cc-a0fe-025a230af7a2
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001955 - Nagle-Warren Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5, sha256-verified (stage-5 note below)). Rendered with `pipeline/manual/render_fit.py` (render.png, SE/south+east; render-rear.png, north/rear with carriage+smoke houses) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 and continuation sheets read, photos viewed (south face looking NW, turret window detail, stained glass, stone outbuilding wall north; interiors not modelled). Three contributing buildings: 2-1/2 story Romanesque mansion c.1888, roughly 45x63 ft, rough-hewn grey sandstone later stucco-covered (pilasters/finials partly removed), massive walls, steeply gabled roof, octagonal spire on a buttress-like SE extension, steeply pitched triangular pediments intersecting the roof on east/west/south, semicircular roof turret, rectangular/arched windows some flanked by half-round columns with moulded capitals, stained/cut/beveled glass, original massive south portico replaced by a simple porch. Immediately north/rear is the carriage house (remodelled clubhouse/Y Playhouse) and west of it a small smoke house, both displaying original stonework.

## Match decision / footprintProblem evidence

Mansion identity firm by name, point-in-footprint and exact documented dimensions; carriage house by described position immediately north/rear and size. Smoke house: checked all five matches-file candidates -- none sits west of the carriage house, so it has no Overture footprint to embed; it is modelled small at the described relative position with placement flagged inferred/unverified and no GERS claimed, rather than omitted silently or given a false footprint. Anchor is the mansion footprint ring vertex-mean, unverified.

## Stages

1 Massing: main+east and west blocks to the outline, SE octagonal tower with spire, semicircular south turret, steep hip/gable roofs with south and east pediments; carriage house gabled block and small pyramidal-roof smoke house to the rear. 2 Openings/features: tall arched south/east/west windows both floors, attic lights, turret and tower windows, half-round colonnettes flanking south windows, entry door/steps, carriage-house wide south doors and windows all round, smoke-house door/window. 3 Materials: stucco bands/cornice with brackets, simple replacement porch canopy on posts (lost massive portico not restored), chimneys, pediment finials, turret balcony rail, exposed-stone coursing on the outbuildings. Renders viewed: spire, turret, pediments and rear outbuildings read against the south-face and outbuilding photos.

## Palette / heights

Pale stucco over grey sandstone (ashlar texture), dark grey-brown roofs, teal-dark stained-glass accent, pale trim. Heights estimated from photos: eave 9.6 m, ridge 13.8 m, spire 17.2 m; carriage eave 4.6/ridge 7.4 m, smoke house 3.0/5.0 m.

## Gaps / unmodelled complex members

Smoke-house exact footprint/placement unverified (no Overture candidate; inferred west of carriage house). Carriage-house roof/opening detail inferred -- nomination gives no dimensions and photos show only its stone wall. Stained-glass patterning abstracted. Retaining wall, iron fence, lawns/trees are site features, not modelled. No Mapillary needed; NPS photos sufficient for the mansion.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 HELD review (mean 3.20, footprintProblem
one-of-several), judged `rounds/stage-1..3.gltf` and `JUDGE.md`
preserved byte-for-byte; the script now builds only the stage-5
candidate. FOOTPRINTS and anchor unchanged.

- Semicircular south turret given its photographed domed cap (lathed
  rounded profile on a trim cornice); the flat balcony rail is gone.
- SE spire rebuilt narrower and straighter as an octagonal lathed
  profile with eave ring and finial, checked against the south-face
  photo.
- Carriage house fenestration differentiated for its remodelled
  clubhouse/Y Playhouse use (central double door, large flanking
  clubroom windows, small upper lights; inferred -- the photo shows
  only the stone wall) instead of three evenly spaced carriage doors;
  exposed-stone coursing strengthened (0.55 m courses, corner quoins)
  against the mansion's stucco, smoke house coursed likewise.
- East windows regularised to a 3 m bay rhythm; colonnette capitals
  added per the turret detail photo; no irregular/overlapping openings.
- Smoke house explicitly bounded as provisional: still no Overture
  footprint, no GERS claimed, placement inferred west of the carriage
  house per the nomination; footprintProblem one-of-several stands
  for the coordinator/index.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`9fbac7b064f6eda5242a02116fc86d8ce7480e91b80e38fd1a922ae549699a78`,
4,862 triangles); clean rerun (candidate deleted first) reproduces
it. `render.png` (az 45) and `render-rear.png` (az -135) viewed
against the nomination photos: domed turret, spire, pediments and
coursed rear outbuildings read as photographed. Status remains held
pending independent re-judge; front matter above is the stage-3
record for the coordinator to update.

## Judge reviews

# Judge review — 76001955 Nagle-Warren Mansion

Independent stage-3 judge: a separate agent who did not sculpt this model, judging very critically per repo SKILL.md against nomination Section 7 + photos (shared NPS cache) and render.png/render-rear.png. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. HELD ships with quality noted; it is not withheld. Verified candidate.gltf is byte-identical to rounds/stage-3.gltf (md5 28f8b4bb26efc66fe83f45ff5d86f0b4).

## Scores (0-5)
- Massing/roof: 3.5
- Openings/bays: 3.5
- Features: 3.0
- Materials/color: 3.5
- Footprint fit: 2.5
- **Mean: 3.20**
- **Verdict: HELD**
- **footprintProblem: one-of-several**

## Identity / footprint
Mansion identity firm (named footprint, point-in-footprint, 14.5x19.3 m vs documented 45x63 ft) and carriage house immediately north/rear is defensible. But this is a three-contributing-building property and the small smoke house west of the carriage house has no Overture footprint; its size/placement are inferred with no GERS claimed. A partial/provisional complex cannot pass on the mansion component alone, hence footprint fit 2.5 and footprintProblem one-of-several. Anchor unverified.

## Evidence checked
Section 7: 2-1/2-story Romanesque mansion c.1888, rough-hewn grey sandstone later stucco-covered, massive walls, steeply gabled roof, octagonal spire on buttress-like SE extension, steeply pitched triangular pediments east/west/south, semicircular roof turret, rectangular/arched windows some flanked by half-round columns with moulded capitals, stained/cut/beveled glass, massive south portico replaced by simple porch; carriage house north/rear and smoke house west of it, both original stonework. Photos: south face looking NW, turret window detail, stained glass, stone outbuilding wall.

Render credits: SE spire, intersecting pediments, tall arched windows with colonnettes, simple porch (lost portico correctly not restored), pale stucco/dark roof, and both rear outbuildings present.

## Largest discrepancy
The semicircular south turret reads as a flat-topped balcony drum in render.png, whereas the south-face photo shows a distinct domed/rounded turret cap; combined with the unverified smoke-house placement, the signature silhouette and the complex's third member are both provisional. The carriage house is also a generic long gabled block (three plain windows in render-rear.png) with none of the remodelled clubhouse openings evidenced.

## Stage-5 fixes
1. Give the semicircular turret its domed cap and balcony relationship as photographed; check spire cone breadth/finial against the south-face photo (spire, not a generic cone).
2. Resolve or explicitly bound the smoke house: seek a defensible footprint/placement source (latest Overture re-check, not Overpass) or keep it clearly provisional in index/README with footprintProblem one-of-several; do not claim a GERS for it.
3. Differentiate carriage-house openings/roof from the stone-wall photo and nomination remodelling history instead of evenly spaced plain windows; strengthen exposed-stone coursing vs the mansion's stucco.
4. Regularise arched window rhythm/colonnettes on east/west faces; no irregular overlapping openings.

Judge wrote JUDGE.md only; sculpt.py/README/index untouched.

---

## Independent stage-5 re-judge (2026-12-31)

Independent judge (session b69e1ac4-1bfc-48bb-a592-915f8a82cf28); did not sculpt or fix this model. Read repo SKILL.md/README, building README/JUDGE, nomination Section 7 and photos in the shared NPS cache, and viewed render.png/render-rear.png against them. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (sha256 9fbac7b064f6eda5242a02116fc86d8ce7480e91b80e38fd1a922ae549699a78). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. HELD ships with quality noted; it is not withheld.

### Scores (0-5)
- Massing/roof: 3.5 — steep gabled mansion, SE octagonal spire and semicircular south turret now with domed cap as in the south-face photo; spire still a broad dark cone and dome squashed/dark vs the paler, more bulbous photographed cap.
- Openings/bays: 3.5 — tall arched windows with colonnettes/capitals, regularised east 3 m rhythm, no irregular/overlapping openings (regression pass); carriage-house clubroom fenestration remains inferred, not evidenced.
- Features: 3.5 — intersecting pediments, finials, simple replacement porch (lost portico correctly not restored), coursed stone outbuildings vs stucco mansion; carriage house still a generic gabled block in render-rear.png.
- Materials/color: 3.5 — pale stucco, dark roofs, teal stained-glass accent plausible against B&W photos; outbuilding coursing now legible.
- Footprint fit: 2.5 — mansion (named, point-in-footprint, 14.5x19.3 m vs 45x63 ft) and carriage house firm, but the third contributing building, the smoke house west of the carriage house, still has no Overture footprint/GERS and its placement/size are inferred and explicitly bounded as provisional. Anchor unverified.
- **Mean: 3.30**
- **Verdict: HELD** — footprint fit < 3 (and mean < 3.5), despite stage-5 improvement from 3.20.
- **footprintProblem: one-of-several** (stands)

### Largest remaining discrepancy
The unverified smoke house: a three-building complex cannot pass on the mansion+carriage components alone while the third member's footprint/placement are inferred. Secondary: spire/dome silhouette still heavier and darker than photographed.

### Next fixes
1. Resolve smoke-house footprint/placement from a defensible source (latest Overture re-check, not Overpass) or keep one-of-several flagged; do not claim a GERS for it.
2. Lighten/round the turret dome and slim the spire profile/finial toward the south-face photo.
3. Evidence carriage-house openings/roof beyond the stone-wall photo, or label them inferred in index/README.

Judge appended JUDGE.md only; sculpt.py/README/index untouched.
