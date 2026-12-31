---
nrhp_ref: '73001935'
name: Wyoming State Capitol
state: wyoming
county: Laramie
city: Cheyenne
address: 24th St. and Capitol Ave.
gers_id: 51a89435-1bcf-4e90-9337-3d743f90923d
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: candidate 51a89435 v2 named "Wyoming State Capitol" (2690.8 m2,
  score 145.0, point-in-footprint; dist 0.0m; polygon-overlap 1.00 of footprint; name-sim
  1.00 "Wyoming State Capitol"); see Match decision below
lon: -104.8202683
lat: 41.1402794
eave_height_m: 14.5
total_height_m: 44.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001935
sculpt: sculpt.py
anchor:
  lon: -104.8202683
  lat: 41.1402794
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000330000008ced5ae784345ac0ee8b95e2f49144401a85c9f987345ac0cb31b495f29144408bb6741687345ac0e50929e4ef914440f680d48187345ac01432a193ef9144409d4f786487345ac0d919f043ef914440143e5b0787345ac0b02ab121ee91444091312da086345ac0a5822ff1ec914440bb82c87d86345ac0bd3ac780ec914440bb0f9b2386345ac03f19e3c3ec91444009de904685345ac04de77926ea9144403552a51c82345ac0a5f8f884ec914440fff62b5382345ac0c225112bed9144406b85443580345ac0929b3cc0ee914440ac8bdb6880345ac0b5cd435cef914440a1cc50267f345ac02655db4df091444060afb0e07e345ac032bbdd81f0914440a11408967e345ac0cd6b36a0ef9144406187d62f7d345ac0d8e5a5acf0914440b515a0127c345ac019bb8e82f191444008701f5e7c345ac03d49ba66f2914440c7b4dbd37a345ac0e3b5018ef3914440bb4ed99f7a345ac02ac423f1f2914440a571039978345ac059428875f4914440a52ce86278345ac065941dd1f3914440b85e2e3d75345ac06aa7412cf69144401daed51e76345ac03f92edd7f89144406a0602ae75345ac0f827a72cf99144408ec23fb676345ac032d8c34dfc914440b1af2b1c77345ac049be6d01fc9144408744ebf277345ac07279628cfe914440569dd5027b345ac0799e2e41fc914440981936ca7a345ac04a343795fb914440194e3ee27c345ac0cdbc6603fa914440b4e4f1b47c345ac07401d479f99144407e13af577d345ac0277e3100f99144403d80457e7d345ac0630cace3f89144402b40ca3e7e345ac063546353f891444084e453b67e345ac0f7dfefbcf9914440781f91007f345ac003bcbb84f991444089a18b3c7f345ac09861ed39fa914440718a332b80345ac0c2fa3f87f9914440d6c56d3480345ac01bfe8980f99144404d80064081345ac027220db8f8914440055e770481345ac0283cb203f89144408237a45181345ac00a99d0c9f791444088b25cdb80345ac0c90b9f63f6914440fa3c900681345ac01ddce742f69144406432665c82345ac0ca9b0d43f5914440769d578682345ac0295c8fc2f59144401b4c1eaa84345ac071283229f49144408ced5ae784345ac0ee8b95e2f4914440
  bbox:
  - -104.8207993
  - 41.1399582
  - -104.8196557
  - 41.1405807
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001935 - Wyoming State Capitol

Bespoke sculpting script `sculpt.py` (no arguments, writes `rounds/stage-1..3.gltf` and `candidate.gltf` beside itself; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 and continuation sheets read, photos viewed (construction view, 1888 south front, 1910 south front). Three-and-a-half-story French Renaissance grey Rawlins sandstone capitol, about 300 ft long x 83-112 ft wide, roof about 60 ft, gold-leafed dome and pinnacle 146 ft; broad south portico with two groups of four Corinthian columns, triangular pediment and chimney stack above, lesser north/west entrances, pillars/pilasters with Corinthian capitals, arched attic windows below the cornice, low-hipped low-vaulted roof (mansard rejected in the design), hexagonal skylight cupolas with flagstaffs on each wing, storeyed double-columned lantern, balustrades, string courses, crowning decorative cornice, rectangular French plate-glass windows. Grounds/statues/Liberty Bell replica/plaza are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[73001935] top candidate 51a89435-1bcf-4e90-9337-3d743f90923d v2 named "Wyoming State Capitol" (OpenStreetMap, 2690.8 m2, score 145.0, point-in-footprint, polygon-overlap 1.00, name-sim 1.00) -- identity firm; uv outline 96.1 x 35.1 m vs documented 91.4 x 25.3-34.1 m, H-plan recessed centre/projecting wings and porticos tracking the outline. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: H-plan end wings, recessed centre, south/north porticos, low-hipped roofs, wing pediments and chimney stacks, hexagonal skylight cupolas with flagstaffs, dome drum/colonnade/gold dome/lantern/pinnacle to the documented 146 ft. 2 Openings/features: eight south portico columns in two groups of four, north/west/east entrances with steps, large arched window over the south portico, four window rows (basement/first/second/arched attic) on south/north/end facades, drum and colonnade openings. 3 Materials: string courses, crowning cornice with brackets, south pilasters, portico and lantern balustrades; grey sandstone stone texture, dark roof/windows, gold dome in the accent material. Render (SE, south front, matching the 1910 photo viewpoint) viewed: long H-plan, central gold dome, portico and cupolas read against the photos.

## Palette / heights

Grey Rawlins sandstone walls (stone texture carries the colour), grey low-hipped roof and dark plate-glass windows, pale trim, gold-leafed dome/lantern/pinnacle. Heights: documented roof about 60 ft, pinnacle 146 ft = 44.5 m; eave 14.5 m and hip top 17.6 m estimated from photos.

## Gaps / unmodelled complex members

Single-building listing (grounds/memorials not modelled). Corinthian capital carving, pediment sculpture and interior rotunda not modelled; window bay count regularised from the photos. No Mapillary needed; NPS photos were sufficient.

## Stage-5 fix (2026-12-31, pending re-judge)
Per JUDGE.md (3.20 HELD, footprintProblem none): south portico rebuilt as an open projecting volume -- triangular pediment, entablature/balustrade, eight columns in two groups of four with bases/capitals, broad steps, dark entrance and enlarged mullioned arched window above; dome assembly raised/segmented (taller drum, colonnade storey, less bulbous gold dome, columned lantern/domelet/pinnacle to 44.5 m); window bays regularised onto the walls that exist (wings vs recessed centre, removing stage-3 double-placed rows) with pilasters between bays; walls lightened to pale grey sandstone; hexagonal cupolas/flagstaffs and chimneys enlarged. FOOTPRINTS/anchor unchanged. `candidate.gltf` == `rounds/stage-5.gltf`; judged stage-1..3 not rewritten. Rendered south-front/SE vs 1888/1910 photos and viewed.

## Judge reviews

# 73001935 Wyoming State Capitol — Stage 3 Judge

Independent judge (not the sculptor), critical review per SKILL.md against cached nomination Section 7/photos, README and render.png. `candidate.gltf` verified identical to `rounds/stage-3.gltf` (md5 66072181924c5d3a8d10b6eadcef7c58).

Identity: firm — named Overture footprint, point-in, name-sim 1.00, H-plan outline tracks documented ~300x83-112 ft.
footprintProblem: none

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 2.5 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.20** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean and openings fail. Ship with quality noted; iterate.

## Largest discrepancy
South front identity is diluted: in the render the broad portico reads as thin vertical stripes on a flat recessed wall, with no legible triangular pediment, two-groups-of-four Corinthian columns, steps/entrance hierarchy, or large arched window above it as in the 1888/1910 photos; the gold dome is a squat hemisphere with a token conical lantern rather than the taller tiered drum/colonnade/storeyed double-columned lantern/pinnacle (146 ft). Wing facades are partly blank panels while centre windows are dense, dark and irregular — a detail regression against the regular rectangular French plate-glass rows and arched attic row in Section 7/photos.

Other: low-hipped (not mansard) roof, long H-plan, wing cupolas and gold dome are correct in principle, but cupolas read as tiny grey pyramids, chimney stacks/pilasters/cornice/balustrades barely read, and grey Rawlins sandstone renders dark taupe-brown.

## Stage-5 fixes
1. Rebuild south portico as a projecting volume: pediment, 8 columns in two groups of four with capitals/bases, balustrade, broad steps, dark entrance, and the large arched window centred above/behind it; echo lesser north/west entrances legibly.
2. Raise/segment dome assembly: taller drum with arched colonnade openings, less bulbous gold dome profile, storeyed lantern with columns, domelet and pinnacle to documented proportion.
3. Regularise all window bays (basement/first/second/arched attic) with consistent size/rhythm on centre and both wings; remove dense overlapping dark slits and blank wing panels.
4. Lighten walls to pale grey sandstone, distinguish roof/trim; make hexagonal skylight cupolas + flagstaffs and chimney stacks read at map scale.
5. Re-render south-front (1910 viewpoint) and SE oblique for re-judge.

## Stage-5 re-judge (independent, 2026-12-31)
`candidate.gltf` verified identical to `rounds/stage-5.gltf` (md5 696106b6e0b9a8e96a82d135c9fb8887). Render vs cached NPS 1888/1910 south-front photos + Section 7. footprintProblem: none.

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.40** |

**Verdict: HELD** — pass bar mean>=3.5, no category <3, footprint>=3; mean fails (was 3.20). Ship with quality noted; iterate.

Largest discrepancy: identity now reads (projecting pedimented portico with column groups/steps, tiered gold dome, regularised bays, wing cupolas), but the large arched window above the portico is still not legible behind the low pediment, drum/colonnade openings are black slabs, cupolas remain small grey pyramids with chimneys/balustrades barely reading, and walls render taupe-grey rather than pale grey Rawlins sandstone; window rows are regular but dense/small with the arched attic row indistinct.

Regression/detail: no regression vs stage 3 — double-placed/irregular window rows and blank wing panels removed, portico/dome silhouette closer to photos (lantern/pinnacle present, not a spire/statue error); remaining defects are legibility/proportion, not new complexity.
