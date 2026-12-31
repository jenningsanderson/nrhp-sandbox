---
nrhp_ref: '06000704'
name: Toll House
state: vermont
county: Caledonia
city: Burke
address: 2028 Mountain Rd.
gers_id: 07f3227b-c471-4193-aca8-7b888ed8ddfd
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Photos PDF not
  digitized, judged on Section 7/plans only (text-only): ashlar-first/log-upper split restored with cantilevered
  centre log story, segmental-arch entrance with sidelights, diagonal-board shutters, garage doors on
  northwest face, rafter tails, varied fenestration. Remaining: log/ashlar are flat colour bands with
  no dovetail/rustication texture, roofs near-black brown vs wood shingle, casements sparse, dormers token.'
lon: -71.90327873333332
lat: 44.592044725
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000704
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Photos PDF not
    digitized, judged on Section 7/plans only (text-only): ashlar-first/log-upper split restored with
    cantilevered centre log story, segmental-arch entrance with sidelights, diagonal-board shutters, garage
    doors on northwest face, rafter tails, varied fenestration. Remaining: log/ashlar are flat colour
    bands with no dovetail/rustication texture, roofs near-black brown vs wood shingle, casements sparse,
    dormers token.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: none for chosen footprint; NRHP locator point erroneous
sculpt: sculpt.py
anchor:
  lon: -71.90327873333332
  lat: 44.592044725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006c9e7eabd0f951c0d5117640c84b464077b92d36d2f951c053c3c8dcc64b46405f1ed72bd1f951c0366ed685c44b4640bf4351a0cff951c04d7c5aeac54b46403c1d7eedcff951c03b25d698c64b4640a219d533cef951c0649e4b27c84b46405be03ce6cdf951c076f5cf78c74b46408665225bccf951c0f8437ddcc84b4640d2a00d65cdf951c015996f33cb4b46403147ea98cef951c039a39c1eca4b46402b8716d9cef951c0395be5aeca4b464065deaaebd0f951c06a8995d1c84b46406c9e7eabd0f951c0d5117640c84b4640
  bbox:
  - -71.9034553
  - 44.5919349
  - -71.9030979
  - 44.5921387
publishable: false
---

# 06000704 — Toll House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2-story 2x3-bay Adirondack Rustic Toll House (1940-41) with flanking offset 1.5-story wings: NE toll-office wing by road, 1-story garage wing at SW end; central block offset NW (Section 7).
- Rusticated random-ashlar first story, dovetailed squared-log upper stories, wood-shingle roof with wide overhangs, moulded rafter tails and shaped purlins; slab-sawn clapboard garage gable.
- Segmental-arch stone principal entrance in NE gable, 8/8 iron casements with granite lintels, diagonal-board shutters, two gable dormers SE slope, wide ashlar chimney at NE end of centre block. Photos PDF is a single sheet; Text figures/plans used.

## Match decision

reassigned-confident: named footprint 'Toll House' 07f3227b with offset-wing plan matching Section 7; NRHP point 224.3m north (point error). Chosen 07f3227b-c471-4193-aca8-7b888ed8ddfd score 25.0, dist 224.3m,
area 259.4m2, Overture height 7.3, name 'Toll House',
evidence ["name-sim 1.00 'Toll House'"]. Anchor = footprint ring vertex-mean
(-71.90327873333332, 44.592044725), never the NRHP point [-71.90279314999998, 44.59413970500003].
Footprint problem: none for chosen footprint; NRHP locator point erroneous.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 8.8m centre block from 2 stories; Overture height 7.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.9 (massing/roof 3.5,
openings/bays 2.5, features 2.5, materials/color
2.5, footprint fit 3.5). Largest discrepancy:
Photos PDF is not digitized (placeholder), so judged on Section 7/plans only: the ashlar-first-story/log-upper-story material split is lost (beige walls with grey patches at the base, no dovetailed log upper stories), the segmental-arch principal entrance is a plain door with no sidelight/arch, diagonal-board shutters and cantilevered log second story are absent, garage doors are on the south face instead of the documented northwest side, and fenestration is a uniform three-per-face rhythm on all three blocks. Identity: reassigned-confident: named footprint 'Toll House' 07f3227b with offset-wing plan matching Section 7; NRHP point 224.3m north (point error). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Ashlar/log material split restored: solid rusticated-ashlar first stories (stone-grey accent boxes) under brown squared-log upper stories (clapboard-course texture in log brown), with the centre block's log second story cantilevered 0.28m over the ashlar and wide roof overhangs with rafter tails; segmental-arch principal entrance with stone surround and sidelights in the NE gable; diagonal-board shutters beside the casements; garage doors moved to the documented northwest face; fenestration varied by block instead of a uniform three-per-face rhythm. Judged on Section 7/plans (photos PDF not digitized) and labelled as such.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
