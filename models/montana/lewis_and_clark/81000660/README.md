---
nrhp_ref: '81000660'
name: Montana State Capitol Building
state: montana
county: Lewis and Clark
city: Helena
address: Central Ave. and Main St.
gers_id: cebd2e6b-4ecf-428c-ad83-4131d3daec4a
status: finished
publishable: true
held_reason: null
lon: -112.0184275
lat: 46.5857389
eave_height_m: 9.0
total_height_m: 48.77
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000660
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# Montana State Capitol Building — NRHP 81000660 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `cebd2e6b-4ecf-428c-ad83-4131d3daec4a`
- Anchor (sculpt origin): lon -112.01842927222222, lat 46.585727311111114 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 20.5 m, total 48.77 m. NRHP heights: wings 90ft=27.43m, copper dome 160ft=48.77m. Eave 20.5m wing cornice by proportion.
- Materials: Sandstone/granite ashlar walls, dark wing roofs, copper-patina dome/statue (glass shares accent), pale stone trim/colonnades.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000660.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000660.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000660

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "Neoclassical sandstone (1909 granite wings), five blocks, wings 90 ft, copper dome 160 ft"
> "north Ionic portico + 35 ft stair, semicircular radiating window, oeils-de-boeuf, rusticated ground floor"
> "pavilion colonnades on 1909 wings, platform pediments, half-domes, Liberty statue, rear pediment + glass foyer"
> "Text says five portico columns; Photos pp.1,3 show four freestanding columns - modeled four"

## Improvements by stage

Stage 1 five-block massing, wing hips, drum+dome+lantern silhouette. Stage 2 portico columns/pediment/radiating window, podium+stair, regular bay windows, rear glass foyer. Stage 3 rustication/string courses/cornices, pavilion colonnades+pediments, oeils-de-boeuf, half-domes, drum colonnade, Liberty statue to 48.77m.

## Gaps / labelled inference

- Portico column count conflict (text five vs photos four) — four modelled, flagged.
- Window counts regularized per zone, not counted bay-by-bay; MONTANA frieze lettering/heraldry not modeled.
- Stair projects slightly beyond footprint polygon (real feature); grounds/statuary/auxiliary buildings excluded.
- Glass shares copper-patina accent (4-material writer).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

PRIORITY FIX: wing and central-block pitched/hipped roofs replaced with flat parapet roofs (subdivided flat deck panels + parapet/entablature bands); continuous colonnades restored on both wing facades (N+S, 9 columns each with entablature/podium), central portico columns strengthened with wider entablature, rusticated ground-floor courses on wings+central, larger regular bay windows; detached teal rear foyer solid DELETED and spurious half-domes DELETED (central copper dome/drum/lantern/Liberty retained). Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Held fix (re-judge: colonnade/portico fragmentary, wing windows tiny teal slits without bay rhythm): all large planes panelized (<=3.2 m panels; kills diagonal-wedge mis-sort), central south facade rebuilt as 11 bays with pilasters and tall arched/rectangular windows on three floors, wing south+north tall windows between colonnade columns (8 bays x 3 floors), wing end elevations 5 bays x 3 floors, south pavilion pediments + columns mirroring the north pavilions, continuous colonnade columns thickened with capitals, rustication re-done in stone trim (covering teal accent bands), central entablature/dentil band, north portico columns/capitals strengthened with stair cheeks, drum windows between drum colonnade, dome base ring. Flat parapet roofs and copper dome retained; no detached solids. `candidate.gltf` is now stage 6 (26,972 tris; bounds x -64.4..64.4, h 0.0..48.8, z -24.4..24.0); `iteration-6.png` rendered via `pipeline/render_gltf_png.py`.

## Round 7 regression/detail pass (sculptor, not judge — 2026-12-29)

Jennings screenshot validation: stage-6 windows had become irregular
overlapping shapes (stage-6 tall windows added on top of stage-2/5 windows
at offset positions/heights), and the dome finial read as a spire.
Detail pass against NPS nomination text/photos (fetched cache-first
2026-12-29): nomination says "symmetrical order of protruding stone frame
windows", ground-floor relieving arches on 1909 wings, "dome is topped by
a bronze statue of liberty", and "four copper half domes protrude from the
base of the dome at the platform's corners". Fix: earlier window layers
suppressed at stage>=7, ONE regular 1.5 m-wide window system (central
south 11 bays, central north 6, wings 8+8, ends 5; aligned floors);
spire replaced with Liberty figure (pedestal, robed cone, torso, head,
raised arm/torch to 48.77 m); four half-domes restored at dome-platform
corners. Complexity reduced, not added. `candidate.gltf` is stage 7;
`iteration-7.png` rendered.
Round-7 render review caught half-domes floating without their platform;
square dome platform added (pediment facades, three arched windows per
facade per nomination) with half-domes on its corners. Stage 7 final:
24,442 tris (down from stage 6's 26,972 — complexity reduced), bounds
x -64.4..64.4, h 0..48.8, z -24.4..24.0.

## Round 8 simplification (sculptor — 2026-12-29)
Independent round-7 judge: HELD-continue 3.40, openings regressed (crowded
overlapping bars at wing colonnades, half-triangular fragments central,
half-dome saucers, Liberty spire-like). Round 8 simplifies: rectangular
windows only, one per bay, wing windows centred between colonnade columns,
platform pediments all four facades in trim, half-domes shrunk/tucked,
Liberty figure enlarged (robe/torso/head/both arms/torch).

## Judge reviews

# 81000660 Montana State Capitol Building — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (128.4x46.6m bbox, h48.8m; 7306 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 2.0 | 2.5 | 3.0 | 2.80 | **FAIL** |

EXTRA SCRUTINY. Correct overall length, central copper dome on drum at correct 48.8m total height, and flanking blocks are present. But against the nomination photo/text the wings carry large pitched/hipped roofs where the building has flat roofs with parapet/entablature; the colonnaded wing facades and central portico appear only as fragments on one side, with no continuous colonnade, rusticated ground floor, or entablature; windows are tiny teal slits with no bay rhythm; a stray teal solid hangs detached below the south facade and a spurious small dome sits on the central roof. Dome identity alone does not carry the building.

**Largest fix:** Rebuild the wing/central-block roofs as flat parapet roofs and restore the continuous colonnaded facades + central portico with entablature and rusticated base; delete the detached teal solid and spurious small dome in the same pass.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.5 / 3.5 / 3.5 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Flat parapet roofs, dome, rusticated base restored and stray solids gone, but colonnade/portico only fragmentary and wing windows tiny teal slits without bay rhythm.
- Verdict: **HELD**

## REJUDGE — round 6 (independent judge round6, 2026-12-29)

- Re-judge agent: independent judge round6 (session unknown; did not sculpt this building)
- Viewed: `iteration-6.png` + README evidence/round-6 fix + prior JUDGE verdicts + candidate.gltf bounds/materials. No sculpt/index edits.
- Scores (massing / openings / features / materials / footprintFit, /5): 4.0 / 3.0 / 3.5 / 3.5 / 3.5 (mean 3.50)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Largest discrepancy: Wing end elevations still read as dark glazed slabs and the continuous colonnade/pavilion pediments and north Ionic portico/stair are not legible in iteration-6; flat parapet roofs, five-block massing, copper dome/drum/Liberty at 48.8 m and regular teal bay windows now carry identity, but only just.
- Verdict: **PASS**

## REJUDGE round7 regression/detail (independent blind judge, 2026-12-29)

- Judge: independent blind judge round 7 (did not sculpt this building; sculptor README round-7 note and sculpt.py self-assessment not read).
- Viewed: `iteration-6.png` vs `iteration-7.png`, NPS nomination text (81000660) and photo p-01, prior scores above (stage4 mean 2.80 FAIL, round5 3.40 HELD, round6 3.50 PASS). Candidate stage7 as supplied: 24,442 tris, bounds x -64.4..64.4, h 0..48.8, z -24.4..24.0.
- Scores (massing / openings / features / materials / footprintFit, /5): **4.0 / 2.5 / 3.5 / 3.5 / 3.5 (mean 3.40)**
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5. **Not met** (openings 2.5, mean 3.40).

### Regression / detail findings

1. **Window regularity / bay rhythm — regressed vs stage 6.** The central facade keeps stage 6's irregular half-triangular teal fragments rather than regular rectangular windows, one per bay in aligned registers (nomination: "symmetrical order of protruding stone frame windows"). On the near wing end, stage 7 layers many thin verticals over the dark glazed slab, so columns, dark openings and teal slits overlap at irregular widths/spacings; it reads as crowded bars, not an inset Ionic colonnade pavilion in front of a recessed plain wall. This is exactly the over-complication failure: added geometry makes openings *less* legible. Openings therefore drop 3.0 (round 6) -> 2.5.
2. **Silhouette vs nomination — one genuine gain, two defects.** Genuine: the square dome platform with three tall windows on the visible facade replaces stage 6's plain cylindrical drum, matching the nomination's square platform / three vertical windows per facade and photo p-01; the finial also moves from stage 6's arrow-spire toward a figure. Defects: (a) the four copper half-domes render as flattened saucer discs cantilevered beyond the platform corners over the facades, whereas the nomination/photo tuck small half-domes at the dome base at the platform corners — mis-scaled and silhouette-breaking; (b) no pediments frame the platform facades (nomination: "framed by pediments on all four facades"; clear in photo), platform windows show no semicircular tops/pilasters, and the Liberty finial still reads as a thin spire on a cupola, not a bronze statue. The five-column Ionic portico/stair and wing colonnades remain illegible.
3. **Complexity without legible evidence = defect.** At 24,442 tris the added columns/half-domes buy no readable nomination feature and actively damage openings and the dome-base silhouette, so features stay 3.5 and massing stays 4.0 despite the platform gain; the mean must not rise on triangle count.

- **Largest discrepancy:** Wing-end/colonnade openings — overlapping irregular dark/teal verticals over a glazed slab vs the nomination/photo inset two-story Ionic colonnade pavilions with regular windows behind/between spaced columns (with the saucer half-domes the largest silhouette error). Fix by simplification: regular rectangular windows clear of columns, colonnade as spaced columns before a recessed plain wall, half-domes shrunk/tucked to the dome-base corners or omitted, pediments added to the platform, Liberty as a small figure silhouette.
- **Regression verdict:** Net regression from stage 6 (3.50 PASS) to stage 7 (3.40): platform/statue direction is correct, but openings and dome-base detail got worse. Stage 7 does not supersede the stage-6 pass as-is.
- Verdict: **HELD-continue**

## REJUDGE round8 regression/detail (independent blind judge, 2026-12-29)

- Judge: independent blind judge round 8 (did not sculpt this building; sculptor README round-8 note not read).
- Viewed: `iteration-6.png` vs `iteration-7.png` vs `iteration-8.png` (incl. enlarged dome/central/near-wing crops), NPS nomination text (81000660, pdftotext) and photo p-01, prior scores above (r4 2.80, r5 3.40, r6 3.50 PASS, r7 3.40 HELD-continue, openings regressed). Stage 8 as supplied: 22,986 tris, bounds x -64.4..64.4, h 0..48.8.
- Scores (massing / openings / features / materials / footprintFit, /5): **4.0 / 3.0 / 3.5 / 3.5 / 3.5 (mean 3.50)**
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5. **Met, exactly at the bar.**

### Regression / detail findings

1. **Windows — partly recovered vs round 7, still the weak category (3.0, not higher).** Central facade is cleaner than stage 7/6: the left bays now show regular stacked teal rectangles in aligned registers, and the near wing's teal slits are narrower/less crowded. But it is still not the nomination's "symmetrical order of protruding stone frame windows," one regular rectangle per bay clear of columns: the central facade's right half retains small half-triangular teal fragments at varying heights with some bays blank/obscured, the wing-end colonnade pavilions still read as dark glazed slabs with thin teal slits interleaved between the columns rather than regular windows behind/between spaced Ionic columns before a recessed plain wall, and the wing side elevations show irregularly spaced thin slits/half-triangles. That restores openings to the round-6 threshold level (2.5 -> 3.0); it does not earn more.
2. **Dome platform — half-domes fixed, pediments/three windows still not legible.** The round-7 flattened saucer discs cantilevered beyond the platform corners are gone; stage 8's four copper half-domes are small and tucked at the dome-base/platform corners as the nomination ("four copper half domes protrude from the base of the dome at the platform's corners") and photo p-01 show — a genuine silhouette fix, aided by simplification (24,442 -> 22,986 tris). However no pediments frame the platform facades (nomination: "framed by pediments on all four facades"; clear in photo): the platform top is a flat mottled slab. Three window positions per facade are at most hinted — only two tall teal windows per visible facade are legible, the third a faint slit — with no clear semicircular tops or Corinthian pilasters between them.
3. **Liberty vs spire — improved, still ambiguous.** The finial now carries a small offset figure-like silhouette, better than stage 6's arrow-spire and stage 7's thin spire, consistent in direction with the nomination's "bronze statue of liberty" and photo p-01. At full-model scale it still reads as a tiny blob atop an oversized bulbous teal cupola, not a legible statue; features therefore stay 3.5 (five-block massing, flat parapet roofs, square platform, copper dome, tucked half-domes, rusticated base carry identity, but pediments, the five-column Ionic portico/stair, and legible wing colonnade pavilions remain missing/illegible).
4. **Complexity without evidence = defect — reduced, not eliminated.** Stage 8 removes geometry and the worst silhouette defect rather than adding unreadable detail, so it is a net improvement on round 7; remaining crowded wing-end verticals still buy no readable nomination feature and cap openings/features.

- **Largest discrepancy:** Openings/colonnades — wing-end dark slabs with teal slits between columns and central half-triangular fragments vs regular one-per-bay stone-framed windows clear of spaced Ionic columns (with absent platform pediments and only two legible platform windows per facade the largest feature gap).
- **Improvement vs round 7: yes** (half-domes tucked, finial more figure-like, central windows cleaner, fewer tris), restoring the round-6 pass level but not exceeding it.
- Verdict: **PASS** (borderline, mean exactly 3.50)
