---
nrhp_ref: '90000889'
name: Gap Puche Cabin
state: wyoming
county: Teton
city: Kelly
address: Pt Tract 38, Section 18, Township 42, Range 113
gers_id: 5e20167a-2965-405b-b8d5-3d0c93b5ec8e
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: named candidate 5e20167a 'Gap Puche Cabin' (27.3 m from NRHP point,
  39.7 m2, OSM, name-sim 1.00) outline 6.6x6.0 m vs documented 17 ft (5.18 m) square
  single room; stage-5 model rebuilt at the documented square centred inside the outline
lon: -110.4551821
lat: 43.6090891
eave_height_m: 2.62
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000889.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000889.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000889
sculpt: sculpt.py
anchor:
  lon: -110.4551821
  lat: 43.6090891
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 1
  wkb: 01030000000100000005000000bfe32549219d5bc034187ecbf7cd4540d7c39789229d5bc0822b8f24f7cd454000b90e1f229d5bc06bc1e677f5cd4540e9d89cde209d5bc0b26dac1ff6cd4540bfe32549219d5bc034187ecbf7cd4540
  bbox:
  - -110.455233
  - 43.6090536
  - -110.4551312
  - 43.6091246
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
publishable: false
---

# 90000889 - Gap Puche Cabin

Bespoke sculpting script `sculpt.py` (clean standalone final model; no arguments, writes `candidate.gltf` beside itself; `rounds/stage-5.gltf` is a byte-identical copy, sha256 `76973e255ff3b477621189a189311995a4911873a158613e1e4d05ed6a186ecf`; stages 1-3 retained in `rounds/`). Rendered fresh with `pipeline/manual/render_fit.py` (`render.png`, north gable + west side) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to the shared Wyoming NPS cache 2026-12-31 (Text first returned HTTP 500, retry succeeded; no 429). Section 7: single-room 17 ft square round-log cabin, concrete chinking, square-notched corners spiked with wire nails, saw-cut log ends, only door on the north elevation, windows on north/south/west, milled-lumber framing, simple gable roof with exposed log ridgepole and purlins, 2x4 rafters under wood planks and tar paper, stove pipe through the roof at the southwest corner, stacked-rock foundation. Photos (looking east/south/west/southeast/north, 1989) show boarded windows/door, wide eaves, concrete slab at the door, low roof pitch. Outhouses, shed, corral and fire pit are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[90000889] top candidate 5e20167a-2965-405b-b8d5-3d0c93b5ec8e v1 named "Gap Puche Cabin" (OpenStreetMap, 39.7 m2, score 37.7, name-sim 1.00, 27.3 m from NRHP point) — identity firm by exact name. Outline is a rotated rectangle 6.6x6.0 m against the documented 5.18 m square (26.8 m2), so footprintProblem: `too-big`. Stage 3 filled the outline; the stage-3 judge's largest fix was to rebuild at the documented square inside it, which stage 5 does (5.18 m square centred on the anchor, ridge running to the north gable door as in the southeast/north photos). Photo-caption compass directions do not all agree with that orientation; the discrepancy is recorded, not smoothed, and anchor/footprintProblem stay flagged unverified. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: log walls filling the outline, stacked-stone plinth, low gable with wide eaves. 2 Openings/features: north door with concrete slab, boarded windows north/south/west, exposed ridgepole/purlin ends at both gables, southwest stove pipe. 3 Materials: round-log coursing lines, square-notched corner log ends, concrete chinking/sill band, tar-paper roof edge. 4 Judge gate: independent judge FAIL, mean 2.70; largest discrepancies were the elongated too-big plan, glazed/invented openings (four-pane window, transom door), inverted log/chinking treatment (~6 chunky courses, dark lines, tall pale plinth) and oversized purlin/ridgepole stubs. 5 Fix: documented 17 ft square rebuilt inside the outline, plain boarded door/windows in milled-lumber framing with no glazing or transom, 10 log courses with pale concrete chinking bands, low dark stacked-rock base, shortened ridgepole/purlin ends, ridge turned to the north gable door per the photos; southwest stove pipe and concrete door slab kept. Render viewed: compact square log cabin, boarded openings and pale chinking read against the photos. Not re-judged.

## Palette / heights

Weathered brown round logs (wall texture carries the colour), dark tar-paper roof, pale boarded openings and concrete chinking, dark rock base. Heights estimated from photos (none documented): eave 2.62 m, ridge 3.9 m.

## Gaps

Documented 17 ft square vs 6.6x6.0 m outline (too-big, above); interior, outhouses/shed/corral unmodelled; window sash behind the boarding unknown. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# 90000889 — Gap Puche Cabin — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and all five photos in the Wyoming NPS cache
(looking east/south/west/southeast/north, 1989), and compared `render.png`
(north elevation) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`707cdc832a32ad81f609e1037656487dcf32ec139570ffc54607b8b130ee5194`, both).
`sculpt.py` `FOOTPRINTS` carries `5e20167a-2965-405b-b8d5-3d0c93b5ec8e` v1.
footprintProblem: `too-big`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.70** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Too-big, elongated outline (largest fix).** Documented single room
   17 ft (5.18 m) square, 26.8 m²; the model fills the 6.6×6.0 m,
   39.7 m² outline (~48% too much area), so it reads as a rectangular
   cabin, not the compact square in every photo. Rebuild at the
   documented square inside the outline (or rematch), keeping
   anchor/footprintProblem flagged until verified.
2. **Openings are glazed/invented where photos show boarding.** The
   1989 photos show plain boarded door and windows; the render has a
   four-pane glazed window with pale trim and a panelled door with a
   two-light transom, neither documented. Make north door/window (and
   south/west windows) plain boarded openings in milled-lumber framing.
3. **Log/chinking treatment inverted.** Section 7: round logs chinked
   with concrete. Photos show ~9–10 log courses with pale chinking;
   the render has ~6 chunky courses separated by dark lines, over a
   tall pale plinth rather than the low stacked-rock foundation.
   More, thinner courses, pale concrete chinking, lower stone base.
4. **Purlin/ridgepole ends oversized.** Exposed ridgepole and purlins
   are documented and present, but the render's stubs project far past
   the gables like floating beams. Shorten to the modest projection
   in the southeast/north photos; keep the southwest stove pipe and
   concrete door slab, both correctly placed and legible.
5. Roof form itself is right: simple low-pitch gable, wide eaves,
   dark tar-paper surface. Keep it once the plan is square again.

---

# 90000889 — Gap Puche Cabin — Independent Stage-5 Re-judge

Independent critical judge (did not sculpt). Read repo `SKILL.md`, building
`README.md` and prior stage-3 judge above, nomination Section 7 and all five
1989 photos in the Wyoming NPS cache (looking east/south/west/southeast/north),
and compared `render.png` (north gable + west side) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`76973e255ff3b477621189a189311995a4911873a158613e1e4d05ed6a186ecf`, both).
`sculpt.py` `FOOTPRINTS` carries `5e20167a-2965-405b-b8d5-3d0c93b5ec8e` v1.
footprintProblem: `too-big` (6.6x6.0 m / 39.7 m2 outline vs documented
17 ft / 5.18 m square single room); anchor unverified.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

## Evidence / largest fixes

1. **Square plan restored, roof/eaves still overdone (largest fix).** The
   documented 17 ft square rebuilt inside the too-big outline now reads as
   the compact single-room cabin in the photos, a clear gain over stage 3.
   But the render's gable is steeper and its eaves project to sharp points
   well past the low-pitch, wide-but-modest eaves in the southeast/west
   photos, and the gable triangle is a flat dark solid where the photos show
   log wall continuing up. Lower pitch/eave projection; log the gable.
2. **Boarding still reads as glazing grid.** Plain boarded door/window with
   no transom is the right correction, yet the pale window carries a regular
   dark muntin-like grid and the door a similar lattice — against the plain
   plywood boarding in every photo. Remove the grid lines; keep milled-lumber
   framing only. Door/window left-right order versus the southeast photo and
   the recorded compass-caption discrepancy remain unresolved, not smoothed.
3. **Chinking over-regular; foundation illegible.** ~10 log courses with pale
   concrete chinking is directionally right, but the stripes are uniformly
   bright/regular where photo chinking is subdued, and the stacked-rock
   foundation is only a black strip at grade. Tone chinking down, give the
   low stone base visible height/texture.
4. **Features now proportionate:** shortened exposed ridgepole/purlin ends,
   southwest stove pipe and concrete door slab all read correctly. Keep.
5. **Footprint fit is honest but capped:** model at documented size centred
   inside a too-big named outline, anchor unverified. Do not present the
   centred placement/orientation as verified.
