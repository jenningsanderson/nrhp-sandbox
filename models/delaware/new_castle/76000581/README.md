---
nrhp_ref: '76000581'
name: Wilmington Amtrak Station
state: delaware
county: new_castle
city: Wilmington
address: Front and French Sts.
gers_id: da78cba9-bdbd-431f-b1db-4b3c79f87273
overture_version: 2
status: finished
lon: -75.55094231000001
lat: 39.737003959999996
eave_height_m: 11.0
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000581
anchor:
  lon: -75.55094231000001
  lat: 39.737003959999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000837baf6b45e352c0b35659805bde434048d62b7645e352c09ce678605bde4340bdcfa74448e352c0350c1f1153de434005ad1b4a48e352c0ff5481ff52de43404c112a8249e352c0376046674fde43402c9e7aa441e352c0e118b8f248de434086483c8f40e352c0a9dfe0664cde4340f89628313ee352c0dadf7e654ade4340767cc5643be352c0e7cafb9353de4340eda98bca3ce352c04c76c7bd54de4340932ddc033ee352c0c8354fbf55de4340349b6ca83de352c015713ac956de434004d2b47a3de352c003eca35357de43402e0c47463de352c0509d58f157de4340428fbd8344e352c0b8697ddb5dde434030d978b045e352c0e230e24c5dde4340faab110b46e352c02ab5cd435cde4340536a40ce45e352c0dd8d4f125cde4340b9043b5945e352c0bfbc5bb45bde4340837baf6b45e352c0b35659805bde4340
  bbox:
  - -75.5513616
  - 39.7366012
  - -75.5505001
  - 39.7372393
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000581 — Wilmington Amtrak Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Identity confidence: confident for station building — Overture name 'Wilmington Station', score 51.6, dist 9.3 m, area 3047.5 m2; complex flagged. Chosen GERS da78cba9-bdbd-431f-b1db-4b3c79f87273 v2,
score 51.6, dist 9.3 m, area 3047.5 m2,
Overture height None, name 'Wilmington Station', evidence ['dist 9.3m', "name-sim 0.84 'Wilmington Station'"].
NRHP point [-75.55140611899998, 39.73672157900006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.55094231000001, 39.737003959999996), unverified.

## Evidence

Text: "The main station building is about 160 by 200 feet overall"; "Because the tracks run through the building, the second and third floors are divided into two virtually separate buildings"; "The north building, facing Front Street, is three stories high with a hipped roof, bracketted cornice and dentils"; "The south building is similar, with a hipped roof. A dentil cornice occurs above the street floor, and a modillion cornice at the eave. Roman arches above the top story windows are connected by a belt course." Photos 1-4 viewed (general SW, south elevation, clock tower west face, SW detail).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices, porches,
   chimneys/dormers as documented; lettering not modelled.

Form modelled: North Front-St block + larger south block divided by dark track/platform slab, NW clock tower with disc clocks and pyramidal cap, east platform canopy slab within footprint, arched window rhythms, cornice bands/brackets. Office building (candidate 428c3a1f, 'Pennsylvania Railroad Office Building', score 34.7, 5.3 m, 931.7 m2, south of station) and elevated viaduct are contributing complex elements NOT modelled — flagged for separate treatment/index decision.

Heights: eave 11.0 m, total 18.5 m (see sculpt.py
SPEC note for derivation).

## Uncertainties / footprint problems

Footprint decomposition (north/south/track/east platform) inferred from outline + text; east extension may be platform canopy rather than enclosed building. Interior track void simplified to slab. Heights from photo proportions, no Overture height. Render checked; pale triangles in track gap are unwindowed inner walls in isometric renderer. Stage-3 re-saved after darkening track slab post-render (candidate = stage-3).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised (candidate re-copied to stage-3 where noted).

## Stage 5 fix (judge NJ12 HELD 2.5/3.5/3.0/3.5/3.0=3.10)
Largest discrepancy addressed: hip roofs lowered to low boxy forms barely rising behind the cornices (north ridge 14.2->11.9 m, south 14.6->12.1 m, eave 11.0 m; Photos 1-2/4); east platform extension changed from a solid canopy slab to two thin (0.16 m) open canopies flanking the track void on slender columns, within the footprint. Related: four invented roof chimneys/vents removed; documented round medallions added between the south top-story Roman arches with the belt course linking the arches (text); clock-tower cap changed from elongated pyramid to a low hip (top 18.0 m); regular arched openings added on the inner track/platform faces (were blank). Regression check: arched bay rhythms regular on all faces, silhouette now boxy blocks + tower, no unsupported roof furniture. Rendered and viewed: low roofs behind cornices, open east canopies, medallions/belt on south facade. rounds/stage-5.gltf = candidate.

## Judge reviews

# Judge — 76000581 Wilmington Amtrak Station (NJ12, separate critical judge)

Final scores: 2.5/3.5/3.0/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: Oversized steep hip roofs and solid east canopy slab dominate, where photos show boxy blocks with low roofs barely rising behind the cornices.
footprintProblem: merged

Identity confidence: confident for the station building (Overture name 'Wilmington Station', 9.3 m); the contributing Pennsylvania Railroad Office Building and viaduct are not modelled, so complex identity is incomplete.
Justification: Massing/roof 2.5 — north/south blocks split by the track void is the right idea, but 3.2–3.6 m hip rises read as big pyramids against Photos 1–2/4, the east platform extension is a solid low building-like slab, and inner track walls are blank. Openings/bays 3.5 — regular arched rhythms on north and south facades match text/photos; east/west ends sparse and inferred. Features 3.0 — clock tower with disc clocks, cornice bands/brackets present, but tower cap is flat/truncated-looking, medallions/belt-course arch linkage absent, and four roof chimneys/vents are invented. Materials/color 3.5 — brick/brownstone palette and dark roof in sculpt.py are right (renderer's beige is its untextured-wall default). Footprint fit 3.0 — station footprint rooted, but it merges platform/canopy area into the building decomposition and the office building is excluded.

## Re-judge NR13 (separate judge, stage-5 candidate = rounds/stage-5.gltf)
Re-judge scores: 3.5/4.0/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Footprint still merges platform/canopy area into the station decomposition (east canopies and north/south/track split inferred), and the contributing office building/viaduct remain unmodelled.
footprintProblem: merged

Identity confidence: confident for the station building (Overture name 'Wilmington Station', 9.3 m); complex identity incomplete by design/flagged, office building and viaduct not modelled.
Justification: Massing/roof 3.5 — stage-5 fix verified in render: hip roofs lowered to 11.9/12.1 m barely behind 11.0 m cornices, boxy north/south blocks split by track void as in Photos 1-2/4, solid east slab replaced by two thin open canopies on columns; clock tower remains an elongated slab with simplified low hip cap. Openings/bays 4.0 — regular arched rhythms on north/south facades and now on inner track/platform faces (no blank inner walls, no regression); east/west ends sparser/inferred. Features 3.5 — disc clocks, bracketted/modillion/dentil cornices, south medallions between Roman arches with belt course added; four invented roof chimneys/vents removed, no unsupported roof furniture in render. Materials/color 3.5 — palette in sculpt.py is brick wall [0.52,0.30,0.24] with brick texture, dark roof [0.25,0.27,0.30], dark accent; renderer's beige wall is its untextured default, not the palette. Footprint fit 3.0 — rooted in station footprint, but polygon merges platform/canopy area and decomposition is inferred. Regression check: bay regularity and silhouette improved, nothing previously credited was lost. Pass gate met exactly (mean 3.50, none <3, footprint 3.0).
