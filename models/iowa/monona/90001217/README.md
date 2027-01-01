---
nrhp_ref: '90001217'
name: Trinity Memorial Episcopal Church
state: iowa
county: Monona
city: Mapleton
address: 302 S. Seventh St.
gers_id: 02571336-4a25-477b-808f-6e6f2c235bde
status: held
held_reason: "Below bar (mean 3.30): footprint is main rectangle only (154.7 m2, no transept/apse/tower projection) vs documented 33x63 ft church, footprint fit 2.5; eyebrow dormers barely legible as tiny roof marks."
footprint_problem: too-small
lon: -95.7885075
lat: 42.1630575
eave_height_m: 5.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001217
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: "Below bar (mean 3.30): footprint is main rectangle only (154.7 m2, no transept/apse/tower projection) vs documented 33x63 ft church, footprint fit 2.5; eyebrow dormers barely legible as tiny roof marks."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31 Iowa W3-13 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.7885075
  lat: 42.1630575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000177e703e75f257c05281936de01445403315e29178f257c05281936de01445403315e29178f257c0c45c52b5dd144540177e703e75f257c0c45c52b5dd144540177e703e75f257c05281936de0144540
  bbox: [-95.788609, 42.163016, -95.788406, 42.163099]
publishable: false
---

# 90001217 - Trinity Memorial Episcopal Church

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

Victorian Gothic/Romanesque church 33x63ft, reddish brick trimmed brown sandstone, rusticated stone foundation/entry/belfry quoins, pointed-arch stained glass with stone drip molds, wall buttresses. Entrance west double door in tower; small portico sandstone pillars and arch, five cut-stone steps, tin gabled porch roof, dentil frieze. NW-corner tower castellated, flat roof, pointed-arch bell openings three sides, bell visible. Front gable large central stained window flanked by small singles, trefoil window in peak, cross-shaped sandstone finials each gable. Medium window centre of north and south sides flanked by buttress pilasters, small windows beside; cross-gabled roof, steep asphalt shingles, parapeted gable ends, north organ extension and south sacristy extension, east apse with hipped roof and four small windows, triangular eyebrow dormers 2 north / 3 south. Photo 1 confirms castellated tower, portico, front lancets.

## Match decision / footprintProblem

Candidate 02571336 score 35.5 dist 4.5m area 154.7m2 rectangle 16.8x9.2m vs documented 19.2x10.1m and no transept/apse/tower projection: main rectangle only. Modelled at documented size centred on footprint. footprintProblem too-small.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.52, 0.3, 0.24, 1], roof [0.3, 0.28, 0.27, 1], accent stained glass [0.24, 0.3, 0.42, 1], trim baseColorFactor patched to brown sandstone [0.63, 0.49, 0.37, 1], texture brick.
Eave 5.2 m, total 10.6 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Eyebrow dormers simplified to small roof boxes; trefoil/rose detail simplified; heights from photo proportion; apse polygonal form approximated rectangular.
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
| Massing/roof | 3.5 |
| Openings/bays | 2.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

Verdict: **HELD** — ships with quality noted, held below bar; stage-5 fix round required, then independent re-judge.
footprint_problem: too-small

Largest discrepancy: Pointed-arch stained-glass windows fragment into white/blue shards and tower bell openings are illegible; eyebrow dormers render as small purple boxes on the roof, not triangular eyebrow dormers. Footprint is main rectangle only (154.7 m2 vs documented 33x63 ft with transept/apse/tower).

Stage-5 fix list:
1. Rebuild pointed-arch windows as clean regular lancets with brown-sandstone drip molds; large front window + flanking singles + trefoil, side medium/small windows, four apse windows.
2. Replace purple eyebrow-dormer boxes with low triangular eyebrow dormers (2 north / 3 south) in roof material.
3. Make NW castellated tower bell openings (pointed-arch, three sides, bell) and west portico/double door/five steps legible; strengthen sandstone quoins/trim vs red brick.
4. Footprint: keep too-small; modelled at documented size centred on footprint — mapping task to capture transept/apse/tower projection.

## Stage-5 fix round (2026-12-31, held pending re-judge)

Pointed-arch windows rebuilt as clean regular lancet panels proud of the walls (stepped pointed tiers with sandstone drip-mold/sill trim; no white/blue shards): large front window + flanking singles + trefoil disc, medium/small side windows, sacristy/organ windows, four apse windows. Purple eyebrow-dormer boxes replaced with low triangular eyebrow dormers in roof material (2 north / 3 south) with small lights. NW castellated tower bell openings rebuilt dark pointed-arch on three sides with visible bells; west portico double door, pillars, entablature/dentil band and five steps retained/strengthened; alternating rusticated sandstone quoins added at tower corner; east gable cross finial added to match west. Invented tall windows previously placed on the north nave wall removed (regression fix). Footprint kept `too-small` (main rectangle only; modelled at documented size centred on footprint; mapping task for transept/apse/tower projection still owed).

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
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.30** |

Verdict: **HELD** — status: held; publishable: false.
footprint_problem: too-small

Largest discrepancy: Stage-5 fixes largely verified: clean blue pointed-arch lancets with sandstone trim, castellated NW tower with dark bell opening, cross finials (not spires), apse with four windows, red brick/brown sandstone palette; no purple dormer boxes or shard windows. Remaining gate failure is footprint: main rectangle only, modelled at documented size centred on it. Eyebrow dormers are now roof-coloured but read only as tiny dark marks, not triangular dormers, and tower/portico front is partly out of render view.

Next fixes: Mapping task to capture transept/apse/tower projection in footprint; enlarge/clarify triangular eyebrow dormers (2 north/3 south) without returning to boxes.
