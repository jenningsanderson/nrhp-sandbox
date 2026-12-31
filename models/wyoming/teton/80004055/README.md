---
nrhp_ref: '80004055'
name: Chapel of the Transfiguration
state: wyoming
county: Teton
city: Moose
address: Grand Teton National Park
gers_id: f60c916f-5ea9-46fc-8310-2fb8beb7b770
status: finished
held_reason: null
footprint_problem: one-of-several
footprint_evidence: 'two named footprints modelled together: chapel f60c916f-5ea9-46fc-8310-2fb8beb7b770
  v2 ''Chapel of the Transfiguration'' (7.6 m, 122.9 m2, polygon-overlap 1.00, name-sim
  1.00) and brides'' room 88b5a807-8861-4451-84be-6b9cdfd9dfa0 v1 (18.3 m, 36.3 m2,
  polygon-overlap 1.00); bell canopy contributing structure (entry arch candidate)
  unmodelled in this 2-footprint tranche; anchor is mean of all ring vertices of both
  footprints'
lon: -110.7153407
lat: 43.6601812
eave_height_m: 3.3
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004055
sculpt: sculpt.py
anchor:
  lon: -110.7153407
  lat: 43.6601812
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000e000000f98b344cc8ad5bc0d25625917dd445401172deffc7ad5bc04917f60f7dd445408e7cb9aac7ad5bc0a2a476757dd4454082e8a452c7ad5bc04e3052de7dd445408e4ea786c7ad5bc001c11c3d7ed44540dcebee4bc7ad5bc0011d41857ed44540469ca96bc8ad5bc0e85e718280d44540584f5205c8ad5bc077a38ff980d4454093f139c1c8ad5bc05eff644282d44540d47e6b27caad5bc071146a9780d44540a59eaae7c9ad5bc01e8cd82780d44540f2ae1f07caad5bc0b31d9d0480d445408e902683c8ad5bc04f78094e7dd44540f98b344cc8ad5bc0d25625917dd44540
  bbox:
  - -110.7154635
  - 43.6600666
  - -110.7152422
  - 43.6603103
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
gers_ids:
- f60c916f-5ea9-46fc-8310-2fb8beb7b770
- 88b5a807-8861-4451-84be-6b9cdfd9dfa0
---

# 80004055 - Chapel of the Transfiguration

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, md5-verified; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az70/el18 from SE: bell canopy foreground, entry/cross, shed right; NE and NW check renders also viewed — altar window and shed drive-through verified) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 3.10 held), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to shared Wyoming NPS cache 2026-12-31 (no 429); Section 7 read, photos viewed (looking west x3 including bell canopy/chapel/shed group, looking east rear). Chapel (1925): rectangular approx 22x50 ft, horizontally laid lodgepole pine logs saddlenotch-joined with sawn log ends extending beyond walls, moderately pitched wood-shake gable roof with smaller gables over projections, spear-like tapered fascia ends, beveled vertical plank entry door with wrought-iron hardware, lattice casements shotgun-fashion along nave/sacristy side walls, large fixed-sash altar window framing the Grand Teton massif NW, cross on entry gable and chimney in photos. Ancillary structures: bell canopy entrance (four diagonally braced log poles, open shake gable, bell in rustic log cage) and small storage shed; second modelled building is the named Brides' Room footprint.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[80004055]: named candidate `f60c916f-5ea9-46fc-8310-2fb8beb7b770` v2 "Chapel of the Transfiguration" (7.6 m, 122.9 m2, polygon-overlap 1.00, name-sim 1.00) + named `88b5a807-8861-4451-84be-6b9cdfd9dfa0` v1 "Chapel of the Transfiguration Brides' Room" (18.3 m, 36.3 m2, polygon-overlap 1.00), modelled together (ANG=135, u NW to altar). footprintProblem: `one-of-several` (single value; bell canopy structure unmodelled). Anchor is the mean of all ring vertices of both footprints, unverified, never the NRHP point.

## Stages

1 Massing: log nave with entry and sacristy projections under smaller gables, brides' room with porch, chimney. 2 Openings/features: plank entry door + steps, large NW altar window, lattice casements both side walls, entry-gable cross, spear fascia ends, brides' room door/windows. 3 Materials: horizontal lodgepole log courses with pale chinking, protruding sawn log ends at corners, base bands. 4 Judge gate: mean 3.10 held (massing 3.5, openings 3.0, features 2.5, materials 3.0, footprint 3.5). 5 Fix: added bell canopy (four braced log poles, open shake gable with no infill, bell in log cage, sign board) SE on the documented boardwalk axis with boardwalk to the entry — placement estimated from photo 1/nomination as it has no Overture footprint, FOOTPRINTS/anchor unchanged; second footprint remodelled from log brides' room to the nomination's board-and-batten storage shed (vertical battens, no log ends/chinking, shallow shed roof over NE drive-through on posts, NE door/windows; modern footprint name Brides' Room noted as discrepancy); large dark cross on nave ridge (top 7.35 m); sacristy corrected to the NW/NE footprint protrusion (u1.2-5.7, v-1.4-2.8, 14 ft square) with its own gable/windows, removing the mid-nave flap; altar window enlarged to 2.2 m wide x 0.9-4.1 m with mullions on NW wall (verified in NW render); chimney moved to SE/NE roof slope per photo 2; roofs lightened to weathered shake.

## Palette / heights

Dark lodgepole log walls (clapboard texture carries coursing), lighter weathered wood-shake roofs, dark lattice-glass accent, pale chinking/log-end trim, dark batten shadow strips on shed. Heights: nave eave 3.3 m / ridge 5.9 m, chimney 6.7 m, cross top 7.35 m estimated from photos; ML height 2.66 m is eave-scale only and not used as total.

## Gaps / unmodelled complex members

Chapel + shed/brides' room + bell canopy now modelled; canopy placement is estimated (no footprint, distance from entry from photo 1) and remains the main footprint-fit caveat — footprintProblem one-of-several stands until coordinator re-judges. Buck-and-pole fence unmodelled (site feature); boardwalk modelled. Lattice subdivision abstracted to mullioned panels. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# 80004055 — Chapel of the Transfiguration — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination text/photos in the Wyoming NPS cache, and compared `render.png`
(SE: entry gable foreground, brides' room right) against the nomination
photos (looking west ×3 incl. bell-canopy/chapel/shed group; looking east rear).

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (md5
`b41ab470644f0e604f885bffe52f48c3`, both). `sculpt.py` `FOOTPRINTS` carries
**both** modelled outlines: chapel `f60c916f-5ea9-46fc-8310-2fb8beb7b770` v2
and brides' room `88b5a807-8861-4451-84be-6b9cdfd9dfa0` v1.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Bell canopy missing (largest fix).** Nomination: three detached
   structures — bell canopy (four diagonally braced log poles, open shake
   gable, bell in rustic log cage, spanning the grounds entrance), chapel,
   and storage shed; photo 1 shows the canopy as the foreground identity
   element. It is unmodelled (footprintProblem `one-of-several`, correctly
   flagged). Add it in a later round; until then this is a partial complex.
2. **Second building identity/form:** modelled brides' room is a plain log
   gable block with blank side wall and small porch. The nomination's NE
   ancillary is a board-and-batten storage shed with a shallow shed roof
   over a drive-through area (photo 4). Reconcile which building the
   footprint is and match its documented/photo form, or label the
   discrepancy explicitly.
3. **Cross undersized:** photos show a large cross on the main/entry gable
   ridge; render cross is a small finial. Enlarge. Chimney present and
   roughly placed; entry plank door + steps present.
4. **Chapel form otherwise recognisable:** 22×50 ft log nave, smaller
   gables over projections, lattice casements along side walls, protruding
   sawn log ends and pale chinking all read. Altar (NW) large fixed-sash
   window is not visible from this render viewpoint — verify it exists at
   documented size/position on the NW wall; sacristy projection gable reads
   as an odd flap from SE and should be checked against the looking-east
   rear photo.
5. **Materials:** flat dark-brown roofs lack wood-shake texture/colour
   variation vs photos; log walls good. Lighten/variegate shake roofs.
6. Footprint fit 3.5: both named footprints, chapel outline 122.9 m² vs
   documented ~102 m² (22×50 ft) — close; deduction is for the unmodelled
   canopy/shed members, not identity.

---

## Independent Stage-5 Re-Judge (2026-12-31)

Independent judge (did not sculpt or fix). Read repo `SKILL.md`, building
`README.md` and prior stage-3 judge above, nomination Section 7 text and
photos in the Wyoming NPS cache (`80004055-Text.txt`, photos looking west
×3 including bell-canopy/chapel/shed group, looking east rear, shed), and
compared `render.png` (SE: bell canopy foreground, entry/cross, shed right)
against them. Altar (NW) window is not visible from the supplied SE render;
its enlarged size/position was checked only in `sculpt.py`/README, not
visually re-verified here.

Verification: `candidate.gltf` == `rounds/stage-5.gltf`, byte-identical
(443,856 bytes, sha256
`ce150567eea05fecf96473c8f305f578a698d6055e2324000ce98d651363afd5`, both;
`cmp` clean). `FOOTPRINTS` still carries both named outlines: chapel
`f60c916f-5ea9-46fc-8310-2fb8beb7b770` v2 and brides' room/shed
`88b5a807-8861-4451-84be-6b9cdfd9dfa0` v1; bell canopy has no footprint.

### Scores (0–5)

| Category | Stage 3 | Stage 5 |
|---|---|---|
| Massing / roof | 3.5 | 4.0 |
| Openings / bays | 3.0 | 3.5 |
| Features | 2.5 | 3.5 |
| Materials / color | 3.0 | 3.0 |
| Footprint fit | 3.5 | 3.5 |
| **Mean** | **3.10** | **3.50** |

**Verdict: PASS — exactly at the bar (mean ≥3.5, no category <3,
footprint ≥3); ship with quality noted. `one-of-several` caveat stands
for the footprint-less, estimated-placement bell canopy (anchor still
unverified), even though all three documented structures are now modelled.**

### Evidence / largest remaining discrepancy

1. **Stage-3 largest fixes landed.** Bell canopy now present SE on the
   boardwalk axis (four poles, open shake gable, bell/sign under it, photo 1
   orientation); second footprint remodelled from log block to
   board-and-batten shed with NE drive-through shed roof (photo 4 /
   Section 7, modern "Brides' Room" name discrepancy noted in README);
   cross enlarged on the entry-end ridge; sacristy moved to the NW/NE
   protrusion, removing the mid-nave flap; roofs lightened. Chapel reads
   clearly: 22×50 ft log nave, smaller entry/sacristy gables, lattice
   casements shotgun-fashion, protruding sawn log ends, pale chinking.
2. **Largest remaining: canopy placement/proportion and bell cage.**
   Canopy sits noticeably closer to the entry than photo 1's separated
   entrance group (short boardwalk), its roof reads heavy/oversized, poles
   are thin with bracing barely legible, and the bell-in-log-cage reads as
   a swing/platform under a prominent pale sign bar rather than a caged
   bell. This is the main footprint-fit deduction: placement is estimated,
   with no Overture footprint to root it.
3. **Cross/chimney detail:** cross is now large but thick/short-armed and
   visually collides with the pale, wide chimney immediately behind it;
   photos show a tall thin cross at the entry gable with the brick chimney
   further along the ridge. One spear-fascia end on the entry roof is an
   exaggerated spike vs the subtle tapered fascias in photos.
4. **Openings:** side lattice rhythm is regular (no window regression);
   entry door reads modern dark blue-grey with a pale square panel/transom
   vs the documented beveled vertical-plank door with wrought-iron
   hardware; shed door/windows are not legible on the rendered walls.
5. **Materials (weakest category, 3.0):** log walls/chinking and shed
   battens read, but roofs remain flat uniform taupe with no wood-shake
   texture/variegation (photos show strongly coursed shakes), and shed
   batten shadow strips are over-regular black striping — added complexity
   slightly beyond the evidence.
6. **Regression check vs stage 3:** no regression in chapel massing,
   window regularity, or footprint identity; complexity added (canopy,
   battens, cross, sacristy) is evidence-backed. Minor over-complication
   only in batten striping, door panel, and spear spike above. Footprint
   fit unchanged at 3.5: both named footprints exact, canopy estimated.
