---
nrhp_ref: '87002296'
name: Chicago and Northwestern Railroad Depot
state: wyoming
county: Natrona
city: Powder River
address: 35231 W. Dakota Ave.
gers_id: 3fd83e7a-dae9-4c37-b6a1-d87ba548e315
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; provisional longitudinal placement on ~29ft ML fragment of
  documented 80ft depot, anchor unverified; privy excluded
footprint_problem: too-small
lon: -106.986841
lat: 43.03432875
eave_height_m: 3.3
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002296
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; provisional longitudinal placement on ~29ft ML fragment of
    documented 80ft depot, anchor unverified; privy excluded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.986841
  lat: 43.03432875
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000007bdcb75a27bf5ac0cc5f217365844540fd86890629bf5ac055fb743c6684454091d0967329bf5ac020eeea55648445400f26c5c727bf5ac0c7d63384638445407bdcb75a27bf5ac0cc5f217365844540
  bbox:
  - -106.986905
  - 43.034287
  - -106.986777
  - 43.03437
publishable: false
---

# 87002296 - Chicago and Northwestern Railroad Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and copies it to `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp/hash-verified; rounds/stage-1..3 unchanged). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW/front view; west gable also rendered and checked) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary (NPS sufficient). Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-REJUDGE** (stage 3 HELD, mean 3.30), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos from shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1986 Collier: front/south facade, west gable end with POWDER RIVER sign, rear north + east side, garage/shed). 1910 one-story frame depot, documented 22x80 ft, eight bays, south front projection wing 4x15 ft, intersecting gable roof wood shingles, open eaves with tongue-and-groove soffits and bracketed cornices, novelty siding boxed corners, wood-pole foundation siding to grade, red-brick platform at facade. Facade: 5'11" sliding freight door west end + 7-light transom, two 2/2 double-hung + a pair of 2/2, 4-panel passenger door + transom, quarters door; wing double-hung west/east; east elevation three 2/2, southernmost converted to entrance of early-1970s bathroom addition; rear north four double-hung + 4-panel door; two ridge chimneys, one corbelled cap retained. Contributing privy and non-contributing garage/stable not modelled (complex members, see gaps).

## Match decision / footprintProblem evidence

Top candidate 3fd83e7a (Microsoft ML, score 68.2, 1.8 m, polygon-overlap 1.00) accepted as identity but **too-small**: rectangle 8.8x6.7 m — width equals documented 22 ft, length only ~29 of 80 ft, a fragment. Modelled at documented 80x22 ft centred on the fragment anchor along its axis (u=-17.7 deg ESE); which longitudinal third the fragment covers is unknown, so position along the axis is provisional. footprintProblem: too-small. Anchor unverified.

## Stages

1 Massing: documented rectangle + south wing, intersecting gables, wide eaves, bathroom lean-to east. 2 Openings: freight door+transom, facade/wing/rear/east windows and doors. 3 Materials: eave brackets, brick platform, two chimneys, west sign panel, boxed corners, freight-door frame. 4 Judge gate: HELD mean 3.30 (massing 4.0, openings 3.5, features 3.5, materials 3.0, footprint 2.5). 5 Fix: solid sliding freight door (brick-red panel, trim stiles/rails, diagonal brace, dark 7-light transom above — no longer a glazed grid); accent bucket recoloured red brick [0.48,0.23,0.16] so platform and both chimneys read brick (glazing moved to dark roof bucket, door transoms reglazed dark), corbelled course added to west chimney; POWDER RIVER sign raised/centred in west gable with trim rails. Placement/massing/openings unchanged — longitudinal position still provisional per too-small fragment. Render (SW + west) viewed: solid braced freight door, brick platform/chimneys, sign in gable; no massing/opening regression vs stage 3.

## Palette / heights

White novelty/clapboard siding, dark wood-shingle roof (also glazing), cream trim, red-brick accent (platform, chimneys, sign, doors). Heights photo-estimated: eave 3.3 m, ridge 5.7 m.

## Gaps / unmodelled complex members

Privy (contributing) explicitly still excluded at stage 5 (complex member, no dimensions in evidence) and garage/stable (non-contributing) not modelled; sign lettering, angled freight-door siding, soffit boards not modelled; longitudinal placement provisional per too-small fragment — footprint fit remains capped until placement is independently verified. No Mapillary needed.

## Judge reviews

# Judge review — 87002296 Chicago and Northwestern Railroad Depot (Natrona County, WY)

Independent judge: a separate agent who did not sculpt this model, judging
stage 3 critically against the README's nomination Section 7 summary and
photo list, `sculpt.py`, `render.png` (SW/front), and `rounds/`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
candidate.gltf == rounds/stage-3.gltf verified identical (sha256
0a9d573b4913df01188bdd6c79add5a4f24d4878139e182bb5ae141ee23fd0bd, cmp clean).

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| **Mean** | **3.30** |

Verdict: **HELD** — pass-bar assessment: fails (mean 3.30 < 3.5; footprint
2.5 < 3; no other category < 3). Ship with honest quality noted; iterate.

## Evidence checked

README Section 7 summary + 1986 Collier photo list (front/south facade, west
gable end with POWDER RIVER sign, rear north + east side, garage/shed):
1910 one-story frame depot, documented 22x80 ft, eight bays, south front
projection wing 4x15 ft, intersecting gable roof in wood shingles, open eaves
with bracketed cornices, novelty siding with boxed corners, red-brick
platform at facade; sliding freight door + 7-light transom at west end of
facade, 2/2 double-hung windows, 4-panel passenger and quarters doors, wing
windows west/east, east three 2/2 (southernmost converted for early-1970s
bathroom addition), rear north four double-hung + door, two ridge chimneys
(one corbelled cap retained). Contributing privy and non-contributing
garage/stable unmodelled, as declared.

## Identity check

Identity accepted but placement unverified. Chosen GERS
3fd83e7a-dae9-4c37-b6a1-d87ba548e315 is an ML fragment inside the NRHP
polygon, 1.8 m from the point, width matching documented 22 ft but length
only ~29 of 80 ft. The model is built at documented 80x22 ft centred on the
fragment along its axis; which longitudinal third the fragment covers is
unknown, so the building may sit up to ~8 m off along its axis. That
provisional longitudinal position — not the model's shape — caps footprint
fit below the bar. Anchor unverified.
footprintProblem: `too-small` (single allowed value).

## Largest discrepancy

The provisional longitudinal placement above. Largest modelling discrepancy:
the sliding freight door renders as a dark glazed grid (a `win` rectangle
plus transom) rather than a solid sliding door, and the red-brick platform
and both chimneys are near-black accent, so the platform reads as a black
slab and the chimneys as black stacks; the west POWDER RIVER sign panel sits
low on the gable end as an unlettered dark slash, barely legible in render.

## Regression / detail check

Stage 1 -> 2 -> 3: documented rectangle + south wing + intersecting gables
+ wide eaves + bathroom lean-to retained; stage 2 adds the facade/wing/
rear/east opening rhythm (regular rectangular sash stay regular, no
panelization shards, no invented arches); stage 3 adds brackets, platform,
chimneys, sign panel, boxed corners without massing regression or
over-complication. Silhouette vs photos: long low gabled depot with centre
wing and two ridge chimneys — correct; no spire/statue-type silhouette error.

## Specific fixes for next round

1. Verify longitudinal placement independently (aerial/address/track
   alignment) before any pass claim; record which third the fragment covers
   or re-centre the documented rectangle on verified evidence.
2. Make the freight door a solid panel with frame/diagonal brace, transom
   above; recolour platform red-brick and chimneys brick (one corbelled cap).
3. Raise/centre the west sign panel in the gable; lettering optional.
4. Model or explicitly keep excluding the contributing privy.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model, judging stage 5 against the NPS nomination text/photos in the
shared Wyoming cache (Section 7 and the 1986 Collier photo sheet:
front/south facade, west gable end with POWDER RIVER sign, rear north
and east side, garage/shed), README, `sculpt.py`, and `render.png`.
candidate.gltf == rounds/stage-5.gltf verified by sha256
0ff60916569fe9e00cce0f929364120559f0d2c4bfad84b8a8f34f9c2f531154
(both files; stage 3 remains
0a9d573b4913df01188bdd6c79add5a4f24d4878139e182bb5ae141ee23fd0bd).

Evidence: 1910 one-story frame depot, documented 22x80 ft, eight bays,
south projection wing 4x15 ft, intersecting gable roof in wood
shingles, open eaves with bracketed cornices, novelty siding with
boxed corners, red-brick stretcher-bond platform at the facade;
5'11" sliding freight door with angled siding and 7-light transom at
the west end of the facade, 2/2 double-hung windows (two plus a pair
on the facade, wing west/east, east three with the southernmost
converted for the early-1970s bathroom addition, rear north four),
4-panel passenger/quarters/rear doors, west POWDER RIVER sign, two
ridge chimneys with one corbelled cap retained. Contributing privy
and non-contributing garage/stable remain unmodelled, as declared.

Identity: accepted, placement still unverified. GERS
3fd83e7a-dae9-4c37-b6a1-d87ba548e315 is an ML fragment inside the NRHP
polygon whose width matches the documented 22 ft but whose length is
only ~29 of 80 ft; the documented 80x22 ft model is centred on that
fragment along its axis, and which longitudinal third the fragment
covers is still unknown, so the building may sit up to ~8 m off along
its axis. Anchor unverified.
footprintProblem: `too-small` (single allowed value).

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 4.0 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| **Mean** | **3.50** |

Verdict: HELD — pass-bar assessment (mean >= 3.5, no category < 3,
footprint >= 3; ship-everything, quality noted honestly): mean 3.50
meets its bar, but footprint 2.5 < 3 and is a category below 3, so
the model does not pass. The stage-5 modelling fixes land; the hold
is now solely the provisional longitudinal placement.

## Largest remaining discrepancy

The unverified longitudinal placement on the too-small fragment
above — no modelling change can lift footprint to 3 until placement
is independently verified (aerial/address/track alignment) or the
rectangle is re-centred on verified evidence. Largest modelling
discrepancy: the freight door is now a solid braced panel (correct
in kind) but brick-red rather than the angled novelty siding of the
photos, the platform is a plain red slab with no stretcher-bond
reading, and the raised west sign panel is unlettered; the
contributing privy is still excluded.

Regression check vs stage 3 (HELD, mean 3.30): no regression.
Overall glTF bounding box is identical to stage 3 and massing,
wing, intersecting gables, eaves, bathroom lean-to and the full
opening rhythm are unchanged (regular rectangular sash stay regular,
no panelization shards, no invented arches; silhouette still a long
low gabled depot with centre wing and two ridge chimneys, no
spire/statue-type error). Stage 5 fixes exactly the stage-3 faults:
freight door solid with trim stiles/rails and diagonal brace under a
dark 7-light transom (no longer a glazed grid), accent bucket
recoloured red brick [0.48,0.23,0.16] so platform and both chimneys
read brick with a corbelled course on the west chimney, and the sign
panel raised/centred in the west gable (z 3.62-4.14, between eave
3.3 and ridge 5.7) with trim rails. Scores move openings 3.5->4.0
and materials 3.0->3.5; massing, features and footprint unchanged.
