---
nrhp_ref: '93001187'
name: Casper Fire Department Station No. 1
state: wyoming
county: Natrona
city: Casper
address: 302 S. David St.
gers_id: d52c8e8e-cba4-44bd-b363-218e2338b24a
status: finished
held_reason: null
footprint_problem: too-big
lon: -106.3269218
lat: 42.8477838
eave_height_m: 8.3
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001187
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3269218
  lat: 42.8477838
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000090000005e4fcf16eb945ac0e08f91a2846c4540c98ff815eb945ac09ec8dd31866c45404b3acac1ec945ac05c076234866c4540ab590cc3ec945ac0ceaed6e4846c4540d3fdf73bef945ac021ad31e8846c45405c9ce73eef945ac088e06eff806c4540c4318111ea945ac0b8640bf7806c45403b93910eea945ac0b610e4a0846c45405e4fcf16eb945ac0e08f91a2846c4540
  bbox:
  - -106.3271027
  - 42.8476791
  - -106.3267822
  - 42.847847
publishable: true
---

# 93001187 - Casper Fire Department Station No. 1

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved unchanged in `rounds/`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and visually compared with nomination photos 1/3. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix awaiting re-judge**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos 1 (east front) and 3 (SE view) viewed. 1921 Late Gothic Revival fire station/municipal garage by Garbutt, Weidner and Sweeney; rectangular, two stories, 42x80 ft, sloped flat tar-and-gravel roof, red/darker face brick facade, lighter common brick sides, buff Denver terra cotta ornamenting three segmental-arch garage doors (granite bases), triple 6/6 steel upper windows with terra-cotta mullions, lettered frieze "Casper Fire Department Station 1", secondary cornice, cornice below crenelated parapet with terra-cotta coping and central 1921 shield, modern roof siren. South side: single door, three paired 6/6 upper windows, one smaller upper window, stepped parapet. Rear: added garage door, three 9/9 windows with jack arches, large industrial upper window plus two double-hung. Original one-story municipal garage attached to the north is no longer extant (furniture store on that area).

## Match decision / footprintProblem evidence

Match candidates: point-in-footprint 891ef7ab (1,580 m2, height 4.12 m) is the large modern block south/west and was rejected on size/form; named footprint d52c8e8e (v1, OSM, "Casper Fire Department Station Number 1", 375 m2, 3.1 m from NRHP point) was accepted — its main strip is 25.8x12.3 m, matching the documented 80x42 ft, facade east on S. David St. footprintProblem: `too-big` (single value) — the outline adds a north tab (8.4x5.3 m) beyond the documented rectangle, modelled as a low annex of undocumented height at stage 3; **removed at stage 5** (see below), so the shipped model is the documented rectangle only while the source outline remains too-big. Anchor is the ring vertex-mean, unverified.

## Stages

1 Massing: two-story main block at documented plan, sloped flat roof, east parapet, stepped south parapet, low north annex tab. 2 Openings/features: three arched garage doors, three triple upper windows, south door/paired windows, rear garage door/windows/industrial window, north windows, roof siren mast and horn housings. 3 Materials: buff terra-cotta frieze/cornices/coping, crenellations, 1921 shield panel (unlettered), granite door bases, concrete foundation band, brick texture.

## Palette / heights

Red/dark face brick (wall), buff terra cotta (trim), dark tar/gravel roof, dark accent. Heights estimated from photo proportions against the 42 ft facade: eave 8.3 m, parapet 9.3 m (crenellations/siren above).

## Gaps / unmodelled complex members

Frieze/shield lettering not modelled (incised ticks only, unlettered); north annex tab not modelled (undocumented, removed stage 5); former municipal garage not modelled (non-extant); north wall east portion left plain (no documented openings invented). Render wall colour reads pale in `render_fit.py` (texture-average artifact); glTF wall base colour is red brick.

## Stage 5 fix (judge 3.20 HELD)

North annex tab mass removed entirely — Section 7 says the original north municipal garage is non-extant and no dated evidence for the tab's height/form was found, so no annex mass is shipped; footprint_problem stays `too-big` for the source outline. Garage doors rebuilt layered on east and rear: buff arch surround and pilasters, white leaf (`door-white` material), two rows of six dark glazing panes, panel grooves/centre seam, grey granite pier bases/foundation (`granite` material, not near-black). Wall materials split by position in `sculpt.py:_finish()`: red/dark `face-brick` east facade, lighter `common-brick` sides/rear, buff terra-cotta trim; triple windows gained buff surrounds/sills. Crenellations densified (11 merlon positions, shield bay kept), frieze/shield given incised tick rhythm (still unlettered — not claimed as lettering), siren rebuilt as converging lattice mast with cross braces and twin horn frustums at photo-1 scale. Anchor unchanged: footprint ring vertex-mean, unverified. Render re-done (SE) and viewed against nomination photo 1.

## Judge reviews

# Independent judge — 93001187 Casper Fire Department Station No. 1 (stage 3)

Independent judge; I did not sculpt this model. Ship-everything applies: HELD below means below the pass bar and needing a fix round, not withheld.

## Evidence viewed

- Nomination Section 7 (cached `93001187.txt`, Section 7 pp. 1–2): 1921 Late Gothic Revival, rectangular two stories, 42×80 ft, sloped flat tar-and-gravel roof; red/darker face brick facade, lighter common brick sides/rear; buff Denver terra cotta; three segmental-arch garage doors with heavy terra-cotta surrounds on granite bases; lettered frieze "Casper Fire Department Station 1" with secondary cornice above; three triple 6/6 steel upper windows with substantial terra-cotta mullions; cornice below crenelated parapet with terra-cotta coping and central 1921 shield; modern roof siren; south side single door, three paired 6/6 upper windows, one smaller upper window, stepped parapet; rear added garage door, three 9/9 windows with jack arches, large industrial upper window plus two double-hung; original one-story municipal garage to the north no longer extant (furniture store on that area).
- Nomination photos viewed in cache: `93001187-ph-01.png` (east front: white garage doors with two rows of glazing under buff arches, triple windows in buff surrounds, lettered frieze, crenelated parapet, 1921 shield, siren behind) and `93001187-ph-03.png` (SE view: south side door near facade, paired upper windows, stepped parapet).
- Model: `render.png` (SE view), `README.md`, `sculpt.py` geometry, glTF materials (wall base colour red-brown [0.48,0.22,0.16], buff trim, dark roof/accent).
- Hash check: `candidate.gltf` sha256 `ce89bddba6d96f004a7287ffa0acd45dd51dc3c8a3cdf291ddec3f88f82745f0` == `rounds/stage-3.gltf` (identical). Verified.

## Identity / footprint check

Identity is sound: the accepted named Overture footprint `d52c8e8e-…` ("Casper Fire Department Station Number 1") main strip is 25.8×12.3 m ≈ documented 80×42 ft, facade east on S. David St., and the rejected point-in-footprint candidate was a 1,580 m² modern block. The modelled main block sits on that documented rectangle — placement of the historic block itself is not provisional. However the outline adds a north tab (≈8.4×5.3 m) beyond the documented rectangle, and the model invents it as a 3.6 m low annex of undocumented height/form. Section 7 says the original north garage is non-extant, so an undocumented annex mass attached to the north wall cannot be passed on appearance; it inflates the shipped silhouette by roughly a seventh of the main plan area. Anchor is the ring vertex-mean, unverified.

footprintProblem: too-big

## Scores

| Category | Score | Basis |
|---|---:|---|
| Massing | 4.0 | Correct two-story 42×80 ft block, sloped flat roof, east parapet, stepped south parapet; docked for invented north annex tab. |
| Openings | 3.0 | Counts/positions right (3 garage arches, 3 triple uppers, south door + 3 paired + 1 small, rear set), but garage doors are solid buff arch panels — the white doors with two glazing rows that dominate photo 1 are absent, and triple windows lack buff surrounds/mullion read. |
| Features | 3.0 | Frieze/cornices/coping/shield panel/granite bases present but frieze and shield unlettered, crenellations sparse (6 merlons) vs photo parapet rhythm, siren is crude black boxes on stilts vs lattice mast with twin horns. |
| Materials | 3.0 | glTF wall is red brick and trim buff (render reads pale — texture-average artifact, not scored as wall colour), but one wall material cannot express red face brick vs lighter common brick sides/rear; granite bases read near-black. |
| Footprint | 3.0 | Main block on documented rectangle within named footprint; too-big north tab modelled as annex, anchor unverified. |
| **Mean** | **3.20** | |

Verdict: HELD

Pass-bar assessment: pass requires mean ≥3.5, no category <3, footprint ≥3. Footprint meets 3.0 and no category is below 3, but mean 3.20 < 3.5, so it does not pass. The solid-buff garage doors alone keep Openings/Features at the floor; this is recognizably the station but not yet a 3.5-quality model.

## Largest remaining discrepancy

The east facade's three garage doors: in the photos they are white doors with a two-row glazed band set inside buff segmental arches with granite bases; in the model each opening is one solid buff arch panel, so the facade's dominant ground-floor read (white door / dark glazing / buff surround) is missing and the doors merge with the trim.

## Specific fixes

1. Rebuild garage doors as layered openings: buff arch surround/pilasters, inset white door leaf, two rows of dark glazing panes, granite base blocks in grey (not near-black accent). Same treatment, smaller, for the rear added garage door.
2. Remove or evidence the north annex tab: either drop the invented 3.6 m annex mass (ship the documented rectangle, footprintProblem stays too-big for the source outline) or document its actual height/form from a dated source; do not ship undocumented mass.
3. Split wall materials: red/dark face brick on east facade, lighter common brick on south/north/rear; add buff surrounds and mullions to the three triple windows.
4. Densify parapet crenellations to photo rhythm, letter or at least incise the frieze and 1921 shield, and rebuild the siren as a lattice mast with two horn cones at photo scale.
5. Verify the anchor against the footprint ring/sculpt origin before any publishable flip.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Ship-everything applies: HELD means below the pass bar, not withheld. Evidence: stage-3 judge above (nomination Section 7 + photos 1/3), stage-5 README fix note, `render.png` (SE view, viewed), glTF materials/bbox. Hash check: `candidate.gltf` sha256 `910df396604aa98d02c8907817b95f4a59965b67b681507c2acce107e63f0430` == `rounds/stage-5.gltf` (byte-identical). Verified.

Identity: sound and not provisional — named footprint `d52c8e8e-…` main strip 25.8×12.3 m ≈ documented 80×42 ft, east facade on S. David St.; the stage-5 model ships that documented rectangle only, the undocumented north annex tab having been removed (Section 7: original north municipal garage non-extant). The source outline still carries the tab, and the anchor remains the ring vertex-mean, unverified, with the model's local offset preserving its position in the outline.

footprintProblem: too-big

| Category | Score | Basis |
|---|---:|---|
| Massing | 4.0 | Documented two-story rectangle only, sloped flat roof, east crenelated parapet; annex tab gone (plan depth 17.9→12.8 m stage 3→5). Docked: south stepped parapet barely reads, siren horns oversized flat paddles. |
| Openings | 4.0 | Three garage doors now layered white leaves with two dark glazing rows inside buff segmental arches on grey granite bases — the photo-1 read is restored; triple uppers with buff surrounds, south door + 3 paired + 1 small all present. |
| Features | 3.5 | Denser crenellations (11 merlons), frieze/shield incised ticks, lattice siren mast with twin horns; frieze and 1921 shield still unlettered, shield reads as a dark block. |
| Materials | 4.0 | Split face-brick (east, [0.48,0.22,0.16]) vs lighter common-brick sides/rear ([0.62,0.38,0.28]), buff terra cotta, white doors, grey granite — matches Section 7 palette. |
| Footprint | 3.5 | Modelled block sits on the documented rectangle within the named footprint; source outline remains too-big (north tab) and anchor is unverified, so not higher. |
| **Mean** | **3.80** | |

Verdict: PASS

Pass-bar assessment: mean 3.80 ≥ 3.5, no category < 3, footprint 3.5 ≥ 3 — passes. Placement of the historic block is evidenced (named footprint, documented dimensions), not provisional; the too-big source outline is recorded, with no undocumented mass shipped.

## Largest remaining discrepancy

The unlettered frieze and 1921 shield: Section 7/photos give a lettered "Casper Fire Department Station 1" frieze and central dated shield, while the model has incised ticks and a dark shield block — the facade's identifying inscription is absent, and the siren horns read as flat black paddles rather than horn cones.

Regression check (stage 3 → 5): no regression found. Annex removal shrank plan depth 17.9→12.8 m with the main block, openings counts, parapet and siren position retained; garage-door layering, material split and crenellation density are additive. Stage-3 fixes 1–4 are substantially addressed; fix 5 (anchor verification) remains open and is reflected in the footprint score.
