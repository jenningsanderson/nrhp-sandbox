---
nrhp_ref: '77000010'
name: Narragansett Baptist Church
state: rhode-island
county: Washington
city: Narragansett
address: S. Ferry Rd.
gers_id: 0375a530-5322-4789-9010-6ce6c68e096c
overture_version: 4
status: finished
lon: -71.4255085125
lat: 41.49265895
eave_height_m: 4.2
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000010
sculpt: sculpt.py
anchor:
  lon: -71.4255085125
  lat: 41.49265895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000053d4f4343bdb51c0222f10a90ebf444077ad73c23adb51c0f9af62a70ebf4440065152bb3adb51c0fcea60b312bf44405849754b3cdb51c00e2840b912bf4440c9a596523cdb51c00aed41ad0ebf444005c1e3db3bdb51c0e16d94ab0ebf44402f4091dd3bdb51c0aca289c10dbf4440b2f336363bdb51c0ed6305bf0dbf444053d4f4343bdb51c0222f10a90ebf4440
  bbox:
  - -71.4255568
  - 41.492607
  - -71.4254597
  - 41.4927589
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 4.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000010 — Narragansett Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-77000010.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1850-51 Thomas A. Tefft Lombard Romanesque: one-storey gable-roofed frame church approx. 24x44 ft, projecting central steeple at front (south) end approx. 70 ft tall, whitewashed fieldstone foundation.
- Hexagonal-patterned wood shingles painted white; openings covered by dark-green flush-board panels (c.1938). Four tall arched windows each side, two shorter arched windows on front flanking steeple.
- Steeple: small arched window each side + arched single-leaf door at first level, paired arched windows front/sides at second, smaller belfry with paired arched openings on four sides over a sloping pent transition, broach spire with four arched dormers. Corbelled sills, eaves brackets, corbel-table gable cornices, chamfered front tower corners (photo 1, facing northwest).

## Match decision

Chosen candidate 0 (0375a530) score 37.8 dist 2.2m area 117.4m2, Overture name 'South Ferry Church': named identity, plan 8.0x13.7m main + 3.3x3.1m south tower matches documented 24x44ft + projecting steeple. Rejected NOAA centre 163m and smaller neighbours.
Chosen GERS 0375a530-5322-4789-9010-6ce6c68e096c (Overture 2026-12-16.0 version 4, area 117.4m2).
Anchor = footprint ring vertex-mean (-71.4255085125, 41.49265895), never the NRHP point [-71.42554207799998, 41.492778507000025].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.2m /
   total 21.3m from documented storeys/form and photos
   (Overture height: 2.646019220352173).
Gaps/inference: Spire dormers modelled front/rear only as small gabled boxes; corbel tables are bands/brackets, not individual corbels. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

## Judge reviews

# JUDGE — 77000010 Narragansett Baptist Church

Final scores: 4.5/3.5/4/3/4.5 = 3.9
Verdict: PASS
Largest discrepancy: Walls and spire render tan/dark-grey instead of the documented white hexagonal shingles, and one side window is shrunk and sunk.
footprintProblem: none

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-77000010.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 4.5: one-storey gable nave with projecting central front steeple at documented ~70 ft (21.3 m total) reads correctly against photo 1; nave/steeple proportions are right.
- Openings 3.5: tall arched side windows, front flanking window, arched door and paired belfry openings are present, but on the rendered side the third of the four tall arched windows is small and low, and the steeple second level shows single rather than clearly paired arched windows front/sides as Section 7 states.
- Features 4: smaller belfry over a sloping pent transition, broach spire with arched dormer, corbel/bracket bands and chamfered tower corners are all attempted; the pent slab is too flat and wide and corbel tables are bands only.
- Materials 3: dark-green flush-board opening panels are correct, but walls are tan and roof/spire dark grey where Section 7 and photos show white-painted hexagonal wood shingles and a light spire; foundation is dark, not whitewashed fieldstone.
- Footprint 4.5: named 'South Ferry Church' match, 8.0x13.7 m main block plus 3.3x3.1 m south tower matching documented 24x44 ft plus projecting steeple; identity is not provisional.

## Regression / detail pass

No over-complication; silhouette is right. Detail error is simplification, not invention: spire dormers modelled front/rear only versus four documented, and regular arched side windows made irregular by the one shrunk/sunk window.

## Concrete fixes

1. Recolour walls/spire to white/very light shingle and lighten the foundation to whitewashed fieldstone; keep dark-green panels.
2. Restore four equal tall arched windows per side at one sill/head height.
3. Make steeple second-level and belfry openings clearly paired on front and both sides; add the two missing side spire dormers.
4. Narrow/steepen the pent transition between tower base and belfry.
