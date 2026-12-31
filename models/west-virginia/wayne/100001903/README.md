---
nrhp_ref: '100001903'
name: Fort Gay High School
state: west-virginia
county: wayne
city: Fort Gay
address: 675 Court St.
gers_id: 6b325ef3-36c2-482d-855e-63fd8830a7c3
overture_version: 2
status: finished
held_reason: null
lon: -82.59370762352943
lat: 38.11673698235295
eave_height_m: 9.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001903
anchor:
  lon: -82.59370762352943
  lat: 38.11673698235295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000dfc5fb71fba554c0b94ac164f40e4340d1c6b6b1fea554c0c2cc2d63f90e4340830fcaa0ffa554c0528d4de1f70e43406627cd30ffa554c022235635f70e43406446d33403a654c079dd6cbdf00e4340fe94cf9703a654c0b4514255f10e4340aa3418d904a654c091538550ef0e4340765bd88901a654c0175eee38ea0e434018fa168c00a654c03ad274d1eb0e4340291d514601a654c051cc8b5dec0e434012b00c6000a654c0398485eeed0e4340e97e4e41fea554c0edc49bebea0e4340bb90589cfba554c0f1b7e287ef0e434043572250fda554c00103f7f2f10e4340a8da13c9fca554c0cb8dd8ddf20e4340fc654172fca554c0ad1809c8f20e4340dfc5fb71fba554c0b94ac164f40e4340
  bbox:
  - -82.5940459
  - 38.1165229
  - -82.593472
  - 38.1169857
publishable: true
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001903 — Fort Gay High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate).
Stage-5 fix round (judge HELD 3.40, rejudge pending, verdict unchanged): suppressed central bays i=4/i=11 falling inside the two portal volumes; facade windows widened to 1.55 m with two explicit mullions at the thirds (three-part steel sash, all elevations); demilune rebuilt as true half-disc transom over double-leaf doors; roof slabs thinned/inset behind a raised brick parapet with stone coping and lightened to pale membrane; addition front step verified against footprint outline (v=16.4/17.1 vs central 13.8) and embedded front photo fg3-45, addition windows changed to small grid sash per photo; pilasters widened/skipped inside portals, obelisks tapered.

## Evidence

1931 Beaux-Arts (Levi Johnson Dean), blonde brick, two stories, 24 bays wide incl. 4-bay 1953/1957 side additions flanking original block, flat roof with parapet, two large stone-carved arched entrance portals equidistant on symmetrical facade with dentil cornice, stone obelisks on plinths, Palladian demilune transoms over double-leaf doors, obelisk pilasters dividing three-part steel-sash windows, brick banding; auditorium/gymnasium to rear of first floor. Nomination Text PDF read (Section 7); Photos PDF is 1965-byte not-digitized placeholder, but exterior photos embedded in Text PDF viewed (blonde brick, pilasters, tall steel sash, flat parapet, rear gym wing with tall blind panels).

## Match decision

Top candidate score 90.0, point-in-footprint, 1261.9 m2, margin ~76 over next (14.1); address 675 Court St. and large institutional footprint with rear gym wing converge. Accepted, high confidence.
Anchor = footprint ring vertex-mean (-82.59370762352943, 38.11673698235295),
never the NRHP point [-82.59372429599995, 38.11675144700007]. Footprint 1261.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / secondary evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.2 m, total 9.6 m. Eave 9.2 m / total 9.6 m (parapet/portals) from two tall classroom stories + photo proportion; Overture height 4.31 m not used (implausibly low for 2-story school).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 100001903 Fort Gay High School

Independent judge (did not sculpt). Evidence: nomination Text Section 7 in cache-wv1 (1931 Beaux-Arts, blonde brick, two stories, 24 bays incl. 4-bay 1953/1957 additions, flat parapet roof, two equidistant stone arched portals, obelisks/plinths, demilune transoms, obelisk pilasters dividing three-part steel sash, rear auditorium/gymnasium); Photos PDF not-digitized, exterior photos embedded in Text; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-storey flat-parapet block, flanking additions and lower rear gym wing present; dark roof slabs read as one heavy near-pitched plane in render and addition front steps are unverified against photos. |
| Openings/bays | 3.0 | 16+4+4=24-bay rhythm and tall sash both floors correct, but central bay windows run behind/through both entrance portals, three-part steel sash is a single dark slot, demilune is a disc approximation. |
| Features | 3.5 | Portals, obelisks on plinths, pilasters, dentil brackets, parapet/banding present; portal carving/entablature detail token, obelisks plain boxes. |
| Materials/color | 3.5 | Blonde brick palette correct; stone trim barely distinct from brick, roof too dark/heavy for flat parapet roof. |
| Footprint fit | 3.5 | Score-90 point-in-footprint, 1261.9 m2, rear gym wing converges; rectangular volumes approximate the irregular outline rather than tracing it. |

Final scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Front-facade openings double up at the two portals and lose the documented three-part steel-sash division, so the symmetrical Beaux-Arts facade does not read cleanly.

Specific fix instructions:
- Suppress/shift central bay windows that fall inside the two portal volumes; keep portals equidistant and symmetrical about the facade centre.
- Widen facade windows or add two vertical mullions per bay to read as three-part steel sash; replace demilune disc with a half-disc transom over double-leaf doors.
- Lighten/thin flat roof slabs and raise parapet read; verify 1953/1957 addition front step against embedded photos before keeping it.
- Regression/detail pass: bay rhythm regular, no irregular-window regression; silhouette flat parapet correct, no spire/statue-type error. No prior judged round.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (flat parapet raised, slabs thinned/inset, addition step verified vs fg3-45/footprint); Openings/bays 3.5 (i=4/i=11 suppressed inside portals, 1.55 m three-part sash with mullions, addition grid sash); Features 3.5 (tapered obelisks, pilasters skipped in portals, half-disc demilune over double doors); Materials/color 3.5 (blonde brick, paler membrane roof, stone still low-contrast); Footprint fit 3.5 (score-90 point-in-footprint, rear gym converges, rectangular approx.). Regression: bay rhythm regular, flat-parapet silhouette, no spire/statue error.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Roof slabs still read as a heavy grey plane in the render and stone trim/portal carving remain token against the blonde brick, though portal-bay suppression, three-part mullions and half-disc demilunes fix the prior facade doubling.
footprintProblem: none
