---
nrhp_ref: '75001902'
name: First United Methodist Church
state: wyoming
county: Laramie
city: Cheyenne
address: NE corner of 18th St. and Central Ave.
gers_id: ba92d95c-b614-4165-8f68-4f2240971572
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged footprint (church merged with 1967 educational complex east/north);
  church modelled in SW portion at documented size, north wall inferred, complex unmodelled
footprint_evidence: candidate ba92d95c v2 named "First United Methodist Church" (2619.9
  m2, score 115.0, point-in-footprint; dist 0.0m; name-sim 1.00 "First United Methodist
  Church"); see Match decision below
lon: -104.8149353
lat: 41.1353889
eave_height_m: 7.6
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001902
sculpt: sculpt.py
anchor:
  lon: -104.8149353
  lat: 41.1353889
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000013000000fdf9b66029345ac04f7d7b325a9144404679e6e530345ac0f8a57ede549144409b0a4c022f345ac0665aacf24e914440e2d3522f2e345ac0fbd1cb834f914440669e019a2d345ac06def09c84d914440498e2a792b345ac0ae7c3b2e4f914440a31e47182b345ac0a3d4b9fd4d91444074fc06dc29345ac078978bf84e9144408b0d277a2a345ac03688201851914440a5e8370227345ac0a00491a05391444010a2c6ce25345ac02ae09ee74f914440c0a442861f345ac0abac12d154914440ba0fe5b020345ac0f1660dde57914440fb5a971a21345ac09e3aa0b6579144408324fd0722345ac0f0a254675a9144407246de8321345ac031ee06d15a9144407745950623345ac0706fc8505f9144406868f28329345ac090c82d9c5a914440fdf9b66029345ac04f7d7b325a914440
  bbox:
  - -104.8154845
  - 41.1351862
  - -104.8144241
  - 41.1357213
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001902 - First United Methodist Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `rounds/stage-1..3.gltf` and `candidate.gltf` beside itself; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 and continuation sheet read, photos viewed (southwest view looking northeast at main entrance, 1974; south/east ends with later additions, 1979). Two-story semi-Gothic Wyoming red sandstone church begun 1890, completed 1894, original about 91 x 55 ft, rear extended 1928 to 126 ft total length, east extension 1950 to 60.4 ft total width, entrance indentation in the plan; steeply pitched roof, three-story tower with pyramidal roof, decorative finial and four small corner turrets (stone caps replaced by metal), twenty-seven stained-glass windows installed about 1900 including the rose window fronting 18th Street. The 1967 educational complex east of the church is a separate later complex, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[75001902] top candidate ba92d95c-b614-4165-8f68-4f2240971572 v2 named "First United Methodist Church" (2619.9 m2, height 6.11 m, score 115.0, point-in-footprint, name-sim 1.00) -- identity firm by name/point, but uv outline about 80 x 41 m against the documented 126 x 60.4 ft (38.4 x 18.4 m) church. footprintProblem: `merged footprint` -- the outline merges the church (southwest portion; stepped south front and tower projection track the outline) with the 1967 educational complex to the east/north; the church is modelled in the southwest portion at its documented size, its north wall inferred inside the merged outline, and the complex remainder is left unmodelled. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main block, west lancet gable wing and east rose-window gable wing on the south front, corner tower with pyramidal roof, four corner turrets and finial, gable finials, chimney. 2 Openings/features: rose window with flanking lancets and lower windows on the east gable, tall lancet group on the west gable, tower paired lancets and belfry openings, gabled entrance porch with steps, west/east/north gothic windows (north/east partly inferred inside the merged outline). 3 Materials: corner buttresses with caps, string course and eave bands, tower stage bands; red sandstone stone texture, dark steep roof, stained-glass accent. Render (SW, main entrance/tower between the two south gables, matching the 1974 photo viewpoint) viewed: twin gables, tower and rose window read against the photo.

## Palette / heights

Wyoming red sandstone walls (stone texture carries the colour), dark steeply pitched roof, stained-glass accent, pale trim. Heights: documented 126 x 60.4 ft plan after extensions; eave 7.6 m and tower finial 21.0 m estimated from photos.

## Gaps / unmodelled complex members

1967 educational complex unmodelled, see footprintProblem; north wall/east-end detail inferred inside the merged outline and labelled as such; stained-glass tracery and interior not modelled. No Mapillary needed; NPS photos were sufficient.

## Stage-5 fix (2026-12-31, pending re-judge)
Per JUDGE.md (3.10 HELD, footprintProblem merged -- unchanged, 1967 educational complex unmodelled, church not stretched, north wall inferred): string course removed and eave trim segmented between (never across) the tall lancets/rose; rose enlarged with stone ring and tracery spokes plus taller flanking lancets; east gable roof steepened; entrance rebuilt as a dark arched doorway in a trim surround under the porch gable; tower belfry regularised to paired lancets; red sandstone lightened. FOOTPRINTS/anchor unchanged. `candidate.gltf` == `rounds/stage-5.gltf`; judged stage-1..3 not rewritten. Rendered SW/south front vs 1974 photo and viewed.

## Judge reviews

# 75001902 First United Methodist Church — Stage 3 Judge

Independent judge (not the sculptor), critical review per SKILL.md against cached nomination Section 7/photos, README and render.png. `candidate.gltf` verified identical to `rounds/stage-3.gltf` (md5 40641d29e4c0c315ddfed070c3551fd6).

Identity: firm — named Overture footprint, point-in, name-sim 1.00; caveat is merged extent, not identity.
footprintProblem: merged

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.10** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean and footprint fail. Ship with quality noted; iterate. Do not stretch the church to fill the merged outline.

## Largest discrepancy
Footprint/rooting: the ~80x41 m / 2619.9 m2 outline merges the documented 126x60.4 ft (38.4x18.4 m) church with the 1967 educational complex east/north; the church modelled in the SW portion at documented size therefore occupies well under half its GERS footprint, its north wall is inferred inside the outline, and the complex remainder is empty — recognisable church, unrooted map model.

Other: twin south gables, central three-storey tower with pyramidal roof/finial/four corner turrets, rose window and tall lancets read well against the 1974 SW photo. But horizontal string/eave bands cut straight through the west lancets (detail regression), the rose is a plain navy disc without tracery ring/spokes and sits on a flattened east front, the entrance porch door reads as a lancet window, east roof pitch/massing is low behind the tower, and Wyoming red sandstone renders smooth saturated brick-red with navy glass.

## Stage-5 fixes
1. Coordinator/index: keep footprintProblem=merged prominent; verify SW-corner placement/orientation of the documented-size church within the outline against imagery/survey corners, label north wall inferred and 1967 complex unmodelled — footprint fit cannot pass on geometry alone until rematch/split or verified placement is recorded.
2. Remove/segment string courses so they never cross lancet/rose openings; restore regular bay rhythm.
3. Rose window: enlarge to photo proportion with stone ring, spokes/tracery and flanking lancets; steepen east gable/roof and clarify main roof behind tower.
4. Entrance: arched doorway (not window), porch gable/steps per photo; tower turret caps/finial and belfry openings regularised.
5. Variegate/lighten red sandstone texture; re-render SW 1974 viewpoint and south/east view for re-judge.

## Stage-5 re-judge (independent, 2026-12-31)
`candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 dedc6913e0253bdab36ad717701c546f). Render vs cached NPS 1974 SW / 1979 photos + Section 7. footprintProblem: merged footprint, 1967 educational complex unmodelled, north wall inferred — partial component cannot pass footprint fit alone.

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.20** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean and footprint fail (was 3.10). Ship with quality noted; do not stretch church to fill merged outline.

Largest discrepancy: footprint/rooting unchanged — documented 38.4x18.4 m church in SW portion occupies well under half the ~80x41 m merged outline, complex remainder empty, north wall inferred. Church itself reads well (twin gables, tower/turrets/finial, spoked rose, arched doorway), but rose is now slightly oversize vs photo, west lancets are tall navy slabs, and red sandstone still renders smooth saturated brown-red.

Regression/detail: no regression vs stage 3 — string/eave bands no longer cut through lancets/rose, bay rhythm regular, entrance reads as door not window; rose tracery is evidenced detail, only its scale overshoots.
