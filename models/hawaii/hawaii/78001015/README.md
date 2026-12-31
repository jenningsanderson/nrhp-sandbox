---
nrhp_ref: '78001015'
name: Mokuaikaua Church
state: hawaii
county: Hawaii
city: Kailua-Kona
address: Off HI 11
gers_id: ad104050-f736-45e9-9150-b497e3d58b47
status: finished
held_reason: null
lon: -155.993712625
lat: 19.639614875
eave_height_m: 7.5
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001015
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 613159de-c8d8-49d3-a647-b5175c1407a0
  judge_agent: 57170f3f-0fe0-4548-8720-051e48615e1a
  fix_agent: c44c4698-e285-4427-b3d4-770a11d0c5ca
  rejudge_agent: 82c8fa85-425a-457b-9e25-6f8f95a4f2cf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.993712625
  lat: 19.639614875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000076c075c5cc7f63c0da102dc3c9a3334058bb37d0cd7f63c0fb0d6ec6c4a3334050977b37cc7f63c08d81d0d5b1a3334089ec832ccb7f63c097033dd4b6a3334076c075c5cc7f63c0da102dc3c9a33340
  bbox:
  - -155.9938737
  - 19.6394323
  - -155.9935515
  - 19.6397974
publishable: true
---

# 78001015 - Mokuaikaua Church

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 1, lon/lat
outline at line start). Rounds: stage-1 massing, stage-2 +openings,
stage-3 +materials/refinement (= candidate). Rendered render.png and
compared with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

Section 7 + 12 photos viewed: 48x120 ft lava-rock/coral-mortar church, gable roof, high steeple with shingled spire, bartizans at rectangular base top, polygonal clapboard core with louvered arches, cut-stone quoins, segmental cement pediments over two altar-opposite doorways, central window above. REASSIGNED: point-in candidate 506d5201 (219.5 m2, 20.3x10.8 m) contradicts 48x120 ft (535 m2); named candidate ad104050 'Mokuaikaua Church' 142.6 m south, 600.3 m2, 38.0x15.8 m matches 36.6x14.6 m nomination dims - NRHP point is offset. Coordinator must update index GERS.

Identity confidence: high after reassignment (exact name + dimensions); NRHP point erroneous.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented doors/windows/porch/steeple/lanai.
3. Materials/refinement: trim, bands, posts/rails/steps, palette.

## Palette / heights

Eave 7.5 m, total 18.5 m (see sculpt.py comments;
Overture height/floors in queue file where available).

## Gaps

Undocumented elevations use regular fenestration consistent with the
documented elevations; inferred items are labelled in sculpt.py/README.

## Stage-5 fix round (re-judge pending; verdict unchanged)

Judge's largest discrepancy addressed first: the six tall arched side
windows are removed and replaced with the photographed pattern — small
rectangular windows high on each stone side wall (0.95 m wide,
4.7–6.2 m) plus two arched side doorways per side, each with a
segmental (shallow-arched) cement pediment shaped as an arc, not a flat
box. The rear (steeple-end) elevation gained its single central
pedimented door and a small square gable vent; the two altar-opposite
end doorways keep their positions but now carry segmental pediments.
The spire is darkened to shingled near-black/brown (accent palette,
which also darkens the openings) instead of light-grey roof material,
the white rectangular steeple base is raised in two tapering steps to
above the ridge with small white bartizan pinnacles (dark caps) at its
corners, and the polygonal core/louvered arches moved up with it.
Quoins are now flush alternating cut-stone blocks (long/short courses,
proud by 0.07 m) instead of protruding full-height columns. Massing,
footprint, and steeple silhouette otherwise unchanged; no cross/finial
added (none documented). Saved as rounds/stage-5.gltf; render.png
updated; candidate.gltf verified byte-identical to stage-5 after a
clean no-argument rebuild.

## Judge reviews

# Judge review — 78001015 Mokuaikaua Church

Judge: independent judge (did not sculpt). Scored very critically against
nomination Section 7 and VIEW photos in `.cache-nrhp-match/nps-hi/`,
`render.png` plus an opposite-elevation render from `candidate.gltf`,
and `sculpt.py`/`README.md` identity and footprint caveats.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Evidence

Section 7 + 12 photos re-read: 48x120 ft lava-rock/coral-mortar church, gable roof, high steeple with shingled spire, bartizans at top of rectangular base, polygonal clapboard core with louvered arches on wide sections, large cut-stone quoins, segmental cement pediments over two altar-opposite doorways with central window above. Photos show dark rubble stone walls, white steeple, dark shingled spire, small rectangular side windows high on the wall, arched side doorways with pediments, and a single central pedimented door plus small square gable vent on the rear (south) elevation. Identity by reassigned named footprint (ad104050) matching nomination dimensions; NRHP point offset and stale index GERS remain coordinator caveats. Wall texture in candidate.gltf is dark (avg RGB ~95,85,75); the flat render tool ignores texture, so pale walls in render.png are a renderer artefact, not scored as wall colour.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / colour | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.20** |

**Verdict: HELD** (mean 3.20; pass bar mean >= 3.5, none < 3, footprint >= 3)

## Largest discrepancy

Side openings contradict the photos: six tall arched windows per side are modelled, where photos show small rectangular windows high on the stone wall plus arched, pedimented side doorways.

## Regression / detail pass

Steeple silhouette is recognisable (rectangular base, polygonal core, spire, bartizan-like corner cones) but the base is short/buried in the roof and the spire is light grey 'roof' material instead of dark shingles. Quoins are modelled as full-height protruding pilaster boxes, not flush alternating cut stone. Pediments are flat boxes, not segmental. Window regularity is good but the regular rhythm itself is invented. No cross/finial is documented in photos and none is added — correct.

## Specific fix instructions

1. Replace the six tall arched side windows with the photographed pattern: small rectangular windows high on each side and arched side doorways with segmental pediments; add the rear elevation's single central pedimented door and small square gable vent.
2. Darken the spire to shingled near-black/brown, raise/taper the white rectangular steeple base above the roof as photographed, and keep bartizans as small white pinnacles at the base corners.
3. Make quoins flush alternating blocks at corners instead of protruding full-height columns; shape pediments as segmental arches.

## Re-Judge (stage-5 fix, independent re-judge)

Re-judge: independent judge (did not sculpt or fix these models).
Re-read nomination evidence in `.cache-nrhp-match/nps-hi/` (Section 7 +
photos), viewed `render.png` plus an opposite-elevation render from
`candidate.gltf` (verified byte-identical to `rounds/stage-5.gltf`),
and checked regression against `rounds/stage-3.gltf`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Evidence

Section 7 re-read (48x120 ft lava-rock/coral-mortar church, gable roof, shingled spire, bartizans at top of rectangular base, polygonal clapboard core with louvered arches, large cut-stone quoins, segmental cement pediments over two altar-opposite doorways with central window above) and nomination photos viewed (dark rubble walls, white steeple, dark spire, small high rectangular side windows, arched pedimented side doorways, single central pedimented rear door with small square gable vent). Flat render ignores wall texture; dark wall material in candidate.gltf is not scored as pale.

### Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.50** |

**Verdict: PASS** (mean 3.50; pass bar mean >= 3.5, none < 3, footprint >= 3)

### Regression / detail pass

Vs stage-3: six tall arched side windows replaced by small high rectangular windows plus arched pedimented side doorways, rear door/vent added, spire darkened to near-black/brown, steeple base raised/tapered with bartizan pinnacles, quoins now flush alternating blocks, pediments segmental — all documented changes, no regression or invented ornament (no cross added, correct).

### Largest remaining discrepancy

Steeple proportions are still the weakest element: the rectangular base remains largely buried in the roof and the polygonal core/spire read squat and wide against the tall, slender white tower in the photos, with dark bartizan caps where photos show white pinnacles. Recognisable and documented in pattern, but a taller exposed base and slimmer spire would raise massing/features.
