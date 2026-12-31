---
nrhp_ref: '72001295'
name: Ivinson Mansion and Grounds
state: wyoming
county: Albany
city: Laramie
address: Lots 1-8, block 178 (603 Ivinson Ave., Laramie Plains Museum)
gers_id: 5484ec31-aa34-4a14-bb17-a435e0d26db1
status: finished
footprint_problem: one-of-several
lon: -105.5890327
lat: 41.3120622
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001295
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.5890327
  lat: 41.3120622
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json candidate 3, reassigned)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001c000000c3c2a453b2655ac06273c410efa7444016c1ff56b2655ac002f5c18defa74440c96b6f01b2655ac0c1334690efa74440b7d26bb3b1655ac0c1334690efa74440b78d507db1655ac056212fb5efa744405e5cf45fb1655ac01ac1c6f5efa7444099017855b1655ac05bde663bf0a7444022b7706ab1655ac026df11baf0a7444064bd079eb1655ac0b4c70be9f0a74440ed44ee8eb1655ac0d1c0d9f7f2a744404c4d277eb1655ac0f5c4ce6ff3a74440ed5bf7a0b1655ac0484d60dff3a744405e2ee23bb1655ac0484d60dff3a7444034982b28b1655ac065bcf781f5a7444034396ba6b1655ac035385b8af5a744400ababda4b1655ac0ffdce1c0f5a744406f4be482b3655ac064462eeef5a74440695dfe9eb3655ac06b990cc7f3a74440cddab7a4b4655ac00c91d3d7f3a74440bbb4e1b0b4655ac090ebf021f2a7444020a8644ab5655ac007640a31f2a744403e1d3460b5655ac0bb14b24ef0a74440a42df87eb4655ac04aa18735f0a74440f72b5382b4655ac02cd093d7efa74440aa1bde62b4655ac06ed9c644efa744405d983be9b3655ac03337df88eea74440ece291d3b2655ac02d04de6eeea74440c3c2a453b2655ac06273c410efa74440
  bbox:
  - -105.5891953
  - 41.3119639
  - -105.5889378
  - 41.3121927
publishable: true
held_reason: null
---

# 72001295 - Ivinson Mansion and Grounds

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5 (stage-3 sha was af56ee1962fea83daa350ac1bd6a881039890265bececa29b51b772449549c16). Rendered with `pipeline/manual/render_fit.py`
(`render.png`, SE view) and visually compared with the nomination
photos; texture carries the wall colour (no near-white texture wash).
No generic generator, no photo textures, no Mapillary. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Built 1892 (W. E. Ware, contractor Frank Cook, ~$40,000): 31x61 ft, 35.5 ft high, three floors + cellar, front porch 17x32 ft; foundation and first level stone, above frame finished with pointed painted shingles; tower toward the front on each side (southeast octagonal, southwest cone/pyramidal in photos), turned/Eastlake porch work, "E.I.-1892" monogram, stained glass in the piazza. Block bounded University Ave. N / Ivinson Ave. S / Sixth St. W / Seventh St. E. Photos (south front + SE views, Laramie Plains Museum sign): pale shingled upper walls, dark trim bands, stone ground floor, central south gable dormer over a curved bay, hip-roofed porch on turned posts, paired arched windows in the west tower, diamond ornaments on the east tower. Carriage house (NE, brick, flat roof) and Virginia Cottage (1924, N) are separate structures, not modelled.

## Match decision / footprintProblem evidence

Top candidate ad8e9ac7-e97c-4a90-8b94-345cf0ee4811 (score 90.0, point-in-footprint, 291.7 m2 rectangle NE of the mansion) is a cottage/carriage block, not the mansion — the NRHP point falls between buildings. Reassigned to candidate 5484ec31-aa34-4a14-bb17-a435e0d26db1 v2 named 'Laramie Plains Museum' (score 24.3, 15.7 m, 364.2 m2, height 5.60 m), the southmost detailed outline with SE octagon and south porch/bay notches. Identity firm by name + south frontage; envelope 21.6x25.4 m includes rear wing/west bay vs the documented 31x61 ft core. footprintProblem: `one-of-several` (single value; mansion chosen from the mansion+cottages complex). Anchor is the footprint ring vertex-mean, unverified; never the NRHP point.

## Stages

1 Massing: stone ground floor + shingled upper main block, E-W gable roof, west square tower with steep pyramid, east octagonal tower with cone, west round bay, central south bay, north rear wing, chimneys. 2 Openings/features: south front window rhythm, paired arched west-tower windows, tower/bay/side/rear windows, central gable dormer, front porch (deck, hip roof, turned posts, rail, steps, door, stained-glass-class window). 3 Materials: dark trim/frieze bands, stone coursing bands, tower bands, porch frieze + pediment disc (unlettered monogram class); clapboard texture carries the pale painted-shingle wall colour.

## Palette / heights

Pale painted shingles, near-black roof/trim, stone ground floor. Eave 7.2 m, main ridge 9.6 m, west tower 12.6 m photo-estimated (documented 35.5 ft = 10.8 m overall; Overture height 5.60 m is a low ML estimate).

## Gaps

Diamond ornaments on the SE tower omitted (tab geometry read wrong in render); rear wing form/window rhythm generic-regular; carriage house and Virginia/Joslin cottages not modelled; interior/stained glass not modelled. No Mapillary needed.

## Stage 5 fix (2026-12-30, HELD 3.40) — PENDING RE-JUDGE

Per JUDGE fixes: (1) towers lowered to documented 35.5 ft = 10.8 m overall
(SW square/pyramidal 10.6 m, SE octagonal/cone 10.45 m, main ridge 9.3 m;
roof lightened from near-black); (2) SE octagon opened — windows on SE/S/E
faces per floor plus diamond ornaments between floors; the black tab was
the old window segment sitting at r=1.8 m inside the r=2.55 m tower, now
on-face; (3) porch roof re-hipped steeper/shorter-inset, turned-post
collars + brackets + denser spindle rail, stained-glass-class window kept,
pediment panel with monogram disc + cross bars (E.I.-1892 class, no
lettering texture); (4) central curved bay fenestrated on its curved
surface with cap/bands, third-floor south rhythm, rear wing west/east
windows + corner boards. FOOTPRINTS/anchor unchanged, one-of-several.
`candidate.gltf` == `rounds/stage-5.gltf`; stages 1-3 retained untouched.
Render viewed (SE): towers proportionate, SE windows/diamonds read, tab
gone. Status: **PENDING RE-JUDGE**, publishable false.

Stage-5 candidate sha256 `dd461d7a2596135d165bcc9274dc99a366700df8498f0baaffaef863205a5622`.

## Judge reviews

# JUDGE — 72001295 Ivinson Mansion and Grounds

Independent judge (did not sculpt), 2026-12-30, stage 3. Evidence: README
nomination Section 7 summary + photo description, render.png viewed,
candidate bounds checked. candidate.gltf == rounds/stage-3.gltf
(md5 da191789d7ba01592bec51cf5e69442a, verified). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Ship-everything: HELD = below bar /
iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.5 | 3.5 | 3.5 | 3.40 | **HELD** |

## Identity / footprintProblem

Identity firm: reassigned candidate 5484ec31-aa34-4a14-bb17-a435e0d26db1
named 'Laramie Plains Museum', southmost detailed outline with SE octagon
and south porch/bay notches; top candidate was a cottage/carriage block.
footprintProblem: `one-of-several` confirmed (mansion chosen from
mansion + carriage house + Virginia/Joslin cottages complex; those are
separate structures, correctly not modelled, and their absence alone is
not the reason for HELD). Anchor = footprint ring vertex-mean, unverified.

## Evidence summary

1892, 31x61 ft, 35.5 ft (10.8 m) high, three floors + cellar, front porch
17x32 ft; stone foundation/first level, pointed painted shingles above;
tower toward front on each side (SE octagonal, SW cone/pyramidal),
turned/Eastlake porch work, "E.I.-1892" monogram, stained glass in piazza;
central south gable dormer over curved bay, hip-roofed porch on turned
posts, paired arched windows in west tower, diamond ornaments east tower.

## Largest remaining discrepancy

The twin towers dominate as oversized near-black cones (model height
13.1 m vs documented 10.8 m overall) and the SE octagonal tower — the
signature element — renders blank: no windows, no diamond ornaments, and
a stray black tab artefact on its face. The porch roof is a flat black
slab, not the documented hip roof, and the central curved bay is a blank
white drum with no openings, so the south front reads plainer and heavier
than the photos despite correct overall composition.

## Specific fixes (next round, in order)

1. Lower towers toward documented 10.8 m overall; differentiate SW
   square/pyramidal vs SE octagonal/cone proportions per photos.
2. Open the SE tower: windows per floor + diamond ornaments; remove the
   black tab artefact.
3. Hip the porch roof; add turned-post/Eastlake detail and stained-glass
   class openings; letter or clearly model the monogram disc.
4. Fenestrate the central curved bay and regularise side/rear rhythm
   (rear wing currently a plain grey slab).

## Re-judge (stage 5)

Independent re-judge (did not sculpt), 2026-12-31. Evidence: README
nomination Section 7 summary + photo description and stage-5 fix note,
render.png viewed (SE), candidate bounds checked (span
20.35 x 26.06 m, height 10.8 m). candidate.gltf ==
rounds/stage-5.gltf (md5 77a3f3c9d4b8f6c971c7d016fb3933a6, verified
byte-identical). Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3. Ship-everything: verdict is quality only, HELD = below bar /
iterate, not withheld.

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 4.0 | 3.5 | 3.5 | 3.60 | **PASS** |

### Identity / footprintProblem

Identity firm: reassigned candidate 5484ec31-aa34-4a14-bb17-a435e0d26db1
named 'Laramie Plains Museum', southmost detailed outline with SE
octagon and south porch/bay notches; top candidate was a
cottage/carriage block. footprintProblem: `one-of-several` (single
allowed value; mansion chosen from mansion + carriage house +
Virginia/Joslin cottages complex, separate structures correctly not
modelled). Anchor = footprint ring vertex-mean, unverified, never the
NRHP point.

### Evidence summary

1892, 31x61 ft, 35.5 ft (10.8 m) high, three floors + cellar, front
porch 17x32 ft; stone foundation/first level, pointed painted
shingles above; tower toward front on each side (SE octagonal, SW
cone/pyramidal), turned/Eastlake porch work, "E.I.-1892" monogram,
stained glass in piazza; central south gable dormer over curved bay,
hip-roofed porch on turned posts, paired arched windows in west
tower, diamond ornaments on east tower.

### Largest remaining discrepancy

The main and porch roofs still read as heavy dark slabs and the
east/rear wing wall is a plain grey surface with generic-regular
windows, plainer than the shingled, trim-banded photos; the monogram
panel is a crude unlettered disc. These are finish-level gaps now,
not composition errors.

### Regression check

No regression; all four stage-3 fixes landed. Height is now exactly
the documented 10.8 m (was 13.1 m), towers differentiated SW
square/pyramidal vs SE octagonal/cone and no longer dominate; SE
tower is fenestrated per floor with diamond ornaments and the black
tab artefact is gone; porch roof is hipped with collared turned
posts, spindle rail and monogram disc; central curved bay is
fenestrated on its curve. Footprint/anchor unchanged, stages 1-3
retained.
