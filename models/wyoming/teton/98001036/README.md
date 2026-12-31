---
nrhp_ref: '98001036'
name: Snake River Land Company Residence and Office
state: wyoming
county: Teton
city: Moose
address: West bank of Snake R. 1/4 mi. N of Moran Jct.
gers_id: b20875dc-a9fc-4942-bf72-160eae096ce3
additional_gers_ids:
- 9526b1ee-a7cb-47ad-9e5c-3b8f6c268940
- 2b42fbf0-759f-4786-940f-3525e876471c
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: 'three contributing footprints modelled together, identified by
  nomination site map + size/position: residence b20875dc v1 (1.4 m, 245.0 m2, stepped
  west notch), blacksmith 9526b1ee v1 (16.7 m W, 29.7 m2), garage 2b42fbf0 v1 (18.6
  m S, 97.9 m2, lean-to notch); 274d9d51 further west is the noncontributing fire
  cache, excluded; anchor is mean of all ring vertices of the three modelled footprints'
lon: -110.5131124
lat: 43.8423056
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001036
sculpt: sculpt.py
anchor:
  lon: -110.5131124
  lat: 43.8423056
  method: footprint-ring-vertex-mean (mean of all vertices of the three modelled footprints;
    sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000009000000bd31a946d4a05bc098f6cdfdd5eb45405618117bd7a05bc044f23a87d7eb4540804f070dd8a05bc052eee30dd5eb4540cd792178d7a05bc05292bfc5d4eb45409e0c8e92d7a05bc0164cfc51d4eb4540621f532dd8a05bc04027ce9bd4eb454020bafb77d8a05bc0d5480158d3eb45400a568b3ed5a05bc06b0e10ccd1eb4540bd31a946d4a05bc098f6cdfdd5eb4540
  bbox:
  - -110.5132122
  - 43.84234
  - -110.5129563
  - 43.8425149
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
gers_ids:
- b20875dc-a9fc-4942-bf72-160eae096ce3
- 9526b1ee-a7cb-47ad-9e5c-3b8f6c268940
- 2b42fbf0-759f-4786-940f-3525e876471c
---

# 98001036 - Snake River Land Company Residence and Office

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = `rounds/stage-5.gltf`, sha256-verified (rounds/stage-1..3 retained)). Rendered NE with `pipeline/manual/render_fit.py` (`render.png`: residence north gable/stone chimney, blacksmith behind, garage at left) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Stage-3 judge mean 2.80 (massing 3.0, openings 2.5, features 2.5, materials 2.5, footprint 3.5), FAIL below pass bar; stage-5 fix applied per JUDGE.md largest fixes, not yet re-judged. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation + site map read; photos viewed)

Text+Photos fetched cache-first sequentially (paced, no 429) to the shared Wyoming NPS cache 2026-12-31; Section 7, continuation pp.1-4 and the site map read, photos viewed (residence all sides and stone chimney, garage/river cache, blacksmith/sign shed, fire cache, interiors). Three contributing buildings. Residence #117 (ca.1926, Buffalo Dorm): 1.5-story log on concrete foundation; central gable block (ridge N-S) with large exterior stone chimney centered in the wider east part of the north gable wall, flanked by picture windows, half-story hopper/1-over-1 windows and wall ladder; 1-story shed-roof east/west wings (east entry flanked by three-sash ribbons, south window bank, NE frame enclosure; west north entry, west/south sliding windows); later shed-roof south addition across the central block (10-light French doors, log-column stoop, east bay window) and smaller gable addition west of it (west entry, south sliding window); saddle-notch logs, cement daubing with lath stops, dark-brown stain, rolled asphalt roofs, concrete-block chimney. Blacksmith #121 (ca.1926): 1-story log rectangle, gable rolled-asphalt roof, east door offset south, north door offset west with awning window, two west awning windows, centered south sliding window. Garage #122 (ca.1940): long 1-story log, side-gable enameled-metal roof, north front in two bays (east office/shop window and infilled garage door with plank pedestrian door, west two 9-light overhead doors), east sliding window, two south fixed windows, west lean-to on three log columns.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[98001036] candidates identified against the nomination site map (117 residence, 121 blacksmith west of it, fire cache westmost, 122 garage south) and by size/position convergence: residence `b20875dc-a9fc-4942-bf72-160eae096ce3` v1 (245.0 m2, dist 1.4 m, stepped outline whose west notch is the gable addition), blacksmith `9526b1ee-a7cb-47ad-9e5c-3b8f6c268940` v1 (29.7 m2, 16.7 m west), garage `2b42fbf0-759f-4786-940f-3525e876471c` v1 (97.9 m2, 18.6 m south, west lean-to notch). Candidate `274d9d51` further west is the noncontributing fire cache and is excluded, not modelled. All three contributing buildings are modelled together, so footprintProblem: `one-of-several`. Anchor is the mean of all ring vertices of the three modelled footprints, unverified, never the NRHP point.

## Stages

1 Massing: residence central gable block + shed east/west wings + south shed and west gable additions, tapered stone chimney with pots/hood, concrete-block chimney; blacksmith gable rectangle; garage side-gable block with columned west lean-to. 2 Openings/features: documented doors/windows per elevation for all three buildings, French-door stoop with log columns, east bay, wall ladder, garage overhead/infilled doors. 3 Materials: concrete foundation bands, log-course shadow lines, flush corner stacks, fascia bands, imitation-log NE enclosure panel. Render viewed: north stone chimney, layered shed/gable roofs and the three-building cluster read against the photos/site map.

5 Fix (judge largest: pale smooth chimney, garage glass wall, merged residence roofs): massive strongly tapered rubble chimney (2.35 m base, roof-mat stone with dark coursing and proud rubble blocks, slab cap, pots/hood kept), garage west doors solid board panels with lights only in the top row, east infill as horizontal-board patch with solid plank pedestrian door, residence central ridge raised to 6.85 m with wing/addition shed roofs lowered and dark fascia/ridge/junction breaks, larger picture windows (1.55 m W, 1.05 m E, 0.82-2.68 m) flanking the chimney. All three contributing footprints/anchor unchanged; fire cache still excluded. Fresh `render.png` viewed.

## Palette / heights

Dark-brown stained logs (clapboard texture carries log coursing), dark rolled-asphalt/metal roofs, pale stone chimney, dark openings. Heights photo-estimated (no Overture heights): residence central eave 4.4 m, ridge 6.6 m, chimney hood 7.4 m; wings/additions 3.0-4.3 m; blacksmith ridge 4.35 m; garage ridge 5.0 m.

## Gaps / unmodelled complex members

Noncontributing fire cache deliberately excluded; removed icehouse not modelled. Interior finishes, petrified-wood chimney inclusions and sash light patterns abstracted. No Mapillary needed; NPS photos + site map were sufficient.

## Judge reviews

# 98001036 — Snake River Land Company Residence and Office — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`/`README.md`, building
`README.md`, nomination Section 7 + continuation pp.1–4 and photos in the
Wyoming NPS cache, and compared `render.png` against them.
footprintProblem: `one-of-several` (residence + blacksmith + garage modelled
together; noncontributing fire cache excluded).

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`df2f62efb0e121f2d537632c01466817ddb041ba1dcbb8940db0f438200dcd81`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **2.80** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **Stone chimney is a pale smooth tower (largest).** Photos: a massive,
   strongly tapered rubble chimney of angular tabular rock and river cobbles
   (with petrified-wood inclusions), broad at the base, two ceramic pots under
   a metal hood. Render shows a narrow, near-uniform, pale-cream slab that
   reads as stucco/concrete and dominates the north elevation by brightness,
   not mass. Widen/taper it, darken to mixed stone tones with coursing/rubble
   texture, and keep the pots/hood.
2. **Garage north front is a glass wall.** Documented/photo: east office/shop
   window + infilled garage door with plank pedestrian door and horizontal-board
   patch; west two solid nine-light overhead doors (lights only in the top
   row). Render shows the whole front as dark glazing with mullion grids.
   Make the overhead doors solid log/board panels with a single row of small
   lights, and show the infill patch + pedestrian door.
3. **Residence roofs merge into one dark blob.** Central 1.5-story gable block,
   shed east/west wings, south shed addition and west gable addition are
   present but barely separable in the render; the central block hardly rises
   above the wings and the north picture windows flanking the chimney read
   small. Sharpen ridge/eave breaks and height steps between components, and
   enlarge the flanking picture windows.
4. Keep: all three contributing buildings present at site-map positions, fire
   cache excluded, dark-brown log walls, blacksmith gable rectangle and garage
   west lean-to on columns — those are right. Footprint fit capped at 3.5:
   three-footprint cluster with a mean-of-vertices anchor is inherently
   unverified.

---

## Independent re-judge after stage 5

Independent critical judge (did not sculpt). Read `SKILL.md`, building
`README.md`, prior `JUDGE.md`, nomination text in the Wyoming NPS cache
(Section 7 + continuation + site-map evidence in README), and compared
`render.png` against them. footprintProblem: `one-of-several` (all three
contributing buildings modelled; noncontributing fire cache excluded).

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`442c45840b66524c0541b0f4e159f148bbced72494e95c83f3115a20ec4917db`, both).

### Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

### Largest fixes

1. **Chimney swung from pale slab to black checker tower (largest).** It is
   now tapered and massive, but in the render it reads as a near-black
   chequered stack, not angular tabular rock/river cobbles in mixed stone
   tones, and the large picture windows documented flanking it on the north
   elevation still barely read. Lighten to mid mixed-stone tones with
   irregular coursing (no regular checker grid) and enlarge/brighten the
   flanking picture windows so the chimney-plus-windows composition reads.
2. **Residence roofs still merge; garage doors still illegible.** Central
   gable, shed wings and south/west additions remain one dark roof mass
   with weak height/eave breaks from the NE render. On the garage, the two
   solid nine-light overhead doors now blend into the log wall leaving a
   floating row of top lights, and the east infill patch + plank pedestrian
   door are not separable. Sharpen component steps/fascia contrast, and
   outline the overhead-door panels and infill patch as distinct board
   fields.
3. Keep: all three contributing buildings at site-map positions, fire cache
   excluded, dark-brown log walls, blacksmith gable rectangle, garage west
   lean-to on columns. Footprint fit stays capped at 3.5: three-footprint
   cluster, mean-of-vertices anchor unverified. Regression check: solid
   garage doors and tapered chimney are real gains; checker regularity is
   a new material defect to remove, not detail to keep.
