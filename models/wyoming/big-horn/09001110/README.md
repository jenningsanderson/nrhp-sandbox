---
nrhp_ref: 09001110
name: Carey Block
state: wyoming
county: Big Horn
city: Greybull
address: 602 Greybull Ave.
gers_id: 17c21fff-eefc-49ca-a87e-275154e4482a
status: held
lon: -108.05559307
lat: 44.48916137
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001110
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; merged footprint; main/wing split estimated, NRHP point offset
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.05559307
  lat: 44.48916137
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000007000000b0e0230791035bc0eac7cb3f9f3e46403834c06092035bc0fc04ab459f3e4640d9147e5f92035bc00ce5e901983e4640b3f5679a8b035bc017efc7ed973e46408976ba988b035bc0fc04ab459f3e46409b3dd00a8c035bc06140e54e9f3e4640b0e0230791035bc0eac7cb3f9f3e4640
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; merged footprint; main/wing split estimated, NRHP point offset
---

# 09001110 - Carey Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix; no stage-4, judge gate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD at stage 3; stage 5 PENDING-REJUDGE**.

## Evidence

Section 7: 1916 two-storey reinforced-concrete/red-brick block 75x80 ft, NW corner Greybull Ave/N Sixth; parapet, brick piers/bays, cornice band + projecting sheet-metal cornice, diamond brick band, coping; corner glass-block infill, Greybull Ave storefronts + hotel entrance/signs, upper double-hung sash; rock-faced concrete-block W/N walls; one-storey north garage wing, two-bay brick Sixth facade, canopy, vehicle door north. Exterior photos (front, corner, east side, rear) viewed.

## Match decision

REASSIGNED: matches-file NRHP point is ~260 m NW of the building (candidates there are unrelated small blocks); named Overture footprint 'Carey Block' 17c21fff (234 m from that point, centroid at published coords 44.489115,-108.055554, 2 floors) accepted on name+address+corner identity, score 25.0 on name alone. **footprintProblem: merged 32.9x25.1 m rectangle (815.7 m2) vs stated main 75x80 ft + north wing — main/wing split modelled SE main + N/W wing, estimated, unverified; anchor unverified.**

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate = stage 5, PENDING-REJUDGE.

## Stage 5 judge fix (pending re-judge)

Main lengthened to 22.9x19.5 m, one-storey wing NORTH only (full width to west lot line), west wing and its Greybull storefront removed; south 6 bays tripartite/single, east 8 narrow paired bays with piers; diamond brick band, diagonal corner hotel sign + perpendicular sign; pale concrete-block west/north/wing walls, glass-block corner bays; wing two Sixth bays (infilled garage + ribbon/bulkhead), signband/canopy, stepped parapet, north vehicle door at west end + display window. Regression check: sash regular paired/tripartite, no overlapping openings. Note: 75x80 ft main + north wing cannot both fit the 32.9x25.1 m merged footprint, so the split remains estimated/unverified.

## Palette / heights

Two-storey main parapet ~8.2 m, cornice/coping to 9.0 m; one-storey wing 4.6 m (photo proportion; no Overture height).

## Gaps

Main/wing split inside merged rectangle estimated; bay counts from text/photos approximate; sign lettering as ticks; heights photo-proportioned (no Overture height).

## Judge reviews

# Judge — 09001110 Carey Block (stage 3)

Independent judge, not the sculptor. Evidence: Section 7 (1916 two-storey
reinforced-concrete/red-brick block, original portion 75x80 ft, NW corner of
Greybull Ave/N Sixth, parapet + nearly flat roof, brick piers/bays, cornice
band + projecting sheet-metal cornice, diamond brick band, coping, corner
glass-block infill, Greybull Ave storefronts + hotel entrance/signs, upper
double-hung sash single/pair/tripartite, rock-faced concrete-block west/north
walls, one-storey north garage wing with two-bay Sixth facade, canopy and
north vehicle door) and exterior photos in the Text PDF (south front, east
Sixth facade + wing, rear/west). White triangular shards in the render are
render artifacts, not geometry.

Identity flag: IDENTITY CORRECT, MATCH REASSIGNED — named Overture footprint
'Carey Block' at the published corner/address; the matches-file NRHP point
~260 m NW is not this building. Identity is sound; the internal main/wing
split of the merged footprint is not verified.

| Category | Score /5 |
|---|---|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 3.0 |
| **Mean** | **3.0** |

Verdict: HELD

Pass bar (mean >= 3.5, no category < 3, footprint >= 3) is not met on mean.

## Largest discrepancy

The merged 32.9x25.1 m rectangle is split as a truncated SE main block
(22.9x18.1 m, i.e. about 75x59 ft against the stated 75x80 ft) plus a
one-storey wing wrapping both north and the full west side. Section 7 puts
the one-storey wing at the north end (to the alley and west lot line), not as
a full-depth west wing sharing the Greybull Ave frontage; the model therefore
shortens the two-storey block, invents a west storefront bay on the south
facade, and misplaces where the main block's west/north concrete-block walls
sit. Bay rhythm compounds it: the east Sixth facade's narrow bays (about
seven/eight upper bays in the photo) are modelled as five wide windows, and
south upper sash are single wide units rather than the single/pair/tripartite
groupings described.

Other discrepancies: diamond brick band absent; diagonal corner
'Historic Greybull Hotel' sign absent (only a token perpendicular sign);
glass-block corner infill not materially distinct; west/north rock-faced
concrete block rendered as the same red brick as the street facades; wing
parapet is a plain band, not stepped; north vehicle door/window placement on
the wing's north wall is partial (west segment blank).

## Fixes

1. Re-split the merged footprint so the two-storey main block approaches
   75x80 ft and the one-storey wing is the north-end garage wing only;
   remove or evidence the full-depth west wing and its south storefront.
2. Restore narrow-bay rhythm on the Sixth facade and single/pair/tripartite
   upper sash groupings on both street facades, with piers between bays.
3. Add the diamond brick band between cornice band and sheet-metal cornice,
   and the diagonal corner hotel sign as well as the perpendicular sign.
4. Differentiate materials: red face brick street facades, pale rock-faced
   concrete block west/north/wing walls, glass-block corner infill, concrete
   watertable/sills/headers.
5. Model the wing's two Sixth bays, signband/canopy, infilled garage bay,
   stepped parapet and north vehicle door across the full north wall.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged from cached Section 7/photos, README, prior JUDGE.md, stage-5 render.png and sculpt.py (heavy white/black triangular shards are render triangulation artifacts, not geometry, but they limit opening verification). Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (md5 f0855bb91b0cca5cccb3729a74753aab).

Identity flag: reassigned / merged — named Overture footprint at published corner/address is the Carey Block (matches-file point ~260 m NW rejected), but merged 32.9x25.1 m rectangle main/wing split is estimated/unverified and anchor unverified; identity of building sound, internal split materially provisional, flagged separately and not passed on component looks alone.

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: mean 3.3 <3.5, so fails despite no category <3 and footprint =3.

## Largest remaining discrepancy

Dimensional impossibility remains: modelled main 22.9x19.5 m is about 75x64 ft, still short of documented 75x80 ft main plus north wing inside the merged footprint, so wing/main extents and west/north wall positions are estimated. Render shards also obscure storefronts, glass-block corner, signs and diamond band, preventing full verification.

Stage-3 comparison: improved (3.0 to 3.3), not regressed. Prior fixes: (1) north-only wing, west wing/south storefront removed, main lengthened — addressed in direction, split still estimated/short; (2) east 8 narrow paired bays, south 6 tripartite/single, piers — addressed in code; (3) diamond brick band, diagonal + perpendicular hotel signs — in code, legibility poor/ticks; (4) red brick vs pale concrete-block W/N/wing, glass-block corner — addressed in code, render mostly red facades shown; (5) wing two Sixth bays, canopy/signband, infilled garage, stepped parapet, north vehicle door/display — addressed in code.

Regression/detail check: sash paired/tripartite regularity preserved in code, no overlapping openings; silhouette parapet/coping/stepped wing parapet evidence-based, no invented chimneys/dormers (small roof block in render needs evidence check); signage/diamond detail is documented, not unevidenced complexity, but token-scale.

Next fixes if HELD: obtain footprint split evidence (latest Overture/aerial/survey) reconciling 75x80 ft main + north wing or explicitly re-measure; clean re-render from south-east corner without shard obscuration; make diamond band, glass block, diagonal/perpendicular signs legible; verify roof block/chimney and anchor.
