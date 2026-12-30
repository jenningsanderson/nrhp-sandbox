---
nrhp_ref: '92000836'
name: M L Ranch
state: wyoming
county: Big Horn
city: Lovell
address: Off Alt. US 14 near E shore of Bighorn Lake, 13 mi. E of Lovell, Bighorn
  Canyon National Recreation Area
gers_id: 8bd167da-24d9-4f16-a6e8-e989c8be07f0
status: held
lon: -108.15999055
lat: 44.82950585
eave_height_m: 2.7
total_height_m: 3.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000836.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000836.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000836
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; complex: bunkhouse modelled only; cabins/blacksmith
    shop unmodelled, assignment positional'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.15999055
  lat: 44.82950585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000d0b0bdbb3a0a5bc0a1e760472d6a464011fc6f253b0a5bc065afd2382f6a4640d34444d63f0a5bc096af70372d6a464092f9916c3f0a5bc0d2e7fe452b6a4640d0b0bdbb3a0a5bc0a1e760472d6a4640
  bbox:
  - -108.1601463
  - 44.8294456
  - -108.1598348
  - 44.8295661
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; complex: bunkhouse modelled only; cabins/blacksmith shop unmodelled,
  assignment positional'
---

# 92000836 - M L Ranch

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: ML Ranch = four contributing log buildings on 5.7 acres in Bighorn Canyon NRA. Bunkhouse (main resource, 1883-95): three cabins joined by open breezeways/dogtrots, 88' x 19', single-story low-pitch gable, board-and-batten roof (1977, ex-sod), east cabin original line camp (long low south window, covered willow-chimney opening east), center kitchen/mess, west Lovell office/quarters; breezeways 13' + 12' wide, open north+south. Blacksmith shop 17' x 17.5', north cabin 15' x 17' (northern end among cottonwoods), south cabin 17' x 16.5' (south, near orchard).
- Photos viewed: bunkhouse south elevation (3 log cabins, 2 open breezeways, low roof) and oblique (log corner foreground); setting views.

## Match decision

**Reassigned — first-listed candidate rejected as the modelled building, cluster accepted as the ranch complex.** All four candidates score 0.0 with no name/address evidence and the NRHP point (-108.158411, 44.830412) sits 86-193 m NE of every candidate; Section 7 says the boundary/UTM reference point is a fence-line point, not a building point, which explains the offset. The four candidates are exactly the four contributing buildings in documented relative positions: long candidate `8bd167da` (23.59x6.85 m, 162.9 m2, 148 m from point) = bunkhouse (nomination 26.8x5.8 m, 155 m2 — ML footprint shorter/wider, area matches); northmost `13277de6` (5.89x5.48 m, 69 m north of bunkhouse) = north cabin (4.6x5.2 m); `d209362d` (6.18x6.56 m, 39 m SW) = blacksmith shop (5.2x5.3 m); southernmost/east `ff7cb55f` (6.62x6.53 m, 92 m SE — the first-listed 'top' candidate, 162 m from point) = south cabin (5.2x5.0 m). Square ML footprints are uniformly ~1-1.4 m inflated vs nomination, consistent with ML buildings. **Modelled: bunkhouse only (main resource) on `8bd167da`; the other three contributing buildings are NOT modelled — coordinator to record them as complex members with the GERS IDs above, not as unmatched.** FootprintProblem: bunkhouse ML outline rotated ~17 deg ENE and dimension-swapped vs nomination; modelled to outline. Anchor unverified. Mapillary not needed (isolated ranch, nomination photos sufficient).

## Stages

1. Massing: three log cabins + open breezeways (posts only) under one continuous low-pitch gable.
2. Openings/features: east long low south window, center/west south doors, north cabin windows, covered east chimney opening, cabin doors onto breezeways.
3. Materials/refinement: log course lines, sill-log foundations, roof batten ticks. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Weathered cottonwood/pine log walls, pale board-and-batten roof, dark openings. Eave 2.7 m, ridge 3.95 m.

## Gaps

- Only bunkhouse modelled; blacksmith/north/south cabins unmodelled (complex, see match decision).
- Candidate-to-building assignment is positional/dimensional inference, not name-verified; anchor unverified.
- Interior partitions, gable board-and-batten detail approximated.

## Stage 5 fix round (pending re-judge)

Re-proportioned toward the nomination: 24.8x6.0 m (aspect 4.13) vs nomination 88x19 ft = 26.8x5.8 m (4.62) and outline 23.6x6.84 m (3.45) - explicit outline-bound compromise, slight length overhang, narrower than outline. Cabin lengths west 5.3 / centre 6.4 / east 5.5 m (west~east < centre); breezeways 3.96 m (13 ft) and 3.66 m (12 ft), open north+south. Centre cabin: south doorway only (enlarged ex-window), extra south window removed, new west-wall window added per Section 7. East cabin north window boarded up (dark recess + pale planks); covered willow-chimney opening shrunk/darkened to the photographed sawn opening. Log courses and alternating corner-notching log ends added on gable and breezeway end walls as well as south/north faces; roof given board-and-batten seams following both slopes plus purlin ends at both gables. Still COMPLEX-PARTIAL: bunkhouse (main resource) only; blacksmith shop, north cabin and south cabin are unmodelled contributing buildings to record as complex members in the index, anchor unverified. Regression check: three-cabin dogtrot massing, east long low south window and door positions retained.

Candidate = stage 5 (`rounds/stage-5.gltf`, identical to `candidate.gltf`); render.png re-rendered from the nomination photo viewpoint. Awaiting independent re-judge; stage-3 HELD scores in JUDGE.md stand until then.

## Judge reviews

# Judge — 92000836 M L Ranch (stage 3, bunkhouse only)

Independent judge, not the sculptor. Judged against nomination Section 7
(four contributing log buildings; bunkhouse main resource: three cabins
joined by open breezeways/dogtrots, 88×19 ft, single-story low-pitch gable,
board-and-batten roof ex-sod, east cabin with long low south window and
covered willow-chimney opening east, center kitchen/mess, west Lovell
office/quarters, breezeways 13 ft and 12 ft open north+south; plus
blacksmith shop, north cabin, south cabin) and photos ph-4–ph-12.
Triangulation/panel seams in renders discounted as render artifacts, not
geometry. Pass bar: mean ≥3.5, no category <3, footprint ≥3.

| Category | Score |
|---|---|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| **Mean** | **2.9** |

Verdict: HELD

Identity flag: COMPLEX, PARTIAL — only the bunkhouse (main resource) is
modelled; blacksmith shop, north cabin and south cabin are unmodelled
contributing buildings. Candidate-to-building assignment is positional/
dimensional inference (NRHP point is a boundary/fence-line point ~148 m
away), anchor unverified. Coordinator must record the other three GERS
candidates as complex members, not unmatched.

## Largest discrepancy

Aspect and cabin proportions are wrong. The model is 23.6×6.84 m
(aspect 3.45) vs nomination 88×19 ft = 26.8×5.8 m (aspect 4.62), so the
long low dogtrot row in ph-4 reads stubby and wide. Within that, cabin
lengths are effectively reversed: model west/center/east = 4.7/5.6/6.9 m
vs interior dimensions west ~17.5 ft square, center ~21 ft, east ~18 ft —
the west cabin should not be the shortest nor the east the longest — and
both breezeways are 3.2 m vs documented 13 ft (3.96 m) and 12 ft (3.66 m).

Other findings: three cabins + open breezeways under one continuous
low-pitch gable is the right idea, and east long low south window, center
and west south doors, and north windows are present. But the center cabin
gets both an enlarged south door and an extra south window — Section 7
says its south window was enlarged into the doorway and a new window cut
in the west wall (modelled nowhere). East north window should be boarded
up, not dark glass. Covered willow-chimney opening is a large pale panel
on the east gable end. Log courses run only on south/north faces; gable
ends and breezeway end walls are blank, corner notching/log ends absent,
and the roof is a pale slab with eave ticks rather than board-and-batten
planes with purlin ends.

## Fixes

1. Re-proportion to nomination aspect: lengthen toward 26.8 m, narrow
   toward 5.8 m (or explicitly justify outline-bound compromise), set
   cabin lengths west≈east < center, breezeways 3.96/3.66 m.
2. Fix center-cabin openings: south doorway only (ex-window), add the
   west-wall window; board up the east cabin north window.
3. Shrink/darken the covered willow-chimney opening on the east wall to
   the photographed sawn opening; add log courses and corner notching
   evidence on gable/breezeway end walls.
4. Give the roof board-and-batten seams on the slopes and purlin ends at
   gables; record the three unmodelled contributing buildings in the
   index/complex record.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged against nomination Section 7, cached photos (bunkhouse south elevation/obliques, ph-4-ph-12 sheet), README/JUDGE evidence, `render.png`, and `sculpt.py` (roof/wall diagonal seams are partly render triangulation, discounted; board-and-batten roof seams, log courses, corner-notching blocks, breezeway posts and openings are real geometry). Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 c0eb9319...).

Identity flag: **complex-partial** (also reassigned/provisional assignment) — bunkhouse (main resource) only; blacksmith shop, north cabin and south cabin are unmodelled principal contributing buildings, candidate assignment is positional/dimensional inference, anchor unverified. Per ship-everything/honest-quality rules this cannot pass merely because the bunkhouse component looks good.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.4 |

Verdict: HELD

Pass-bar assessment: mean 3.4 < 3.5 (no category <3, footprint =3), and independently HELD on complex-partial identity: three of four contributing buildings remain unmodelled/unlinked in this package. Ship with quality noted; iterate.

## Largest remaining discrepancy

The listed property is a four-building ranch complex and only the bunkhouse is modelled, so as shipped it does not represent M L Ranch. Within the bunkhouse, proportions are much improved (24.8x6.0 m, aspect 4.13 vs nomination 4.62) but still outline-bound short/wide, and the pale board-and-batten roof reads as a single flat slab with regular seam stripes floating over deep shadowed breezeways; log walls render as stacked dark bands with corner blocks protruding as regular teeth, heavier than the weathered log work in the photos.

Stage-3 comparison / prior fixes: **improved, not regressed** (stage-3 mean 2.9 -> 3.4). Fix 1 (re-proportion, cabin lengths west~east < centre, breezeways 3.96/3.66 m) addressed as an explicit compromise, still short of nomination aspect. Fix 2 (centre south doorway only, west-wall window added, east north window boarded) addressed. Fix 3 (shrink/darken willow-chimney opening; log courses/corner notching on gable and breezeway end walls) addressed, though notching blocks are over-regular. Fix 4 (roof seams + purlin ends; record three unmodelled buildings) addressed in geometry/README, but the complex members are still not modelled/linked, so the identity half remains open.

Regression/detail check: three-cabin dogtrot rhythm, open north+south breezeways, east long low south window and door positions retained and regular; no irregular/overlapping openings. Silhouette: low-pitch continuous gable correct, no invented chimneys/dormers/signage. Complexity (roof seams every 1.5 m, notching teeth, purlin ends) is evidence-based in kind but too mechanically regular in render.

Concrete next fixes if HELD: (1) model or explicitly GERS-link the blacksmith shop, north cabin and south cabin as complex members (coordinator/index), without which no pass; (2) lengthen/narrow toward 26.8x5.8 m or obtain imagery corroborating the outline compromise; (3) tone roof seams/purlin ends and corner-notching protrusion so they read as weathered board-and-batten/log ends, not stripes/teeth; (4) verify breezeway post positions and boarded-window/chimney-opening details against ph-7-ph-10 close views.
