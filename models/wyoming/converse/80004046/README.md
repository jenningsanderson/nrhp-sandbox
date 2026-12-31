---
nrhp_ref: '80004046'
name: Christ Episcopal Church and Rectory
state: wyoming
county: Converse
city: Douglas
address: 4th and Center Sts.
gers_id: 6f6e9457-2fd7-4b3e-b45f-ecba9ec21122
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: rectory in listing name unmodelled (boundary
  exclusion quoted); orientation inferred from footprint'
footprint_problem: one-of-several (complex-partial, reassigned; orientation provisional,
  rectory unmodelled)
lon: -105.3823854
lat: 42.7592564
eave_height_m: 5.5
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004046
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; complex-partial: rectory in listing name unmodelled
    (boundary exclusion quoted); orientation inferred from footprint'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3823854
  lat: 42.7592564
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000090000003a4e1b1f77585ac07918ffe329614540f98c9f2177585ac0991249f432614540453bb88578585ac0045372f3326145407bdb4c8578585ac0f201261532614540d3d5c2d17a585ac0c9827813326145403e16ecd07a585ac0d6e07d552e6145407418dd8b79585ac06ba054562e61454015f99a8a79585ac0509951e2296145403a4e1b1f77585ac07918ffe329614540
  bbox:
  - -105.3824963
  - 42.7590907
  - -105.3822706
  - 42.7593675
publishable: false
---

# 80004046 - Christ Episcopal Church and Rectory

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared/iterated. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD at stage 3 (judge mean 2.5) / stage 5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos fetched 2026-12-30 to shared cache; Section 7 read, photos viewed (1979-80, Mark Junge). 1898 Gothic Revival wood church by G.W.G. Van Winkle: steep roof, lancet leaded/coloured glass with simple tracery, buttresses, vertical planking, bell tower with shingling above/below arched louver loft, battlements, four slender corner spires with crosses; cruciform interior, rose inset over altar; ~30-year-old side addition with lancets, no buttresses yet; basement added. Verbal boundary: church + 20 ft, explicitly excludes another structure on the property (rectory not modelled).

## Match decision / footprintProblem evidence

REASSIGNMENT flagged: top candidate 33be1b9f (unnamed 17.8x34.9 m rectangle, dist 1.1 m, score 38.9) rejected — no name/form evidence and inconsistent with the photographed church. Chosen 6f6e9457, Overture-named 'Christ Episcopal Church' (name-sim 0.79, dist 46.9 m, 436 m2, 18.4x30.7 m envelope): name + cruciform-ish outline + corner-of-4th/Center position converge. footprintProblem: identity rests on the Overture name; internal orientation (tower NE, nave N-S, addition west) is inferred from the outline, not documented — judge should check against photos/map. Anchor unverified.

## Stages

1 Massing: nave, west side addition, NE bell tower. 2 Openings/features: lancets E/W/addition, altar window + rose disc S gable, tower entry/louvers, buttresses, pinnacles+crosses, steps. 3 Materials: shingled tower bands, battlements, water tables, finial. Render (NW, photo viewpoint) viewed: tower/pinnacles/addition read correctly; wall texture averages pale in render only.

## Palette / heights

White vertical siding, dark shingle roof, blue stained glass, white trim. Nave eave 5.5 m, ridge 9.6 m; tower battlement 17.0-17.65 m, pinnacle crosses to 21.3 m (70 ft tower height from Douglas walking-tour snippet found in web search 2026-12-30; other heights photo-estimated).

## Gaps / unmodelled complex members

Rectory/other structure excluded per boundary and not modelled. Addition side/orientation provisional. Interior cruciform/chancel not modelled. No Mapillary needed.

## Stage 5 fix (HELD at stage 3, mean 2.5; PENDING-REJUDGE)

Judge largest discrepancy addressed by re-reading the embedded footprint against Section 7 and the photos: the footprint decomposes into an E-W nave in the middle block, a tower protruding north at its NE corner, and the lower addition in the southern block -- matching the documented "30 year old addition to the south side". Tower narrowed 7x7 m to 4.4x4.4 m (slender, ~1/3 nave width), nave gable steepened (ridge 10.3 m), south addition lowered (eave 3.6 m, ridge 5.7 m, no buttresses per Section 7), west gable entry with flanking lancets and rose, east altar window with tracery divisions and rose inset, buttresses on both nave sides, shingled tower bands rebuilt as light coursed bands (not black slabs), battlements on all four tower faces, proper cross finials (vertical + crossbar) on pinnacles and west gable, tower entry with shed awning. Rectory: the verbal boundary states it "includes the building and surrounding land within 20'... and excludes another structure located on the Church property" -- the rectory/other structure is therefore excluded and not modelled; the listing remains complex-partial. footprintProblem: one-of-several -- identity rests on the Overture name, compass orientation (nave E-W, tower NE, addition south) is inferred from footprint decomposition + Section 7, not documented; anchor unverified. Regression/detail check: lancet counts regular (north 4, south 2, addition 4+4+2, tower louvers 4/face), no overlapping openings, no added complexity without evidence, silhouette/pinnacles/crosses checked against photos 1-2; render.png re-rendered from the southwest photo viewpoint and a northeast check view compared (tower/altar/awning read correctly). Remaining gaps: rectory excluded as above, orientation provisional, interior cruciform/chancel not modelled, leaded-glass pattern beyond tracery bars not modelled. `candidate.gltf` equals `rounds/stage-5.gltf` (hash-identical, fresh no-arg run verified).

## Judge reviews

# 80004046 Christ Episcopal Church and Rectory — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos (1979–80, Mark Junge), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 fa4b7a8f6a5648f29330fdc7e00f65dc127c3bb5f87cef60a8b744446db0ea20).

## Evidence summary
1898 Gothic Revival wood church: steep nave roof, slender battlemented bell tower with arched louver loft, shingling above/below, four corner pinnacles with crosses, lancet stained glass, buttresses, vertical planking; ~30-year-old addition on the **south** side with lancets and no buttresses. The property name includes the Rectory; the sculptor states the verbal boundary excludes another structure and the rectory is not modelled. Match was reassigned from the top unnamed candidate to an Overture-named footprint 46.9 m away, with internal orientation inferred from the outline.

Identity flag: complex-partial (also reassigned; orientation provisional, rectory unmodelled)
footprintProblem: one-of-several

| Category | Score |
|---|---:|
| Massing | 2.0 |
| Openings | 2.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.5 |

Verdict: HELD

Pass-bar assessment: fails all three — mean 2.5 < 3.5, categories below 3, footprint 2.0 < 3. A complex-partial/reassigned model with provisional orientation must not pass on component appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
Tower and plan proportions/orientation: the model tower is a 7×7 m block more than half the 12.1 m nave width, reading as a massive keep, whereas photos show a slender tower roughly a third of the nave width rising from the front corner. Combined with the addition modelled on the west while Section 7 says south side, the silhouette does not match the photographed church, and the rectory named in the listing is absent.

## Other discrepancies
- Nave roof pitch/eave relationship reads low and hip-like in render; front gable entry composition in photos is not reproduced (entry is in tower face).
- Shingled tower bands render as two heavy black slabs, far darker/more monolithic than photo shingling; battlements only on two faces.
- Lancets are uniform dark-blue slits without tracery, leaded pattern, or the large altar/rose window character; buttresses only on east nave and barely read.
- Vertical planking is coded as generic clapboard texture; addition roof/massing is oversized relative to the low side addition in photos.
- Pinnacles are present but too needle-like/dark and crosses are vertical sticks only.

## Fixes
1. Verify identity/orientation on imagery/map: confirm tower corner, nave axis, and south-side addition within the named footprint; record evidence or rematch. Resolve rectory status against the boundary — model it or document exclusion with quoted boundary text.
2. Narrow the tower to photo proportions, raise/steepen nave gable, and shrink/lower the side addition to the documented south position.
3. Lighten/segment shingle bands, add battlements on all tower faces, proper cross finials, buttresses on both nave sides, and tracery/fan division in lancets and altar window.
4. Re-render from photo viewpoints (front gable and tower-corner views) for re-judge.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached Section 7/photos, README, render.png and sculpt.py. `candidate.gltf` verified hash-identical to `rounds/stage-5.gltf` (md5 fb735e2e7e96ff793b6e231a44bb54a1), distinct from stage 3.

Identity flag: complex-partial (reassigned; orientation provisional, rectory excluded/unmodelled)
footprintProblem: one-of-several

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.9 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.9 < 3.5 and footprint 2.5 < 3 (no category below 3 otherwise). A complex-partial/reassigned model with inferred compass orientation and the named rectory absent must not pass on component appearance, even though the boundary exclusion is now quoted.

## Largest remaining discrepancy
Plan/orientation trust: the E-W nave, NE tower and south addition are inferred from footprint decomposition, not documented, and in render the low south addition reads as a long dominant wing rivalling the nave, whereas photos show a subordinate side addition behind/beside a front-corner tower composition. Identity rests on the Overture name after reassignment; the rectory in the listing name remains unmodelled.

Improved vs stage 3 (2.5 → 2.9), no regression in mean. Per-fix: tower narrowing 7×7→4.4×4.4 m — effective, no longer a keep, though still plain-faced; nave steepening and lowered south addition — directionally correct, addition still oversized in render; west entry/rose and east altar tracery — present but rose is a small blue disc and lancets remain uniform slits without leaded pattern; buttresses both sides — coded, but render shows essentially one token white post; shingle bands lightened — no longer black slabs, but now barely read at all and tower louvers are four blue rectangles, not arched louver openings; battlements all faces and proper cross finials — present, pinnacles still needle-like/dark; rectory boundary quotation — resolves documentation, not completeness.

Regression/detail check: lancet rhythms regular, no overlapping/irregular openings introduced; silhouette checked — battlements, four pinnacles and crosses present (not spire/statue confusion), but louver arches, shingle coursing and buttress rhythm do not read at render scale. No signage/dormers in evidence and none added.

Next fixes: 1. Verify orientation/identity on imagery/map (tower corner, nave axis, addition side) and record evidence, or rematch; state rectory exclusion in index/README quality fields. 2. Shrink/subordinate the addition massing to photo proportions. 3. Arch the tower louvers, make shingle bands and buttresses read, enlarge rose/altar tracery. 4. Re-render front-gable and tower-corner photo views.
