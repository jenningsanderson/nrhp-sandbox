---
nrhp_ref: '86001398'
name: Barn at Oxford Horse Ranch
state: wyoming
county: Albany
city: Laramie
address: 868 US 287
gers_id: 14c668f8-9c03-43a7-9730-00d0335905ff
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: barn only of 3 contributing buildings'
footprint_problem: one-of-several
footprint_evidence: 'top candidate 14c668f8 ''Barn at Oxford Horse Ranch'' match (1.8
  m from NRHP point, 837.7 m2, Microsoft ML Buildings) bbox 17.6x49.7 m vs documented
  158 ft 8 in x 50 ft (48.4x15.2 m): identity firm by size/position/N-S orientation,
  outline somewhat too wide, documented plan centred inside it; two contributing outbuildings
  outside this footprint'
lon: -105.59269
lat: 41.1880192
eave_height_m: 4.6
total_height_m: 11.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001398
sculpt: sculpt.py
anchor:
  lon: -105.59269
  lat: 41.1880192
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 4
  wkb: 01030000000100000005000000de8e705af0655ac0baa46abb099844409373620fed655ac0483140a20998444069c6a2e9ec655ac0e8dd585018984440b5e1b034f0655ac088d51f6118984440de8e705af0655ac0baa46abb09984440
  bbox:
  - -105.592795
  - 41.187794
  - -105.592585
  - 41.188244
publishable: false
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
    noted, iteration continues; complex-partial: barn only of 3 contributing buildings'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001398 - Barn at Oxford Horse Ranch

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` unchanged and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW/ramp side; SE front and due-west ramp views also rendered and checked) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage 5 fix round after HELD 3.20), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (side/end looking NW, end/near facade looking SSE, earthen ramp to loft looking east, SW front-facade view; fold barn, shed/corral and interiors also viewed). Massive 1887 log barn 158 ft 8 in long x 50 ft wide on a sandstone foundation, horizontal squared logs mortised into vertical posts at exact 17 ft intervals dividing the long facades into nine equal sections, strict bilateral symmetry; massive ground-level sliding doors in the gable ends and in the 1st/5th/9th sections of the long facades, fixed 4-light windows centred in even sections 2/4/6/8, larger square sliding plank loft doors in the 3rd and 6th sections, 4/4 double-hung gabled dormers directly above the loft doors, gabled ventilator cupolas straddling the ridge immediately above the dormers, cedar-shingle gable roof, distinctive earthen ramp on the back (west) for wagon access to the loft. Corrals/fences are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[86001398] top candidate 14c668f8-9c03-43a7-9730-00d0335905ff v4 (Microsoft ML Buildings, 837.7 m2, score 39.4) is 1.8 m from the NRHP point with bbox 17.6x49.7 m against the documented 48.4x15.2 m -- identity firm by size, position and N-S long axis; the outline is somewhat too wide (tracing slack), so the documented plan is sculpted centred inside it. Because the listing has 3 contributing buildings and only the barn is modelled, footprintProblem is the single allowed value `one-of-several`; the width caveat is recorded here and in held_reason. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: 48.4x15.2 m log box, steep gable roof, stepped earthen loft ramp on the west side at centre. 2 Openings/features: nine-bay rhythm both long facades (ground sliding doors sections 1/5/9, 4-light windows even sections, square loft doors sections 3/6), gabled dormers above the loft doors, ridge ventilator cupolas, centre loft door onto the ramp, gable-end doors and loft windows. 3 Materials: sandstone foundation band, vertical posts at the 17 ft bay divisions, eave trim, ramp rails. Render (SE, front/south end) viewed and iterated once (dormer orientation corrected to face out of each roof slope, log palette lightened): long low log mass, bay rhythm, dormers and cupolas read against the nomination photos; clapboard texture carries the squared-log colour.

## Stage 5 (judge fix round)

Per JUDGE.md fixes: square loft doors enlarged to 2.0x1.95 m plank slabs with rails/stiles (ground/gable sliding doors likewise, no glazed transoms), dormers enlarged to 1.9 m wide with 4/4 sash, cupolas enlarged/proud of the ridge with vent openings on all faces; roof pitch raised (ridge 8.6 -> 9.6 m) per gable-end photos; materials separated -- horizontal squared-log coursing bands on all walls, darker weathered cedar roof, near-black plank doors, deeper jointed sandstone foundation; west ramp rebuilt as a continuous earthen wedge with plank deck, cross-joints and fence rails to an enlarged X-braced centre loft door. Loft-door/dormer/cupola bays moved from the literal Section 7 3rd/6th to 3rd/7th: the ramp photo shows dormers and cupolas symmetric about the centre ramp (the text's own strict bilateral symmetry), and the 6th-section reading stacks a loft door over that section's even window. Embedded FOOTPRINTS and ring-vertex-mean anchor unchanged. Pending re-judge.

## Palette / heights

Stage 5: weathered tan-brown squared-log walls (clapboard texture carries the colour) with dark coursing, dark grey-brown cedar-shingle roof, near-black plank doors/posts, pale sandstone foundation. Heights photo-estimated: eave 4.6 m, ridge 9.6 m, cupolas 11.05 m.

## Gaps / unmodelled complex members

Two contributing outbuildings (fold barn, shed) and corrals unmodelled; interior stalls/loft not modelled; loft-door/dormer/cupola bays modelled at 3rd/7th sections per ramp-photo symmetry, against the literal 3rd/6th text (see Stage 5; re-judge to confirm). No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# JUDGE — 86001398 Barn at Oxford Horse Ranch (Albany County, WY)

Independent judge (did not sculpt), stage 3, 2026-12-30. Evidence:
nomination Section 7 text and Photos viewed from NPS cache
(`86001398-Text.pdf` / `86001398-Photos.pdf`, sheet incl. side/end,
ramp, SW front, fold barn and shed views), `render.png`, README and
`sculpt.py` inspected for hidden elevations. No sculpt/README edits;
only this JUDGE.md written. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Ship-everything: HELD = below bar / iterate, not
withheld. Complex-partial (one-of-several) is flagged separately and
is not by itself the reason for the verdict.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`,
sha256 `34fa5ea3e5304a8590445b7b9d2bb3538b030e5c26771538a3dd606286509a6f`.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.0 | 3.0 | 3.20 | **HELD** |

## Identity / footprintProblem

Identity firm: named candidate `14c668f8-9c03-43a7-9730-00d0335905ff`,
1.8 m from NRHP point, N-S long axis and size converge with the
documented 158 ft 8 in x 50 ft (48.4 x 15.2 m) barn.
footprintProblem: `one-of-several` — barn only of 3 contributing
buildings (fold barn and shed unmodelled, corrals site features).
Footprint caveat separate from identity: outline bbox 17.6 x 49.7 m is
somewhat wider than the documented plan; model is the documented plan
centred inside it, so on the map it sits inset from its GERS outline
on both long sides. Anchor ring-vertex-mean, unverified.

## Evidence summary

Section 7: massive 1887 log barn, sandstone foundation, horizontal
squared logs mortised into vertical posts at exact 17 ft intervals,
nine equal sections, strict bilateral symmetry; massive ground
sliding doors in gable ends and sections 1/5/9 of long facades, fixed
4-light windows in even sections 2/4/6/8, larger square sliding plank
loft doors in 3rd and 6th sections, 4/4 gabled dormers directly above
the loft doors, gabled ventilator cupolas straddling the ridge above
the dormers, cedar-shingle gable roof, earthen ramp on the back (west)
for wagon access to the loft. Render (SE) shows the long low mass,
nine-bay rhythm, ground doors 1/5/9, even-section windows, dormers
and cupolas in the right bays.

## Largest remaining discrepancy

The identity features are present but token-sized and the surfaces
merge: dormers and ridge cupolas render as small bumps rather than
the legible gabled dormers/cupolas of the photos, the square loft
doors read as small high windows (not larger square plank doors), and
walls and cedar roof are one flat brown with no horizontal squared-log
coursing, so the nine-bay log construction that defines the barn is
carried only by thin posts and dark door slabs. The west earthen ramp
is a stepped block stack in code, not a smooth earthen/plank ramp
with the centre loft door reading at photo scale, and it is not
visible in the chosen render viewpoint.

## Specific fixes (next round, in order)

1. Enlarge loft doors to true larger-square proportion, dormers to
   photo scale with readable 4/4 sash, and cupolas with gabled caps
   and vent openings proud of the ridge.
2. Separate materials: horizontal squared-log coursing/colour on
   walls vs weathered cedar-shingle roof tone; plank texture/rails
   on sliding doors; sandstone foundation more legible.
3. Rebuild west ramp as a continuous earthen slope with plank deck
   to the centre loft door; re-render from the ramp (east-looking)
   and SW front photo viewpoints to verify both long facades.
4. Check roof pitch/eave against photos (model eave 4.6 m / ridge
   8.6 m reads shallow) and confirm 3rd/6th loft-door placement
   against photos before changing the literal Section 7 reading.

## Re-judge (stage 5)

Independent re-judge (did not sculpt), 2026-12-31. Audit first:
`candidate.gltf` == `rounds/stage-5.gltf`, byte-identical, sha256
`8f0e1ddac6e8459ef499b0f7130b68846d75e22fb700ca06dbc175c3ed1ca748`.
Evidence: nomination Section 7 re-read this pass from NPS Text PDF
(158 ft 8 in x 50 ft, sandstone foundation, squared logs into posts at
17 ft / nine sections, strict bilateral symmetry, ground sliding
doors in gable ends and sections 1/5/9, 4-light windows in even
sections 2/4/6/8, larger square plank loft doors in 3rd and 6th
sections, 4/4 gabled dormers above them, gabled ventilator cupolas
straddling the ridge above the dormers, cedar-shingle gable roof,
earthen back ramp for wagon access to the loft, two contributing
outbuildings); Photos PDF captions read this pass, images not
extractable here, so no new photo claim is made. Also `render.png`
(SW/ramp side) viewed, `sculpt.py` and README inspected for hidden
elevations and stage-5 changes. Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Ship-everything: shipped either way; HELD =
below bar / iterate, not withheld. Complex-partial coverage is not
passed on appearance alone.

Identity / footprintProblem: identity firm — named candidate
`14c668f8-9c03-43a7-9730-00d0335905ff`, 1.8 m from NRHP point, N-S
long axis and size converge with the documented barn.
footprintProblem: `one-of-several` (single allowed value; barn only
of 3 contributing buildings, fold barn/shed and corrals unmodelled).
Outline bbox 17.6 x 49.7 m is wider than the documented 15.2 m plan;
the documented 48.4 x 15.2 m plan is centred inside it, so the model
sits inset from its GERS outline on both long sides. Anchor is the
footprint ring vertex-mean, unverified, never the NRHP point.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 3.0 | 3.40 | **HELD** |

What improved: ridge raised 8.6 -> 9.6 m; square loft doors, dormers
and ridge cupolas enlarged and now legible; horizontal squared-log
coursing, darker cedar roof, near-black plank doors and jointed
sandstone foundation separate the surfaces that merged at stage 3;
west ramp is now a continuous earthen wedge with plank deck,
cross-joints and rails to the centre loft door, visible in the
render. Nine-bay post rhythm and ground doors 1/5/9 read on both
long facades in code.

Largest remaining discrepancy: the identity features still read
small against the dominant dark roof plane — dormers/cupolas are
legible but token-scale, even-section windows are tiny, the gable
triangle is plain tan with no log coursing, and the enlarged centre
loft door (4.3 m wide, h 4.3-7.45 m at the wall plane, above the
4.6 m eave) reads in the render as a large dark panel laid on the
roof slope rather than a door in a wall/dormer. Separately, the
loft-door/dormer/cupola bays were moved from the literal Section 7
3rd/6th sections to 3rd/7th on a ramp-photo symmetry argument; the
symmetry logic is plausible and the 6th-section reading does stack
a loft door over an even window, but this re-judge could not verify
the photo, so the deviation from the canonical text remains
unconfirmed and is not credited as resolved.

Regression check (stage 3 -> 5): no over-complication; windows stay
regular, bay rhythm unchanged, length span unchanged, height
9.8 -> 11.05 m is the intended cupola/ridge raise. The bay
relocation and centre-door-on-roof reading above are the only
stage-5 regressions/risks. Next round: verify 3rd/6th vs 3rd/7th
against the ramp photo itself and record it, resolve the centre
loft door's wall/roof junction, course the gable ends, and enlarge
dormers/cupolas toward photo scale.
