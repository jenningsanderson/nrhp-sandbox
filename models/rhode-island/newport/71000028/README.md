---
nrhp_ref: '71000028'
name: Whitehorne, Samuel, House
state: rhode-island
county: Newport
city: Newport
address: 414 Thames St.
gers_id: c5e81ae6-3c1b-4f88-9455-8867f191dd0b
overture_version: 2
status: finished
lon: -71.3142976
lat: 41.4820126
eave_height_m: 10.4
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000028
sculpt: sculpt.py
anchor:
  lon: -71.3142976
  lat: 41.4820126
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002779bf1b1cd451c0bbf9fce6b4bd4440f0879fff1ed451c0aa60f998b4bd4440e4219dcb1ed451c0cf488446b0bd44401b13bde71bd451c0e1e18794b0bd44402779bf1b1cd451c0bbf9fce6b4bd4440
  bbox:
  - -71.314392
  - 41.481942
  - -71.3142032
  - 41.4820832
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000028 — Whitehorne, Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `c33afaf9b7fd17c0d5801888a010121d0cc7cbef188ddf6a285c82a519774aaf`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'large brick mansion of 1810-1811... house is 46 feet square, three storeys high above a stone foundation; it has a low-pitched hip roof surmounted by a plain, handsome mid-XIX-Century cupola'; clean brick walls, no belt courses/pilasters, openings capped by simple brick arches; 'fanlight and sidelights of the main doorway, round-headed windows at second-floor front and rear and a bull's-eye one in the centre of the third-floor front'; modillion cornice; 'formal, symmetrical five-bay facade'; corner site close to sidewalks, faced waterfront across Thames Street. Photo 1 detail west entrance: fanlight, sidelights, stone steps, round-headed window above door.

## Match decision

Chosen c5e81ae6 v2 score 90.0 point-in-footprint, area 212.8m2 (46ft sq = 197m2, close). Identity confident.
Chosen GERS c5e81ae6-3c1b-4f88-9455-8867f191dd0b (Overture version 2).
Anchor = footprint ring vertex-mean (-71.31429760, 41.48201260), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Three storeys eave 10.4m, low hip to 12.6m, cupola to 15m; 46ft-square plan per text vs 15.7x15.6m footprint.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Judge reviews

# Judge — 71000028 Whitehorne, Samuel, House

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(71000028-facade.png, 71000028-opp.png), not sculptor render.png.

Final scores: massing 4.0, openings 4.0, features 3.5, materials 3.5, footprint 4.0, mean 3.80
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Cupola is oversized/blocky with a hip cap rather than the plain handsome mid-19th-c. cupola; otherwise close.
footprintProblem: none

## Identity / footprint
Identity confident: point-in score 90, footprint area 212.8 m2 vs documented 46 ft square = 197 m2, 414 Thames St. No footprint problem.

## Assessment
- Massing: 3 storeys, near-square plan (bbox 16.4x15.7 m), low-pitch hip roof — matches text/photo; height 15.1 m.
- Openings: symmetrical 5-bay front, round-headed 2nd-floor front windows, bull's-eye centre 3rd floor, fanlight+sidelights door — all present and regular.
- Features: modillion cornice as dentil band, stone steps, simple brick arches; cupola windows arched, chimneys plausible but not documented in excerpt.
- Materials: clean red brick, light trim, dark slate hip plausible; explicit colours, no blank material; 30 degenerate tris.
- Footprint: none, fp 4.

## Fix list
1. Slim/refine cupola to photo proportions; verify chimneys against photos or remove.
2. Remove degenerate tris.
