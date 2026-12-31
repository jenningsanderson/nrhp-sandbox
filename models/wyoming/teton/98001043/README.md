---
nrhp_ref: '98001043'
name: Upper Granite Canyon Patrol Cabin
state: wyoming
county: Teton
city: Moose
address: SW corner of park at Granite Canyon, Rendezvous Pass
gers_id: ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc v1 named 'Granite
  Canyon Patrol Cabin' (OpenStreetMap, 70.7 m2, score 59.4, name-sim 0.90, 3.1 m from
  NRHP point); outline 6.3x11.1 m in cabin frame (-8.3 deg) = main cabin plus centered
  north shed addition
lon: -110.8978118
lat: 43.6136269
eave_height_m: 2.9
total_height_m: 4.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001043
sculpt: sculpt.py
anchor:
  lon: -110.8978118
  lat: 43.6136269
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000005000000c423f1f274b95bc02ffa0ad28cce454064a2523676b95bc07017ab178dce4540b1f7e28b76b95bc060b829d489ce4540dcd8ec4875b95bc01f9b898e89ce4540c423f1f274b95bc02ffa0ad28cce4540
  bbox:
  - -110.8978605
  - 43.6135729
  - -110.897763
  - 43.6136808
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001043 - Upper Granite Canyon Patrol Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` and `rounds/stage-5.gltf`, byte-identical sha256 `961ec545dd17557fd60aef3e04582cc0779aa9bf90ffd974c93fa65fd4c280f7`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, camera SW matching the view-to-NNE front photo, south gable + west side; NE render also viewed: dark board-and-batten north shed with three-quarter door) and visually compared with the nomination photos, re-viewed for stage 5. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.90 held), publishable false.

## Evidence (nomination Section 7 + continuation read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to the shared Wyoming NPS cache 2026-12-31 (200, no 429); Section 7 and continuation read, photos viewed (view to SW, view to NNE front, view to NE, interiors). One-story log patrol cabin (1935, CCC/NPS Rustic) on log-sill foundation, nearly-square plan disrupted only by a small wood-frame shed-roof addition centered on the north elevation; large ~14-inch saddle-notched logs with chopper-cut chevron ends extending 18-24 inches beyond the notching, mortar daubing with pole stops, rough-cut 6-8 inch door/window trim. Rolled roofing/plywood over the front-gable roof, wide 20-inch eaves, exposed chopper-cut log purlin ends, flush-cut pole rafter ends, metal stove pipe low in the west slope. Front (south): board-and-batten double-leaf door offset east, granite-slab stoop, NFS sign reading "Granite Canyon Forks Patrol Cabin" atop the door. West: centered two-light fixed window with bear bars. North addition: dark-brown board-and-batten, three-quarter-height door centered. East: no features.

## Match decision / footprint_problem evidence

`wyoming-matches.json` records[98001043] top candidate `ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc` v1 named "Granite Canyon Patrol Cabin" (OpenStreetMap, 70.7 m2, score 59.4, name-similarity 0.90, 3.1 m from NRHP point) -- identity firm by name and isolation. In the cabin frame (-8.3 degrees) the outline is 6.3x11.1 m: stage 5 models the main cabin toward square (6.3x6.9 m) plus a distinct smaller centred north shed (3.4x3.0 m) inside the outline, the remaining north outline left unbuilt rather than inventing mass. footprint_problem: `none` (single allowed value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: main log cabin to 2.9 m eave, low front-gable roof ridge N-S to 4.85 m with wide eaves, centered north shed addition with shed roof. 2 Openings/features: south board-and-batten double door offset east with battens, sign board, granite stoop; west bear-bar window; north three-quarter shed door; stove pipe on west slope; purlin ends on south gable and rafter ends along eaves; east blank. 3 Materials: log coursing/daubing lines, protruding chevron corner log ends, shed board-and-batten strips, rough-cut door/window trim. 4 Judge gate: mean 2.90 held (massing 3.0, openings 3.0, features 2.5, materials 3.0, footprint 3.0); long-rectangle plan/illegible shed, log scale too fine, front features illegible, stove pipe too high, walls too dark. 5 Fix: main cabin shortened toward the documented nearly-square plan inside the preserved outline (FOOTPRINTS/anchor unchanged) with a distinct smaller centred north shed volume, remaining north outline unbuilt; log scale corrected to seven massive courses with pale mortar-daubing bands and corner ends projecting 0.55 m (documented 18-24 in); eaves widened, south purlin ends and eave rafter ends enlarged, gable log coursing added; dark NFS sign board enlarged over the offset-east double door; west window enlarged with thick proud bear bars; stove pipe lowered into the west slope near the eave; logs lightened to weathered grey-brown. Renders viewed SW (front/west) and NE (shed legible, three-quarter door framed).

## Palette / heights

Weathered grey-brown log walls (clapboard texture carries coursing) with pale daubing, dark rolled roof, dark-brown board-and-batten doors/addition, pale rough-cut trim/stoop, dark sign board. No documented dimensions: outline 6.3x11.1 m in cabin frame, main cabin 6.3x6.9 m + shed inside it, eave 2.9 m and ridge 4.85 m estimated from photos.

## Gaps / unmodelled complex members

Single-building listing; hitching post/log post and trail are site features, not modelled. Sign lettering abstracted to a plain board; chevron log-end cuts abstracted to protruding ends; interior not modelled. No Mapillary used; NPS photos sufficient.

## Judge reviews

# 98001043 — Upper Granite Canyon Patrol Cabin — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 + continuation and photos in the Wyoming NPS cache
(south front, west side with stove pipe, north shed addition, interiors),
and compared `render.png` (SW: south gable + west side) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`96c71bc6003a5f08c5bd87fb933ceff21e6454c12bd09b0491fc58852ed60207`, both).
`sculpt.py` `FOOTPRINTS` carries `ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc` v1.
footprintProblem: `none`.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **2.90** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Plan proportion / footprint use (largest fix).** Identity is firm
   (named "Granite Canyon Patrol Cabin", 70.7 m², 3.1 m from NRHP point),
   but text says *nearly-square* main cabin disrupted only by a *small*
   centred north shed addition, while the 6.3×11.1 m outline is modelled
   so the west wall reads as one long rectangle and the shed addition is
   not legible in this render. Shorten the main cabin toward square,
   give the north shed a distinct smaller centred volume, and re-render
   NE to verify its dark board-and-batten and three-quarter door.
2. **Log scale wrong.** Documented ~14-inch logs, saddle-notched,
   chopper-cut chevron ends extending 18–24 in beyond the notching —
   photos show roughly six to seven massive courses with huge protruding
   ends. Render shows many thin courses and small regular corner teeth.
   Reduce course count, increase log diameter/end projection; this is the
   cabin's main character.
3. **Front features illegible.** South board-and-batten double-leaf door
   offset east and granite stoop are present (good), but the NFS sign
   atop the door, exposed chopper-cut purlin ends, flush pole rafter ends
   and wide 20-inch eaves do not read; eaves look narrow and the gable is
   a plain dark triangle vs the log gable in the front photo. Enlarge
   eave overhang, purlin/rafter ends and sign board (lettering
   abstraction acceptable).
4. **West elevation:** centred two-light fixed window is present but small,
   bear bars are not legible, and the metal stove pipe sits high near the
   ridge where text/photos put it *low in the west slope*, angled. Lower
   and enlarge the pipe, make bear bars read. East elevation blank —
   correct per text.
5. **Materials:** dark rolled roof and dark-brown doors/addition are right
   in kind, but walls are uniform very dark brown vs weathered grey-brown
   logs with pale mortar daubing/pole stops in the photos. Lighten logs,
   add daubing contrast. Interior not modelled — acceptable, not scored.

---

# 98001043 — Upper Granite Canyon Patrol Cabin — Independent Stage-5 Re-judge

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`, building
`README.md`, prior stage-3 judge above, nomination Section 7 + continuation
and photos in the Wyoming NPS cache (south front, west side with stove pipe
and bear-bar window, north shed addition, interiors), and compared
`render.png` (SW: south gable + west side) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`961ec545dd17557fd60aef3e04582cc0779aa9bf90ffd974c93fa65fd4c280f7`, both).
`sculpt.py` `FOOTPRINTS` carries `ee15cfd0-0d5e-44e1-a930-234f1cbf2dcc` v1,
unchanged. footprintProblem: `none`.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.40** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+). Close: one features fix round
should clear it.**

## Evidence / largest fixes

1. **Plan/log-scale fixes landed, no regression.** Main cabin now reads
   nearly-square inside the preserved 6.3×11.1 m outline (remaining north
   outline honestly unbuilt rather than invented mass), seven massive log
   courses with pale mortar-daubing bands and corner ends projecting at
   documented 18–24 in scale replace the stage-3 thin striping. Wide eaves
   and low front-gable roof match the front/west photos; east blank correct.
2. **Sign board reads wrong (largest remaining fix).** The NFS sign atop the
   offset-east double door renders as a pale-framed transom with dark slots,
   not a dark sign board; in the front photo it is a small dark board resting
   on the door. Make it a solid dark board (lettering abstraction remains
   acceptable), sized to the photo.
3. **Stove pipe still too high and vertical.** Text/photos put the metal pipe
   low in the west slope, angled; the render pipe sits mid-slope, vertical.
   Lower it toward the eave and angle it as photographed.
4. **Openings good.** Offset-east board-and-batten double door with granite
   stoop and centred west two-light window with now-legible thick bear bars
   match Section 7/photos. North shed addition, its dark board-and-batten
   and three-quarter door are not verifiable from this SW render — include
   the NE render in the package so the centred-shed claim is checkable.
5. **Materials right in kind.** Weathered grey-brown logs, pale daubing,
   dark rolled roof and dark-brown door match the photos; purlin/rafter ends
   under the eaves still read as small ticks rather than chopper-cut log
   purlin ends, and gable log coursing is faint. Footprint fit 3.5: identity
   firm (named "Granite Canyon Patrol Cabin", 3.1 m from NRHP point) and the
   documented plan is respected inside the outline, capped by the unbuilt
   north outline and unverified anchor.
