---
nrhp_ref: 85003227
name: Makawao Union Church
state: hawaii
county: Maui
city: Paia
address: Baldwin Ave.
gers_id: b6dbb482-0030-4118-8e38-b4685ed961e0
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged 1431m2 complex footprint; church only, hall omitted,
  anchor unverified
lon: -156.3507869130435
lat: 20.89244952173913
eave_height_m: 5.2
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003227
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged 1431m2 complex footprint; church only, hall omitted,
    anchor unverified
  sculptor_agent: 783528c8-6ebe-464b-bf66-e7ce6518f276
  judge_agent: 3a374ba9-49ce-4db6-b5e6-71eb0d10c9de
  fix_agent: 0a4ddeb0-503a-459f-9671-2a52f0e91ab6
  rejudge_agent: 45c6a495-bbef-43a2-8c81-81f60486bd10
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.3507869130435
  lat: 20.89244952173913
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000017000000060fd3be398b63c0aa0eb9196ee43440a7069acf398b63c075012f336ce4344060014c19388b63c0f48aa71e69e43440cc2a6c06388b63c08d5da27a6be43440310a82c7378b63c08cf50d4c6ee434408a213999388b63c0d7f6764b72e43440b3412619398b63c0a181583673e434404eefe2fd388b63c023f8df4a76e43440e90fcd3c398b63c07061dd7877e434407e737ff5388b63c092cf2b9e7ae43440adf71bed388b63c0de3829cc7be434401ff818ac388b63c0ddd0949d7ee4344036936fb6398b63c0d44334ba83e43440e882fa96398b63c09d66817687e43440b857e6ad3a8b63c076c075c58ce43440128942cb3a8b63c059a7caf78ce43440db8651103c8b63c09ce1067c7ee43440ca3505323b8b63c0cd0182397ae434402367614f3b8b63c088bd50c076e4344095f430b43a8b63c0483657cd73e4344071ab20063a8b63c0baddcb7d72e43440fa60191b3a8b63c09d2cb5de6fe43440060fd3be398b63c0aa0eb9196ee43440
  bbox:
  - -156.351082
  - 20.892229
  - -156.350559
  - 20.892776
publishable: false
---

# 85003227 - Makawao Union Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: single-story Gothic, reinforced concrete, lichen lava-rock veneer; massive Norman tower to one side of nave/transept juncture of essentially cruciform church; glazed terra-cotta opening frames/tracery, tower bandings and buttress caps; crenelated octagonal turret; tower crenelated with Gothic-arched belfry louvers and Seth Thomas clock dials on three faces; main entry in tower, corbelled Gothic arch, oak double doors; stained glass throughout; Tudor slate gable roof, overhanging eaves, diminutive shed dormers; L-shaped frame community hall (1914) also on property.
- Photo #1 (May 1981, looking N at entrance): stone tower with paired louvered belfry openings, clock dials, crenellations and corner turret; steep slate roof; transept/chancel gable with three tall lancets; royal palms at entry steps.

## Match decision

Sole candidate `b6dbb482` (point-in-footprint, 1431.4 m2, Overture height 3.93 m) accepted as the merged complex, not as the church alone: 1431 m2 is far larger than the church and the footprint has two arms (NW arm + SE arm), consistent with church + 1914 L-shaped community hall + additions merged. Church modelled only, placed in the NW arm (model offset CV=+13 m from vertex-mean anchor); hall not modelled. Held flag records the merge; anchor unverified.

## Stages

1. Massing: cruciform nave + transept arms under slate gables, 7x7 m Norman tower SE of crossing with parapet, crenellations, octagonal corner turret, corner buttresses with terra-cotta caps.
2. Openings/features: tower Gothic entry + oak double doors, clock discs on three faces, paired belfry louvers, three chancel lancets, nave stained-glass lancets, transept windows, shed dormers.
3. Materials/refinement: lava-stone texture, terra-cotta tower bands, eave/plinth bands, entry steps. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Dark lava stone, blue-grey Tudor slate, terra-cotta/cream trim, dark stained glass. Nave eave 5.2 m, ridge 8.6 m, tower parapet 14.6 m, turret 17.5 m (photo proportion).

## Gaps

- Community hall and Sunday-school wing not modelled; church placement within merged footprint inferred from NW arm + NRHP point at its W edge.
- Clock dials/louvers approximated; interior oak/marble not modelled.

## Stage 5 fix round (judge HELD 2.50)

Removed the invented conical turret cap: octagonal turret now ends in a
trim parapet ring with eight merlons (crenelated, per Section 7/photo).
Wall colour now actually renders as dark lichen lava rock (wall
baseColorFactor set, light stone texture), slate roof lightened for
contrast. Clock dials enlarged pale trim with dark centre on three faces,
paired belfry louvers widened with pale slats, entry arch/doors enlarged;
opening offsets corrected to model centre (offset model had flipped two
tower faces inward, hiding clock/entry). Panelized large planes.
Candidate = stage 5 (`rounds/stage-5.gltf`), render re-viewed: dark stone,
paired louvers, clock and entry all read. Held flag unchanged (merged
footprint, hall omitted, anchor unverified); no GERS/match change.

## Judge reviews

# Judge review — 85003227 Makawao Union Church

Final scores: 3.0/2.5/3.0/2.0/2.0 = 2.50
Verdict: HELD
Largest discrepancy: Pale tan render and invented conical turret cap vs dark lichen lava-rock church with crenelated octagonal turret; clock/entry/belfry identity barely reads.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (/5, 0.5 steps). Pass bar: mean>=3.5, none<3, footprint>=3.

Independent judge (did not sculpt). Read README/sculpt.py, viewed render.png, nomination Section 7 and Photo 1 (1981).
- Massing/roof 3.0: cruciform nave/transept, slate gables and massive side Norman tower are present, but tower/transept proportions read blocky and the turret cone (16.6-17.5 m) is not in Section 7/photo, which describe a crenelated octagonal turret — silhouette error, cf. spire-vs-statue check.
- Openings/bays 2.5: code has entry, 3 clock discs, paired belfry louvers and lancets, yet render shows one large pale diamond belfry shape, no legible clock dials or oak entry, and irregular pale lancet shapes; terra-cotta tracery absent.
- Features 3.0: crenellations, buttresses with caps, bands and shed dormers present; dormers/clock/louvers too faint, turret cap wrong.
- Materials/color 2.0: render is uniform pale tan, contradicting dark lava-rock veneer in photo/Section 7 (WALL value is dark, so texture/render path is washing it out); slate roof is the only convincing material.
- Footprint fit 2.0: merged 1,431 m2 footprint vs church-only model in inferred NW arm, 1914 L-shaped community hall omitted, anchor unverified/offset. Match to complex plausible, church placement not verified.
Regression/detail: no prior committed version compared; detail pass fails on turret cap and clock/belfry legibility. Fix: darken stone, remove cone/add crenelated turret top, make paired louvers/clocks/entry read, verify placement or model hall.

## Re-judge (independent, stage-5 fix)

Re-judge scores: 3.5/3.5/3.5/3.5/2.0 = 3.20
Verdict: HELD
Largest discrepancy: Merged 1,431 m2 footprint with 1914 community hall omitted and church placement in inferred NW arm / anchor unverified; model identity now reads, placement does not verify.

Independent re-judge (did not sculpt). Read JUDGE.md/README/sculpt.py, viewed render.png, nomination cache text/photos. Massing 3.5: cruciform slate gables, massive Norman tower and crenelated octagonal turret (invented cone removed) now correct in silhouette, tower still blocky. Openings 3.5: paired belfry louvers, pale clock dial, Gothic entry/oak doors and lancets all legible in render; dormers tiny, terra-cotta tracery only as cream trim. Features 3.5: crenellations/merlons, buttresses with caps, tower bands, shed dormers present. Materials 3.5: dark lichen lava rock now renders against blue-grey slate and pale trim, fixing prior pale-tan wash. Footprint 2.0: unchanged merged-complex issue above.
Regression check: no regression vs prior judge description; cone removal, dark stone and clock/louver/entry legibility verified, regular lancet rhythm preserved, no new invented ornament. HELD on footprint (<3) and mean (<3.5) despite stage-5 fixes.
