---
nrhp_ref: '09001303'
name: Sacred Heart Hospital
state: iowa
county: Plymouth
city: LeMars
address: 110 6th Ave. NE
gers_id: f1aa0bf9-4157-49b3-b3fc-d1c317c6fa1f
status: held
held_reason: "Below bar (mean 2.90): footprint is only 189.9 m2 L-shaped fragment (Overture height 5.5 m) for five-story hospital, footprint fit 1.0; placement centred on fragment approximate, west entrance columns not legible in render."
footprint_problem: too-small
lon: -96.15802867
lat: 42.793594
eave_height_m: 17.5
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001303
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 1.0}
  footprint_fit: 1.0
  footprint_problem: too-small
  held_reason: "Below bar (mean 2.90): footprint is only 189.9 m2 L-shaped fragment (Overture height 5.5 m) for five-story hospital, footprint fit 1.0; placement centred on fragment approximate, west entrance columns not legible in render."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31 Iowa W3-13 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.15802867
  lat: 42.793594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000622f14b01d0a58c066f4a3e1946545405c3e92921e0a58c066f4a3e1946545405c3e92921e0a58c0fca5457d92654540b7f1272a1b0a58c0fca5457d92654540b7f1272a1b0a58c084d9041896654540622f14b01d0a58c084d9041896654540622f14b01d0a58c066f4a3e194654540
  bbox: [-96.158116, 42.793533, -96.157908, 42.793643]
publishable: false
---

# 09001303 - Sacred Heart Hospital

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS with gersId/version/outline,
anchor = footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here (only this building directory).
Status: **held pending independent judge** — no judge scores yet, none fabricated.
Nomination Text+Photos fetched paced sequentially 2026-12-31 (no 429), cached
in iowa-2026-12-31/nps-cache, read/viewed; Mapillary not used.

## Evidence (nomination Section 7 read; photos viewed)

1923 Stripped Classicism hospital by William LaBarthe Steele, five-story asymmetrical brick-and-stone, matte face brick (dark brick, white mortar) with Bedford stone trim, front entrance west with stone columns, stone steps, circular drive. Stone belt course at top all sides, simple brick accent between second- and third-story windows, slightly recessed windows with stone sills. West facade four sections, 1st/3rd recessed with four single windows per floor, 2nd/4th with three double windows; north facade three single windows, south facade eight windows, east similar to west. Single-story senior-center addition east side. Photos embedded in Text PDF (Photos PDF not digitized, 1924-byte placeholder): photo looking NE shows long five-story dark-brick block, flat roof, regular window grid, entrance pavilion west.

## Match decision / footprintProblem

Assumptive candidate f1aa0bf9 score 24.4 dist 15.6m area 189.9m2 L-shape 17.0x12.2m, Overture height 5.5m: far smaller and lower than five-story hospital in text/photos (west facade alone ~14 window bays). Footprint is at most a fragment/addition. Modelled at photo/text scale centred on footprint, placement approximate. footprintProblem too-small.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.38, 0.24, 0.2, 1], roof [0.28, 0.27, 0.26, 1], accent glass [0.3, 0.34, 0.4, 1], trim baseColorFactor patched to Bedford stone [0.84, 0.8, 0.71, 1], texture brick.
Eave 17.5 m, total 18.2 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- No plan dimensions in nomination; plan 26x38m estimated from window-bay counts in text/photo, placement centred on fragment footprint is approximate and needs judge/Mapillary verification; asymmetrical section offsets regularised.
- Independent judge still owed; regression/detail pass to be done by judge against nomination/photos.

## Independent Judge

Independent judge (did not sculpt these; prior judge attempt wrote no verdicts),
2026-12-31, Iowa W3-13, agent cbf17f1c-6e8d-44cd-b7c3-661f00c158dd. Scored stage-3 candidate render +
sculpt.py against NPS nomination Text/Photos evidence in README and cache
`iowa-2026-12-31/nps-cache/` (all six Text+Photos already cached; no fetch,
no 429, no Overpass). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Regression/detail pass: checked opening regularity/bay rhythm and silhouette
details (tower/spire/castellation/dormers/fire escape/chimney) against
nomination description and photos; fragmented/shard openings and wrong
silhouette details scored as defects below.

| Category | Score |
|---|---|
| Massing/roof | 3.0 |
| Openings/bays | 2.5 |
| Features | 2.5 |
| Materials/color | 3.0 |
| Footprint fit | 1.0 |
| **Mean** | **2.40** |

Verdict: **HELD** — ships with quality noted, held below bar; stage-5 fix round required, then independent re-judge.
footprint_problem: too-small

Largest discrepancy: Footprint is only a 189.9 m2 L-shaped fragment (Overture height 5.5 m) for a five-story hospital; placement centred on fragment is approximate. Window grid renders tiny/fragmented, single vs double bay distinction and west entrance columns/pavilion are barely legible; asymmetrical four-section west facade is regularised.

Stage-5 fix list:
1. Verify true hospital footprint/placement (latest Overture / Mapillary / coordinator rematch) before geometry polish; keep too-small until footprint captures five-story block.
2. Rebuild windows as clean recessed rectangles with stone sills at nomination counts: west four sections (recessed 1st/3rd four singles, 2nd/4th three doubles per floor), north three singles, south eight, east similar to west.
3. Restore asymmetry/section offsets, stone belt course at top, brick accent between 2nd/3rd floors, and legible west entrance with stone columns/steps.
4. Keep single-story east senior-centre addition subordinate and correctly placed relative to verified footprint.

## Stage-5 fix round (2026-12-31, held pending re-judge)

Windows rebuilt as clean regular rectangular panels proud of the walls with Bedford-stone sills/frames at nomination counts: west four sections restored to true asymmetry — recessed 1st/3rd sections (west face set back) with four single windows per floor, projecting 2nd/4th sections with three double windows per floor (stage-3 had the offsets reversed); north three singles, south eight, east ten per floor. Stone belt course at top, accent band between 2nd/3rd floors and stone base now follow each section offset instead of bridging across recesses. West entrance made legible in projecting section 2: double door, stone steps, entablature on three stone columns. Single-story east senior-centre addition kept subordinate. Wall panelization refined 6.4 m to 3.2 m so the painter renderer cannot swallow the proud windows. Footprint kept `too-small` (189.9 m2 fragment vs five-story block; placement centred on fragment remains approximate) — true-footprint verification/rematch is a coordinator/mapping task, not done here (no index edits in this round). Regression/detail: regular window grid, flat roof/parapet retained, no invented ornament.

Saved `rounds/stage-5.gltf` (= `candidate.gltf`), re-rendered `render.png` and visually checked; standalone rebuild verified with `~/.local/bin/uv run python sculpt.py` from the building directory. Status remains **held** pending independent re-judge; judge scores/verdict above unchanged, none fabricated. Only this building directory touched; no index/county README edits.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix this building), 2026-12-31, Iowa
W3-13 held. Verified `candidate.gltf` identical to `rounds/stage-5.gltf`
(md5) and `render.png` fresh for stage 5 (re-rendered in-dir only where
stale). Viewed render, README evidence and `sculpt.py`; NPS Text/Photos
cache-first in `iowa-2026-12-31/nps-cache/` (all cached, no fetch, no 429,
no OSM Overpass). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Regression/detail pass: window regularity/bay rhythm (no bowtie/shard
openings counted from render triangulation alone), silhouette details
(spire/castellation/dormers/fire escape/chimney/cross finials) checked
against nomination text/photos.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 1.0 |
| **Mean** | **2.90** |

Verdict: **HELD** — status: held; publishable: false.
footprint_problem: too-small

Largest discrepancy: Window grid is now clean and regular with stone sills/belt-course ticks, five-story dark-brick flat-roof mass and subordinate east addition read correctly, section offsets visible. Gate failure remains footprint fragment vs five-story block and approximate placement; west entrance pavilion/columns and single-vs-double bay distinction are not legible at this render scale/viewpoint.

Next fixes: Verify true hospital footprint/placement (coordinator rematch/mapping) before geometry polish; then verify west entrance columns/steps and four-section asymmetry in a west-facing render.
