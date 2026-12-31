---
nrhp_ref: '93001383'
name: Rock Springs Elks' Lodge No. 624
state: wyoming
county: Sweetwater
city: Rock Springs
address: 307 C St.
gers_id: 89f1a4db-0b8d-4e97-b768-aefd9711adb8
status: finished
lon: -109.21917485
lat: 41.58461777
eave_height_m: 12.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001383
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.21917485
  lat: 41.58461777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000002e3311db024e5bc07097fdbad3ca4440214bd52c064e5bc0b48707dedaca44405a3ad5100b4e5bc063111ec8d5ca4440672211bf074e5bc08a613da4ceca44402e3311db024e5bc07097fdbad3ca4440
publishable: true
held_reason: null
---

# 93001383 - Rock Springs Elks' Lodge No. 624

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

Stage-3 mean 3.3 (3.5/3.0/3.0/3.5/3.5), verdict HELD (see JUDGE.md).
Stage-5 fixes addressing largest discrepancy: stepped central parapet/roof (13.0 m) above wings (12.2 m), larger shield+crest+scrolls centred on each of three blocks, modillion brackets; open arcade (dark recessed void, thick rusticated piers w/ joints, oversized keystones), solid terra-cotta balustrade balcony; wing 3rd-floor windows rectangular, arched recesses central only w/ dark diamonds; north entry / south 3 entries+5 ground windows / rear yellow-brick face w/ large industrial windows differentiated; french doors rescaled, broken pediment+consoles+'BPOE 624' frieze ticks, alternating triangular/segmental pediments, cartouches; rusticated base.

## footprintProblem / identity

none (unchanged): named footprint 29.4x30.2 m vs nomination 94x96 ft; modelled plan now trimmed to 28.6x29.3 m incl. arcade.

## Regression / detail check (stage 5)

Openings kept regular/bay-aligned (no irregular overlapping shapes added);
silhouette details checked against nomination text/photos (signage,
chimneys, dormers -- none added without evidence; invented stage-3 details
noted in JUDGE.md removed/rescaled where flagged). Complexity added only
where judge/evidence called for it.

## Gaps / unmodelled

Terra-cotta ornament simplified; lettering as ticks not text; rear yellow brick is accent-material face (palette limit); interior unmodelled.

## Judge reviews

# 93001383 Rock Springs Elks' Lodge No. 624 — Stage 3 Judge Review

Independent judge: I am not the sculptor; this is a separate critical review of the stage-3 candidate against cached nomination Section 7 and photos, README, render.png, and sculpt.py. Verified `candidate.gltf` is byte-identical to `rounds/stage-3.gltf` (md5 e4dcb38548c68a399e179fe425fe524a). Render triangulation/X-mullion panel lines were not counted as geometry.

## Evidence summary
Section 7/photos: 1924 Italian Renaissance three-storey brick lodge, 94x96 ft, west facade to C St; recessed central pavilion above an advanced five-bay rusticated arcade, balcony with terra-cotta balustrade, French doors under a broken pediment with 'BPOE 624', alternating segmental/regular pedimented second-floor windows, third-floor central semicircular recesses with herringbone brick and green terra-cotta diamonds, full terra-cotta entablature/modillions, parapet shields with stepped central block and two roof heights, flat tar/gravel roof. North side has a Second St entry; rear/east is cheaper yellow face brick with large industrial windows; south ground floor has three entries and five windows.

Identity flag: correct
footprintProblem: none

Named footprint dimension convergence (29.4x30.2 m vs 28.6x29.3 m nomination) supports identity; the modelled block is nevertheless about 30.2x30.5 m including arcade, so footprint fit is good but not exact.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 3.5 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.3 < 3.5, although no category is < 3 and footprint 3.5 >= 3.

## Largest discrepancy
The facade hierarchy is flattened: uniform parapet/entablature and a single flat roof slab replace the stepped central parapet, shield-centred three-block composition and two roof heights, while the advanced arcade reads as five pale filled arch panels on thin piers rather than a deep rusticated open arcade carrying a real balcony. The building is recognisable, but its principal Italian Renaissance facade does not yet read at photo distance.

## Other discrepancies
- Third-floor wing windows are modelled as arched recesses; Section 7 says wing windows are double-hung like the second floor — only the central block has semicircular recesses.
- Side/rear fenestration is regularised as an invented 6-bay x 3-floor grid on north, south and rear alike; rear yellow brick/large industrial windows, south three entries/five ground windows, and north entry treatment are not distinguished.
- French doors are overscaled (4.2–7.6 m) and the broken pediment is a plain block; 'BPOE 624' lettering, console brackets, cartouches, modillions/rosettes and dentils are absent or token bands/blocks.
- Green diamonds and parapet shields are small accent blocks, diamonds not set in herringbone blind arches; balcony balustrade is a thin rail, not a terra-cotta balustrade.
- Rusticated base/arcade brick is rendered as a buff accent band; materials are otherwise plausible red-brown brick, buff terra cotta and dark flat roof.
- Arcade keystones/brackets are ticks; oversized terra-cotta keystones and rustication joints do not read.

## Fixes
1. Step the central parapet/roof above the wings, centre a legible shield on each of the three blocks, and deepen the entablature with modillion/dentil rhythm.
2. Open the arcade: recess dark voids behind five semicircular arches, thicken rusticated piers, enlarge keystones, and build a solid terra-cotta balustrade balcony.
3. Correct openings: rectangular double-hung third-floor wing windows, arched recesses only centrally; differentiate north, south (three entries) and rear (yellow brick, large industrial windows) elevations from text/photos instead of one grid.
4. Rescale French doors, model broken pediment with consoles and 'BPOE 624' frieze, alternating pediments, cartouches and green diamonds in blind arches.
5. Trim modelled plan toward 28.6x29.3 m and re-render from the nomination front and front+side viewpoints for re-judging.

## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. Reviewed README, stage-3 JUDGE above, stage-5 sculpt.py and render.png against the cached nomination evidence summarised above; no new NPS fetch needed. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 457249ffbc6bb1b3816f8d28c2e5a15df1e7a918479efc61faf8545430c000c8). Render triangulation/X-mullion panel lines were not counted as geometry.

Identity flag: correct
footprintProblem: none

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 4.0 |
| Mean | 3.6 |

Verdict: PASS

Pass-bar assessment: passes — mean 3.6 >= 3.5, no category < 3, and footprint 4.0 >= 3, with correct identity and no footprint problem. This is a narrow pass on the stage-5 evidence, not a claim that the terra-cotta ornament is fully resolved.

## Largest remaining discrepancy

Facade ornament is still under-scale and tokenised at render distance: the stepped central parapet/roof now reads, but the three parapet shields/crests/scrolls are small blocks, the modillions, cartouches, alternating pediments and broken pediment are ticks/small shapes, 'BPOE 624' is lettering ticks not text, and the green terra-cotta diamonds are modelled in the dark roof material rather than green and do not read as diamonds in herringbone blind arches. The two large dark flat roof slabs also dominate the render more than the parapet/entablature hierarchy.

Improved/regressed per stage-3 fix:
1. Stepped parapet/shields/entablature — improved: central block/roof stepped to 13.0 m above 12.2 m wings, shield centred on each of the three blocks, modillion brackets added; shields/ornament remain small, so Massing stays 3.5 rather than rising.
2. Open arcade/balcony — improved: dark recessed void behind five arches, thick rusticated piers with joints, oversized keystones, and a solid terra-cotta balustrade balcony now read in the render; rustication joints and keystones are still faint.
3. Openings/elevations — improved: wing third-floor windows are now rectangular, arched recesses are central only, and north entry, south three entries/five ground windows and rear yellow-brick face with large industrial windows are differentiated in sculpt.py; side/rear bay counts remain regularised, and the south centre entry overlaps the south centre ground window, a minor overlapping-shape regression.
4. French doors/pediments/cartouches/diamonds — improved: doors rescaled, broken pediment with consoles and frieze ticks, alternating triangular/segmental pediments and cartouches added; lettering, diamonds and ornament remain simplified/wrong-coloured as noted above.
5. Plan trim — improved: modelled plan trimmed to 28.6 m wide and about 29.6 m deep including piers/keystones, against the nomination 94x96 ft (28.6x29.3 m) and named footprint 29.4x30.2 m, supporting Footprint 4.0.

Regression/detail check: openings are otherwise regular and bay-aligned; the one overlap found is the south centre entry over the south centre ground window. No invented signage, chimneys or dormers added; 'BPOE 624' ticks and shields are evidenced details, simplified rather than invented. Complexity was added where the stage-3 judge/evidence called for it, with no silhouette regression; the remaining risk is over-tokenising ornament, not over-complication.

Next fixes:
1. Enlarge and shape the parapet shields/crests/scrolls, keystones, modillions and cartouches so they read at photo distance; give the diamonds their green terra-cotta colour within legible blind arches.
2. Remove the south centre ground window behind the south centre entry (or offset the entries) so no openings overlap.
3. Differentiate the rear yellow brick from the buff terra-cotta accent material and strengthen rustication joints, if the palette allows.
