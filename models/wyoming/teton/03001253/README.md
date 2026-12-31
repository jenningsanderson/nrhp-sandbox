---
nrhp_ref: '03001253'
name: Huff Memorial Library
state: wyoming
county: Teton
city: Jackson
address: 320 S. King St.
gers_id: 0ae9e0ef-3576-4208-b1d9-87d7f88d90d3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: top candidate 0ae9e0ef-3576-4208-b1d9-87d7f88d90d3 v2 (OSM, point-in-footprint,
  dist 0.0 m, 798.9 m2, score 90.0); outline bbox 29.0x45.5 m against documented approx
  70 ft north x 90 ft west (21.3x27.4 m), so the footprint is oversize/merged relative
  to the nomination dimensions
lon: -110.76091401428572
lat: 43.47822292857143
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001253
sculpt: sculpt.py
anchor:
  lon: -110.76091401428572
  lat: 43.47822292857143
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000f00000010b97427b3b05bc07adff8da33bd454098405b18b3b05bc0c3a0a75c3cbd454021ae9cbdb3b05bc082df2b5f3cbd4540c28e5abcb3b05bc081c586133dbd4540b5673b4bb5b05bc0930266193dbd454014877d4cb5b05bc0941c0b653cbd454038a27bd6b5b05bc0525b8f673cbd4540b5368dedb5b05bc05f341aaf2fbd4540e7ccd13eb1b05bc0297d7c9d2fbd4540f3edb83cb1b05bc0b274f4ae30bd4540bedd921cb0b05bc088f546ad30bd4540dc24500eb0b05bc069609ad832bd45403ba0b657b0b05bc0d4a0c3d732bd454011210956b0b05bc0eb2411d033bd454010b97427b3b05bc07adff8da33bd4540
  bbox:
  - -110.761104
  - 43.4780156
  - -110.7607456
  - 43.4784271
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001253 - Huff Memorial Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 `5af19edfe615c8f9a6036e8dfed642b47be35d83ae5f55af3583ed178a6b1e5f`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW (west front + south side) plus west and north check renders) and visually compared with the evidence below. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.50 held), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (cache-first, paced; first Text fetch returned 500, retry succeeded; no 429); Section 7 pp.9-13 read, photos viewed (west front, east rear, north side, west front+south side, west front+north side). Single-story saddle-notched log building with partial basement, 1938-40 original north wing facing Hansen Street, 1945 south-projecting wing, 1971 south wing, 1978 west entrance/foyer; H configuration, wood-shingle gable roofs on an east-west axis over the north/south wings and a north-south gable over the connecting section, decorative gable over the west entrance, recessed north entry with concrete stoop and four steps, paired doors, double-hung windows, bronze/shield plaques (lettering abstracted), south elevation four recessed vertical fixed lights with basement windows below and no side windows, east vertical-plank section with four metal windows and a service exit, exposed purlins on the south wing only, chimney, non-contributing access ramp.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[03001253]: top candidate 0ae9e0ef-3576-4208-b1d9-87d7f88d90d3 v2 (OpenStreetMap, point-in-footprint, dist 0.0 m, 798.9 m2, score 90.0); outline bbox 29.0x45.5 m against the documented approximately 70 ft on the north and 90 ft on the west (21.3x27.4 m). Stage-3 model followed the outline and read stretched; stage 5 rebuilds at documented overall dimensions inside the outline (placement estimated, see Stages). footprintProblem: `too-big` (single allowed value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: north wing, south wing extending east, recessed connecting section, west entrance bay with decorative gable, gable roofs on the Section 7 axes, chimney. 2 Openings/features: west paired entrance and flanking windows, wing gable-end windows, recessed north entry with stoop/steps and plaque panels, south four vertical lights with basement windows, east metal windows/service exit. 3 Materials: log-course bands (clapboard texture carries the dark log colour), concrete foundation band, south-wing purlin ends, extruding log crowns framing the south centre, access ramp. Rendered SW (west front + south side, matching the nomination photo) and viewed: two log gable wings, recessed connector and entrance gable read, stretched by the too-big outline.
 4 Judge gate: mean 2.50 held (massing 2.5, openings 2.0, features 2.5, materials 3.5, footprint 2.0). 5 Fix: rebuilt at documented approx 70x90 ft (21.3x27.4 m) overall inside the too-big outline, south-anchored (total v -22.7..4.7, u -15.1..6.2 to south-wing east end; north-wing east end truncated at outline edge -1.6) — placement within the outline is estimated, FOOTPRINTS/anchor unchanged, footprintProblem `too-big` stands; south elevation side windows removed, leaving only the four central recessed vertical fixed lights with basement windows beneath and log crowns framing them; west entrance bay/gable and paired doors enlarged with 8-over-8 flankers and symmetrical wing/gable windows; south-only purlins enlarged in log tone; north elevation re-rendered and checked (recessed paired entry, six-light flankers, paired double-hung windows, stoop/steps, plaques, ramp).

## Palette / heights

Dark saddle-notched log walls (texture carries colour), dark wood-shingle roofs, pale concrete foundation/trim. Eave 3.6 m, wing ridges 6.4 m, photo-estimated (no Overture height).

## Gaps / unmodelled complex members

Single-building listing; plaque lettering, book-deposit slot and interior not modelled; trees/foliage not modelled. No Mapillary used (panoramas found were >200 m away); NPS photos were sufficient.

## Judge reviews

# 03001253 — Huff Memorial Library — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 (pp.9–13) and photos in the Wyoming NPS cache
(west front, east rear, north side, west+south, west+north), and compared
`render.png` (west front + south side) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`8d0fd3a244dd406c2e1f4aa61e8bc784bb4cf73fbbb817dcc7a59f18bea25adf`, both).
`sculpt.py` `FOOTPRINTS` carries `0ae9e0ef-3576-4208-b1d9-87d7f88d90d3` v2.
footprintProblem: `too-big`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 2.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.50** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Too-big footprint drives the form (largest fix).** Outline 798.9 m²,
   bbox 29.0×45.5 m, against documented ~70 ft north × 90 ft west
   (21.3×27.4 m). Following the outline stretches the H north–south: the
   south wing and connector read far longer than in the west-front and
   west+south photos, where the two west gables and recessed centre are
   compact. Rebuild at documented dimensions inside the outline (or
   rematch/split it), keeping anchor/footprintProblem flagged until verified.
2. **South elevation openings contradict Section 7.** Documented: four
   recessed vertical fixed lights in the centre only, basement windows
   directly beneath, *no windows on either side*. The render's long south
   wall is fenestrated along its whole length. Remove side windows; centre
   the four vertical lights with extruding log crowns framing them.
3. **West front identity is undersized.** Photos/text: projecting north and
   south west gables (~30 ft north gable), slightly recessed connector,
   decorative entrance gable, large paired nine-light doors flanked by
   8-over-8 double-hung windows, symmetrical wing windows, exposed purlins
   on the south wing only. In the render the entrance gable/doors are tiny
   and the connector roof dominates. Enlarge entrance composition and wing
   gable presence; keep purlins south-only and legible.
4. **North elevation not verifiable from this render** (recessed entry,
   stoop/four steps, paired doors, six-light flankers, paired double-hung
   windows, plaques, ramp). Re-render north and check; plaque lettering
   abstraction is acceptable.
5. Materials are the strongest part: dark saddle-notched log courses, dark
   wood-shingle roofs and pale concrete foundation read correctly; keep.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`,
building `README.md`, prior stage-3 judge above, nomination Section 7 and
photos in the Wyoming NPS cache (`03001253.txt`, `03001253-sheet.jpg`:
west front, east rear, north side, west+south, west+north), and compared
`render.png` (SW: west front + south side) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`5af19edfe615c8f9a6036e8dfed642b47be35d83ae5f55af3583ed178a6b1e5f`, both;
stage-3 hash differs). footprintProblem: `too-big`.

## Scores (0–5)

| Category | Stage 3 | Stage 5 |
|---|---:|---:|
| Massing / roof | 2.5 | 3.5 |
| Openings / bays | 2.0 | 3.5 |
| Features | 2.5 | 3.0 |
| Materials / color | 3.5 | 3.5 |
| Footprint fit | 2.0 | 2.5 |
| **Mean** | **2.50** | **3.20** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint
≥3); ship with quality noted, iterate. Footprint fit alone blocks a pass.**

## Evidence / largest fixes

1. **Footprint placement still estimated (largest fix, unchanged in kind).**
   Rebuilding at the documented ~70×90 ft (21.3×27.4 m) inside the
   798.9 m², 29.0×45.5 m outline is the right correction and the H now
   reads compact, as in the west-front and west+south photos. But the
   model is south-anchored by estimate inside a `too-big` outline, and
   the north wing's east end is truncated at the outline edge — a
   compromise introduced to fit the outline, not a documented dimension.
   Until placement within the outline is verified (rematch/split or
   surveyed frontage), footprint fit cannot reach 3, however good the
   building itself now looks. Do not pass on appearance alone.
2. **South elevation corrected.** The four recessed vertical fixed lights
   are now centred with basement windows beneath and no side windows,
   per Section 7; extruding log crowns framing them read only as small
   blocks. Keep; enlarge crowns slightly if another round is done.
3. **West front improved but entrance identity still small.** Symmetrical
   wing/gable windows and south-only purlins are present, but the
   decorative entrance gable and paired nine-light doors still read as
   one small dark panel under a dominant connector roof, unlike the
   photos where the recessed centre and entrance composition are legible
   between the two projecting gables. North elevation (recessed entry,
   stoop/four steps, plaques, ramp) is not verifiable from this render.
4. **Massing/materials:** two log gable wings, recessed connector,
   chimney, dark saddle-notched log courses, dark wood-shingle roofs and
   pale concrete foundation all read correctly; roof and wall tones merge
   somewhat in shadow. Keep.

## Regression check

No category regressed versus stage 3. The one new compromise is the
north-wing truncation / estimated south-anchored placement noted above:
it improves overall proportions while leaving footprint identity
unverified, so it is recorded as a footprint deduction, not hidden by
the higher massing/openings scores. Window regularity and bay rhythm are
regular; no complexity was added without evidence.
