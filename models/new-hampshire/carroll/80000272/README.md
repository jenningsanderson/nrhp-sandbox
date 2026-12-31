---
nrhp_ref: 80000272
name: Swallow Boathouse
state: new-hampshire
county: carroll
city: Moultonborough
address: S of Moultonborough
gers_id: ac374b0f-573a-4dc3-bdbd-19edc937b662
overture_version: 2
status: held
lon: -71.40599354166666
lat: 43.69601863333333
eave_height_m: 4.5
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000272
sculpt: sculpt.py
anchor:
  lon: -71.40599354166666
  lat: 43.69601863333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000056f9f94afbd951c0b17ca7131ad94540f6bc76c4fcd951c07c97f7dd19d94540730c6da5fcd951c0b2f8a81a18d94540729307d8fdd951c0770e0aef17d94540ae0a79a9fdd951c037e3344415d945400e5e0542fcd951c0ae89607715d94540d2a1783afcd951c01940530a15d945404aaa0029fbd951c0d7ace93015d94540f1a6b62ffbd951c0b3bc619115d945408655bc91f9d951c0661f1acc15d9454092bbbec5f9d951c0e162a0c618d9454050c6f830fbd951c06abc749318d9454056f9f94afbd951c0b17ca7131ad94540
  bbox:
  - -71.4061184
  - 43.6959546
  - -71.4058575
  - 43.6961083
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (carroll-1): reassigned fragmented ML footprint
  over water, documented 80x37ft body overhangs footprint ~1.9m at each end (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (carroll-1): reassigned fragmented ML
    footprint over water, documented 80x37ft body overhangs footprint ~1.9m at each
    end (JUDGE)'
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000272 — Swallow Boathouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, HELD fix round).
Status held: assumptive identity_held (reassigned); awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

80x37ft wooden boathouse on 8 stone piers in lake, 3 structural bays, recessed freight platforms/glazed sliding doors, battered shingled piers, steep expansive gambrel roof, 3 louvered cupolas (central octagonal ogee dome/turret/mast/swallow vane, flanking square hipped), clerestory shed dormer row, 3 dormers each side, NE coal-bin roof sweep, half-timbered stucco gable ends, lake doors 12ft + 7ft mast aperture to ~70ft. Photos both gable ends/sides, dormers, cupolas.

## Match decision

REJECTED top e26ef1b7 135.4m2 fragment (half nominal 275m2). Reassigned ac374b0f v2 score15.8 dist24.2m area241.2, closest to 80x37ft=275m2 and <=25m; ML footprint irregular/fragmented over water, so assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.40599354166666, 43.69601863333333), never the NRHP point
(-71.40600782199994, 43.69573627600005). Identity: assumptive identity_held (reassigned).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°, U -9.9..10.799999999999999, V -6.93..9.76), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 4.5 m, total 13.7 m
   (tower/cupola may exceed total where noted in sculpt.py).
5. Stage-5 fix (judge HELD 2.80, largest discrepancy: double-gable stack vs gambrel, square-pyramid cupolas): true gambrel profile (steep lower + shallow upper slopes) with half-timbered gable ends, continuous clerestory glazed bands with regular mullions on both steep slopes, 3 dormers/side aligned with cupolas, central cupola rebuilt octagonal with louvered drum, stacked ogee dome, mast and swallow vane (flanking cupolas louvered square-hipped), 8 battered piers, coal-bin roof sweep. Body kept inside the fragmented ML footprint (smaller than nominal 80x37ft); identity remains assumptive/held.

6. Stage-6 fix (re-judge HELD 3.20, largest discrepancy: footprint fragment undersize vs documented 80x37ft, identity assumptive): body rebuilt at documented nomination size 80x37ft (24.38x11.28m, was ~18.7x14.3m inside fragment) centred on footprint centre; gambrel break, half-timber gable, clerestory length/mullions, dormer/cupola bay positions and 8 piers rescaled to the 3 structural bays. Length now exceeds the fragmented ML footprint ends by ~1.9m each end — noted honestly, identity remains assumptive/held, footprintProblem fragment unchanged.

## Judge reviews

# Judge review — 80000272 Swallow Boathouse
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Build true gambrel profile with clerestory row and octagonal ogee central cupola
footprintProblem: fragment
Steep roof, 3 dormers/side, 3 cupolas, lake doors and mast aperture gesture at boathouse photos.
Double-gable stack is not a gambrel; cupolas are square pyramids, central ogee/mast/vane and half-timbered gables absent.
ML footprint over water is irregular/fragmented and undersize vs 80x37ft; identity assumptive.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Footprint fragment undersize vs documented 80x37ft; identity assumptive
footprintProblem: fragment
True gambrel profile, clerestory glazed bands with regular mullions, half-timbered gables, octagonal ogee central cupola with mast/vane and battered piers replace the double-gable stack.
Silhouette now matches photos, but ML footprint over water remains fragmented/undersize. Improvement +0.40 over prior 2.80; HELD on footprint.

## Re-judge after stage 6
Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Footprint fragment/assumptive identity — documented-size body now overhangs ML footprint ~1.9m at each end
footprintProblem: fragment
Body rebuilt at documented 80x37ft (24.38x11.28m) with gambrel break, clerestory, dormer/cupola bays and 8 piers rescaled; form proportions now match nomination/photos.
No regression vs stage 3: true gambrel, ogee central cupola/mast/vane and regular clerestory mullions replace double-gable stack. No mean change from stage-5 3.20; HELD on footprint fit 2.
