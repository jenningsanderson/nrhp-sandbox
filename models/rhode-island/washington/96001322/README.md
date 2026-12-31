---
nrhp_ref: '96001322'
name: Westerly Armory
state: rhode-island
county: Washington
city: Westerly
address: Railroad Ave., W of downtown Westerly
gers_id: 7b890822-613f-428c-ada3-08269da2fa4e
overture_version: 3
status: finished
lon: -71.827158
lat: 41.3820387
eave_height_m: 9.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001322
sculpt: sculpt.py
anchor:
  lon: -71.827158
  lat: 41.3820387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000002aef99dbf3f451c02b4b19dde6b044407dbfe2baf3f451c061dadc3de5b04440899bae82f3f451c05bd5ed47e5b04440366f415bf3f451c0440f2153e3b044404fd1ec15f1f451c0325c78b9e3b0444085436ff1f0f451c0c8c562e5e1b04440aa567089edf451c02db9e57ee2b0444098199183edf451c0c21c9837e2b044403f5efef9ecf451c09ed0eb4fe2b0444081368309edf451c0276c3f19e3b04440f8dcae3cedf451c0c1300510e3b04440ce2c53ddedf451c094ef6316ebb0444021e692aaedf451c0646bc71eebb04440f77deebaedf451c0e7012cf2ebb044401b99ec44eef451c00a4ed8d9ebb04440687b4f40eef451c099ac9b9cebb044407808e3a7f1f451c034b91803ebb0444084fbb781f1f451c0d62ce11ae9b044406b990cc7f3f451c0e8df89b4e8b044406c6bfaa2f3f451c025462ae7e6b044402aef99dbf3f451c02b4b19dde6b04440
  bbox:
  - -71.8273839
  - 41.3818938
  - -71.8269639
  - 41.3822005
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: bbba6410-f327-4d28-9498-0ad0f06d0ea7
  judge_agent: d04d2671-5bd4-4207-b18d-ebf1b272e6e4
  fix_agent: c2c7de60-b717-4aa3-ad0f-1354435412fc
  rejudge_agent: d0eae18d-b450-4280-bdd5-ecb1643dbe77
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001322 — Westerly Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Westerly Armory 1901-02 Romanesque brick: front office block 2 stories 3 bays high pink-granite ashlar basement battered, projecting 3-stage square center tower, central entrance massive round arch granite voussoirs, facade windows sets of three deeply recessed flat-head granite first floor, round-head arches short columns second/tower third, polygonal turrets arrow slits upper front corners corbelled, plain copper gravelstop cornice (battlement lost), drill shed behind single-level hip slate roof red brick piers bands of three high rectangular windows granite lintels/sills, 1-2 small hip dormers each roof face. Oriented NW-SE diagonal. Photo1 interior stair (exterior from text).

## Match decision

Chosen 7b890822 v3 score115 point-in-footprint name-sim 1.00 Westerly Armory area811.6m2. Identity confident but held per batch publishable false.
Chosen GERS 7b890822-613f-428c-ada3-08269da2fa4e (Overture version 3).
Anchor = footprint ring vertex-mean (-71.82715803, 41.38203866), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Office eave 9.2m/tower top 13.5m from 2-story+basement+tower text; Overture h6.4 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (2026-12-31, judge fixes applied; still held)

Explicit red-brick wall, pink-granite trim/basement, slate roof, dark
bronze glazing/copper base colours verified in glTF; walls panelized,
openings proud and enlarged. Invented office hip roof, tower pyramid and
turret cones removed: flat caps with plain copper gravelstop cornice bands
per text; turrets keep corbel drums, flat caps, two arrow slits. Facade
triples (flat-head granite first floor, round-arch second/tower third with
short columns), massive entrance arch, battered pink-granite basement full
height, drill-shed triple bands with brick piers/granite sills and hip
dormers two per E/W/S roof face. Facade-facing render.png (exterior from
text; photo 1 is interior stair). Footprint/GERS/anchor unchanged. Held,
publishable false, no score.

## Judge reviews

# Judge — 96001322 Westerly Armory

Final scores: 3.5/3/3/2/4 = 3.1
Verdict: HELD
Largest discrepancy: The red-brick Romanesque identity is lost — walls render beige and the office block/tower gain invented hip and pyramid roofs not described in the nomination.
footprintProblem: none

## Justification
- Massing (3.5): Section 7: front office block "two stories high and three bays wide" on high battered pink-granite ashlar basement, projecting 3-stage square centre tower, polygonal corner turrets, drill shed behind as "single level, hip-roofed block". Two-block + tower + turrets + hip drill shed massing is recognisable and diagonal plan retained, but office hip roof and tower pyramid cap are invented (text: cornice "now marked only with a plain copper gravelstop", battlement lost) and facade is turned away in render.
- Openings (3): Facade triple windows, flat-head granite first floor, round-head arches with short columns second/tower third, massive round-arch entrance, drill-shed bands of three high windows. Bands of three are present on drill shed but small/clipped; facade triples, arches and entrance cannot be verified in the render.
- Features (3): Turrets with arrow slits on corbels, granite voussoirs, brick piers, hip dormers each roof face. Turrets/dormers/piers are present as tokens; arrow slits, corbels, voussoirs and column-separated arches are not legible, turret cone caps are conjectural.
- Materials (2): Red brick walls, pink granite basement, slate drill-shed roof. Render walls are uniform beige (wall material has no base colour in candidate.gltf), pink granite is only a thin band, slate is generic dark blue-grey — defining materials fail.
- Footprint (4): README identity name-exact, point-in-footprint, 811.6 m2; plan proportions/diagonal orientation converge. Held only by score bar, not identity; footprintProblem none.

## Regression / detail pass
Invented hip/pyramid/cone caps over-complicate the silhouette and contradict the plain gravelstop cornice; regular triple-window rhythm is miniaturised/clipped on the drill shed. No spire/statue error, but tower cap is a similar invented silhouette detail.

## Concrete fixes
1. Give walls explicit red-brick colour/texture, pink-granite battered basement full height, granite trim and slate roof; verify in glTF materials, not just sculpt constants.
2. Remove/replace invented office hip roof, tower pyramid and turret cones with documented plain copper gravelstop cornice / flat or evidence-based caps, or cite photo evidence for caps.
3. Enlarge and offset drill-shed triple windows (fix clipping), strengthen brick piers, and model facade triples: flat-head first floor, round-arch second/tower with short columns, massive entrance arch with voussoirs.
4. Arrow slits + corbels on polygonal turrets; hip dormers 1-2 per drill-shed roof face at readable scale.
5. Facade-facing render (Railroad Ave elevation) for re-judging — exterior judged from text only, photo 1 is interior stair.

## Independent re-judge — stage-5
Re-judge scores: 4/4/3.5/4/4 = 3.9
Verdict: PASS
Largest discrepancy: The drill-shed hip dormers read as small capped chimneys on the slate roof rather than as dormers, and the tower's three stages are not strongly differentiated.
footprintProblem: none
Justification: Massing 4 — judged from Section 7 text (photo 1 is the interior stair): 2-story 3-bay front office block on a high battered basement, projecting square centre tower, polygonal corner turrets and single-level hip-roofed drill shed behind all read in the facade render, and the invented office hip/tower pyramid/turret cones of stage 3 are removed in favour of flat caps with copper gravelstop cornice bands. Openings 4 — facade triples (flat-head granite first floor, round-arch second/tower with short columns), massive round-arch entrance and enlarged drill-shed triple bands with brick piers are legible with no bowtie clipping. Features 3.5 — turrets with corbel drums, flat caps and arrow slits, granite voussoir/trim bands and hip dormers are present; arrow slits and column detail are small and dormers are chimney-like at this scale. Materials 4 — explicit glTF base colours verified (red-brick wall 0.58/0.27/0.20, pink-granite trim/basement, slate roof, dark accent), restoring the Romanesque brick/pink-granite identity lost in stage-3 beige. Footprint 4 — name-exact, point-in-footprint, 811.6 m2 diagonal plan unchanged and convergent; footprintProblem none. No regression or over-complication beyond dormer caps; candidate hash-matches rounds/stage-5.gltf.
