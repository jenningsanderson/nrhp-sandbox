---
nrhp_ref: '91000619'
name: Reliance Tipple
state: wyoming
county: Sweetwater
city: Reliance
address: E of US 187
gers_id: 0fd3693e-14cc-4582-8e1e-92380e8f42d2
status: held
lon: -109.19685056
lat: 41.66805866
eave_height_m: 9.4
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000619
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; complex-partial: wooden-tipple foundation/tailings
    unmodelled; footprint is whole complex outline, anchor unverified'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.19685056
  lat: 41.66805866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000900000057d2e5289b4c5bc07d0d1c2b8cd544400f79701c9d4c5bc05af5b9da8ad5444099db18969a4c5bc0fa111a1c80d544403561fbc9984c5bc0f4f285da80d5444072265c7e964c5bc076c8282a76d54440c084c080944c5bc070a994e876d544400bcb44b6984c5bc0e93f10c589d544408d47043e9a4c5bc05b43a9bd88d5444057d2e5289b4c5bc07d0d1c2b8cd54440
publishable: false
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: wooden-tipple foundation/tailings unmodelled;
  footprint is whole complex outline, anchor unverified'
---

# 91000619 - Reliance Tipple

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script = stage 5 exactly, no stage
parameter). Rounds: `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials, judged HELD),
`stage-5.gltf` (judge fix round; candidate hash = stage-5 hash, verified).
`render.png` re-rendered with `pipeline/render_gltf_png.py` and visually
compared with nomination photos. No generic generator, no photo textures,
embedded FOOTPRINTS unchanged. Index/county README/JUDGE.md not touched.
Status: **HELD stage3 / stage5 PENDING-REJUDGE**.

## Judge (stage 3) and stage-5 fixes

Stage-3 mean 2.4 (Massing 2.5/Openings 2.0/Features 2.5/Materials 3.0/Footprint 2.0), verdict HELD (see JUDGE.md).
Stage-5 fixes addressing largest discrepancy: lower subdivided/stepped housing (max 9.4 m, head house 9.5 m) inside not filling outline; paired leg rows on concrete piers, X cross-bracing both sides+ends, sill beams; railbed/twin rails/ties beneath; narrower enclosed conveyor gallery on braced supports; two-level square dark openings both elevations; larger chutes/hoppers both sides; open rotary-dump end (frame/dark void/hopper); invented roof vents removed.

## footprintProblem / identity

too-big / complex-partial (unchanged): 1,072 m2 ~78 m outline is whole complex; wooden-tipple sandstone foundation/tailings east remain unmodelled (exact placement not evidenced in cache, not invented), so HELD regardless of component fixes.

## Regression / detail check (stage 5)

Openings kept regular/bay-aligned (no irregular overlapping shapes added);
silhouette details checked against nomination text/photos (signage,
chimneys, dormers -- none added without evidence; invented stage-3 details
noted in JUDGE.md removed/rescaled where flagged). Complexity added only
where judge/evidence called for it.

## Gaps / unmodelled

Wooden-tipple foundation/tailings, interior equipment/machinery unmodelled; heights photo-proportioned unverified.

## Judge reviews

# 91000619 Reliance Tipple — Stage 3 Judge Review

Independent judge: I am not the sculptor; this is a separate critical review of the stage-3 candidate against cached nomination Section 7 and photos, README, render.png, and sculpt.py. Verified `candidate.gltf` is byte-identical to `rounds/stage-3.gltf` (md5 45c619d0ad913927cf3a28dca65a0310). Triangulation/X-panel lines and apparent pyramidal shading on flat caps in the render were not counted as geometry; sculpt.py caps are flat boxes.

## Evidence summary
Section 7: two distinct features — the standing 1936 steel tipple (concrete foundation, riveted steel I-beam superstructure raised above the railbed, corrugated-metal housing over sorting/loading equipment, rotary dump at the south end, conveyor/shaker/chutes) and, east of it, the wooden-tipple sandstone foundation/tailings archaeological site. 1986 east/west photos show a long, low, stepped, weathered corrugated industrial complex on open braced steelwork over tracks, with numerous square openings at several levels, large under-housing voids/chutes, and an inclined conveyor gallery; roofs are flat/shed-like, not tall house-like blocks.

Identity flag: complex-partial
footprintProblem: too-big

The named point-in-footprint match is plausible for the steel tipple, but the 1,072 m2 / ~78 m outline is the whole complex extent including conveyor/dump, not a housing footprint, and the second principal feature (wooden-tipple foundation/tailings) is unmodelled. Per ship-everything/honest-quality rules this ships held, not passed on component resemblance.

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.4 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.4 < 3.5, Massing/Openings/Features/Footprint < 3, and footprint 2.0 < 3. Oversize/complex footprint and unmodelled principal resource also bar a pass.

## Largest discrepancy
The model turns a low, open, braced industrial structure into four tall solid corrugated boxes (housing up to 7.5 m deep on 4.5–5.5 m thin legs, total to 12.5 m plus vents) filling the oversize complex outline. In the photos the housing is lower and more broken/stepped, the understructure is a dense riveted I-beam/bracing system over the railbed, and the voids, tracks and chutes — not solid box volume — define the silhouette.

## Other discrepancies
- Openings are sparse, small and mostly near the top of each box; photos show many more square windows/openings, at varied heights, including large dark openings.
- Legs are a sparse 3x3 grid of thin columns per mass with only token bracing ticks; no concrete foundation/piers, diagonal cross-bracing, railbed or tracks.
- Conveyor gallery is a wide solid wedge of two quads with a mid transfer house; it lacks enclosed gallery sides, supports and the photo proportions/angle breaks.
- Rotary dump is reduced to a ground-level enclosure box and four small chutes on one side; shaker/sorting/loading equipment, hopper and dump machinery are absent (interior equipment may stay unmodelled, but exterior chutes/voids must read).
- Corrugated coursing is only horizontal bands; colour is plausible weathered brown-grey but too uniform, with invented roof vents.
- Wooden-tipple sandstone foundation and tailings east are absent, so the listed property is only partially represented.

## Fixes
1. Rebuild massing from photo proportions: lower, more subdivided/stepped housing volumes inside — not filling — the complex outline; verify heights against a measured dimension rather than footprint length.
2. Model the open steel substructure properly: concrete piers/foundation, paired I-beam legs, diagonal cross-bracing in both directions, railbed/tracks passing beneath.
3. Replace sparse top windows with the photographed square openings/open bays per elevation and level; enlarge under-housing voids and loading chutes on both sides.
4. Rebuild conveyor as a narrower enclosed inclined gallery on supports, and the south rotary-dump/hopper as an open industrial end, not a solid box.
5. Add the wooden-tipple sandstone foundation/tailings as a separate low feature east, or keep complex-partial/too-big held status explicitly if it remains unmodelled; do not pass until footprint fit is honestly >=3.

## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. Reviewed README, stage-3 JUDGE above, stage-5 sculpt.py and render.png against the cached nomination evidence summarised above; no new NPS fetch needed. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 263ca8c521a0f0236b441fec2faa71391184e9260bb084e017fb6ba5b9fb10e2). Render triangulation/panel shading on the flat caps was not counted as pitched-roof geometry; sculpt.py caps are flat boxes.

Identity flag: complex-partial
footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.7 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.7 < 3.5, Openings and Footprint < 3, and footprint 2.0 < 3. Independently of appearance, the complex-partial identity and too-big footprint bar a pass: the ~78 m / 1,072 m2 outline is the whole complex and the wooden-tipple sandstone foundation/tailings east remain unmodelled.

## Largest remaining discrepancy

The listed property is still only partially represented, and the steel tipple still reads as a near-continuous run of large solid corrugated boxes (five masses, up to ~13 m wide and 9.4 m high, head house 9.5 m) spanning most of the oversize complex outline, rather than the lower, more broken housing over a dominant open braced void in the 1986 photos. The new continuous railbed slab also reads in the render as a solid elevated deck that obscures the under-housing voids, chutes and tracks it was meant to reveal.

Improved/regressed per stage-3 fix:
1. Massing — improved, not resolved: housing lowered (12.5 m to max 9.4 m), subdivided into five stepped masses and invented roof vents removed; still too solid/continuous and heights remain photo-proportioned and unverified.
2. Open steel substructure — improved: paired leg rows on concrete piers, X cross-bracing on both sides and ends, and sill beams now read; regressed in legibility where the solid railbed deck hides legs/chutes/tracks beneath.
3. Openings/chutes — improved, not resolved: two levels of square openings on both elevations and larger chutes/hoppers on both sides in sculpt.py, but in the render the openings are small, pale and mechanically regular, not the varied large dark openings/open bays photographed, and the chutes barely read behind the deck.
4. Conveyor/rotary dump — improved, not resolved: gallery is narrower, enclosed and on braced supports, and the south end has frame/dark void/hopper; the gallery still reads as a plain solid wedge and the dump end still presents a large dark box face, with no shaker/sorting machinery legible externally.
5. Wooden-tipple foundation/tailings — unchanged/not done: still absent, so complex-partial/too-big held status correctly remains; not passed on component resemblance.

Regression/detail check: no invented signage, chimneys, dormers or roof vents added; openings are regular and bay-aligned with no irregular overlapping shapes, but that regularity is itself a discrepancy against the varied photographed openings. Complexity was added where the stage-3 judge called for it, except the continuous railbed slab, which over-solidifies the understructure. No other regression found in sculpt.py.

Next fixes:
1. Model the wooden-tipple sandstone foundation and tailings east as a separate low feature from evidenced placement, or keep complex-partial/too-big HELD explicitly; do not pass until footprint fit is honestly >= 3.
2. Break up and lower the housing further inside the complex outline and verify heights against a measured dimension.
3. Replace the solid railbed deck with open railbed/twin rails/ties that leave the braced void, chutes and tracks visible.
4. Enlarge/darken and vary the square openings/open bays per photographed elevation and level; make chutes/hoppers and the rotary-dump void read at render distance.
