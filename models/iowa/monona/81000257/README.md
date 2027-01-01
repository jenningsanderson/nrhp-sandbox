---
nrhp_ref: '81000257'
name: Monona County Courthouse
state: iowa
county: Monona
city: Onawa
address: Iowa Ave.
gers_id: 7418d582-eac3-4cde-849e-525b754cfea9
status: finished
held_reason: ""
footprint_problem: none
lon: -96.09245535
lat: 42.02711453
eave_height_m: 9.6
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000257
quality:
  verdict: PASS
  score: 3.60
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: ""
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-13; agent cbf17f1c-6e8d-44cd-b7c3-661f00c158dd"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.09245535
  lat: 42.02711453
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000007000000a0b7c205ea0558c0b4cde8a27c03454063a70ea8ed0558c07f445db57c0345402d1e83baed0558c0f4a78dea74034540dca799a4e80558c0ee748cd0740345406b4b789de80558c0ec681cea770345402f72aa10ea0558c02825a9f177034540a0b7c205ea0558c0b4cde8a27c034540
  bbox: [-96.0926348, 42.0270024, -96.0923227, 42.0272433]
publishable: true
---

# 81000257 - Monona County Courthouse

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

1891-92 Victorian Romanesque courthouse, brick and stone, exterior painted yellow with white trim, aluminium sash, one-story additions on each side (inventory). Light in colour vs Adair County twin; small recent brick addition. Photo 1: two-and-a-half/three-story block facing south to Iowa Avenue, steep dark hipped roof, tall central tower with arched belfry openings and pyramidal spire, projecting corner pavilions with gables, round/segmental-arched windows in regular bays on two floors, central arched entrance, low side additions. Nomination text is a thin Iowa Site Inventory; form taken chiefly from photo + footprint.

## Match decision / footprintProblem

Candidate 7418d582 score 61.7 dist 3.3m area 562.9m2 named Monona County Courthouse; L outline = main block 18.7x26.2m plus SE one-story addition. footprintProblem none.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.82, 0.72, 0.5, 1], roof [0.26, 0.24, 0.23, 1], accent [0.22, 0.24, 0.28, 1], texture brick.
Eave 9.6 m, total 21.0 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- No dimensions/heights in nomination; heights and bay counts from photo proportion; west one-story addition in photo is outside footprint outline and only east addition modelled; stone trim simplified.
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
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.60** |

Verdict: **PASS** — publishable.
footprint_problem: none

Largest discrepancy: West one-story addition visible in photo is outside the footprint and unmodelled; white stone trim is weak against yellow painted brick. Otherwise massing, tower/spire, corner pavilions, regular arched bays and east addition match photo/footprint.

Optional improvements (not required for pass):
1. Optional improvement only (pass): add west one-story addition if footprint/coordinator allows; strengthen white trim/bands. No stage-5 required for pass.
