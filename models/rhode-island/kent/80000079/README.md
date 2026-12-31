---
nrhp_ref: '80000079'
name: Warwick City Hall
state: rhode-island
county: Kent
city: Warwick
address: 3275 Post Rd.
gers_id: cbf4097a-2dfb-45d1-b704-a382fb830ba3
overture_version: 2
status: held
lon: -71.4586225
lat: 41.699371825
eave_height_m: 12.6
total_height_m: 27.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000079
sculpt: sculpt.py
anchor:
  lon: -71.4586225
  lat: 41.699371825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006c1a25f95bdd51c02b1b310e89d9444042284a9d5bdd51c0fdfe284586d94440b93e07f15cdd51c08c2fdae385d944405a982abd5bdd51c0c0d7c68e7cd944407ada86f656dd51c0c6a86bed7dd94440d980632a58dd51c091007f4287d9444014820b6858dd51c05c49e13087d944403e74e6c358dd51c08a65e9f989d944406c1a25f95bdd51c02b1b310e89d94440
  bbox:
  - -71.4587977
  - 41.6991137
  - -71.4584328
  - 41.6995232
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: too-big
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
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000079 — Warwick City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-80000079.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Warwick Civic Center Historic District (4 buildings); modelled building is Warwick City Hall 1893-94, Colonial Revival, three storeys + high basement, cubical, projecting front end bays flanking six-storey square clock tower centre of facade (photo 1 centre, armory right).
- Tetrastyle Ionic portico, colossal columns on brick pedestals, broad steps, inscription frieze (lettering not modelled), overscaled doorway with sidelights/elliptical fanlight; classical dentil cornice, shallow mansard main roof + hip over projecting bays, five chimneys with dormer-like backs.
- Brick walls, granite sills/lintels/quoins/beltcourse; front bays paired windows each floor grouped in terra-cotta architrave; tower clock faces each side, balustrade with urns, octagonal belfry (8 Tuscan columns, Palladian arches), ribbed ogee octagonal dome + weathervane; west side 7 bays/east 6, large two-storey arched windows rear bays; 1930s one-storey vault block rear.

## Match decision

REASSIGNED to candidate 2 (cbf4097a) name-sim 1.00 'Warwick City Hall' dist 23.0m area 940.6m2 h11.27m. Rejected candidate 0 point-in-footprint Apponaug Branch Library and candidate 1 Warwick Center for the Arts (other district buildings; district point falls in library). Rejected Annex north. District complex: only City Hall modelled, other contributing buildings flagged not modelled.
Chosen GERS cbf4097a-2dfb-45d1-b704-a382fb830ba3 (Overture version 2, area 940.6m2).
Anchor = footprint ring vertex-mean (-71.4586225, 41.699371825), never the NRHP
point (-71.45816658799998, 41.69923242700003). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 12.6m /
   total 27.0m from documented storeys/form and photos
   (Overture height: 11.271611213684082).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 3.00; largest first: replaced single tall side arches with floored
paired bays (7 west / 6 east, three floors, regular rhythm) and modelled the
shallow mansard as a steep lower tier plus shallow upper hip. Removed the
front attic row, reduced portico to tetrastyle (4 columns/pedestals), opened
the belfry (8 columns around a smaller core, arches on four faces), lowered
granite band to basement + beltcourse, added rear clock face and chimney
dormer backs. Regression: bbox unchanged vs stage 3, paired windows regular,
dome/weathervane silhouette retained. `rounds/stage-5.gltf` = candidate,
verified with `~/.local/bin/uv run python sculpt.py`; re-rendered
`judge-render.png`. Awaiting independent re-judge; no new score claimed,
front matter unchanged.

## Judge reviews

# Judge review — 80000079 Warwick City Hall

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3/2.5/3/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Side elevations use single tall arched windows (5.0-11.2 m) instead of floored paired bays, and shallow mansard main roof is modelled as a hip
footprintProblem: merged

## Per-category justification

- Massing/roof 3/5: Cubical 3-storey + basement block, projecting front end bays, six-storey central clock tower, rear 1-storey vault block - overall massing matches photo 1. Deductions: main roof hip not shallow mansard; tower belfry is solid octagonal cylinder, dome double cone; main block depth 32.1 m reads warehouse-like in render.
- Openings/bays 2.5/5: Front end bays paired windows/floor present but with extra attic row (11.35-12.15 m); tower door/fanlight/clock discs (front + both sides). Deductions: side walls 6 tall arches + basement windows instead of 7-bay west/6-bay east floored rhythm; rear only 6 windows, large 2-storey arched rear bays not distinguished; clock rear face missing.
- Features 3/5: Portico with columns/steps/frieze slab, balustrade + urn cylinders, octagonal belfry/dome/weathervane spike, 5 chimneys, quoin corner boxes present. Deductions: portico has 5 columns, documented tetrastyle (4); belfry solid not 8 Tuscan columns/Palladian arches; chimney dormer-like backs absent; inscription frieze plain (acceptable).
- Materials/color 3/5: Brick wall texture (0.45,0.24,0.19) correct (render beige is texture artefact), granite accent/trim, dark roof. Deduction: granite basement band rises to 3.9 m, too high/uniform vs high basement + beltcourse; portico pedestals brick texture ok.
- Footprint fit 3.5/5: Main+vault rectangles fill footprint (u -13.8..10.9, v -26.5..15.2); portico/steps project ~3.5 m beyond front footprint as documented. Rear vault merged in footprint; other 3 district buildings correctly not modelled.

## Identity assessment

Identity confident: exact Overture name 'Warwick City Hall', reassigned from library/arts centre candidates that are other district buildings. District scope flagged - City Hall only, not wrong identity.

## Regression/detail check

No window irregularity regression on front (paired rhythm regular); side tall arches are simplification, not over-complication. Silhouette: dome/weathervane correct, no spire/statue confusion; clock discs on 3 faces only.

## Concrete fix instructions (fix round)

1. Replace side tall arches with floored paired bays (7 west/6 east); remove front attic row or document it.
2. Model shallow mansard main roof; open belfry with 8 columns/arches; reduce portico to 4 columns.
3. Lower granite band to basement/beltcourse; add rear clock face and chimney dormer backs.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Rear elevation is still a single row of tall windows
(5.0-10.5 m) instead of floored bays, and the belfry retains a solid core
behind its 8 columns
footprintProblem: merged

- Massing/roof 3.5/5: Cubical 3-storey + basement block, projecting front end
  bays, six-storey clock tower, rear vault block, and shallow mansard now
  modelled as steep lower tier + shallow upper hip. Depth still reads long.
- Openings/bays 3.5/5: Side tall arches replaced by floored paired bays
  (7 west / 6 east, three floors, regular rhythm); front attic row removed;
  clock discs on all four faces. Rear row is the deduction.
- Features 3.5/5: Tetrastyle portico (4 columns/pedestals), frieze slab,
  balustrade + urns, open belfry with 8 columns and arches, dome/weathervane,
  chimney dormer backs, quoins. Belfry core/dome still coarse.
- Materials/color 3.5/5: Brick wall texture (0.45,0.24,0.19), granite accent
  lowered to basement + beltcourse, dark roof. Inscription frieze plain.
- Footprint fit 3.5/5: Main/vault rectangles inside footprint; portico/steps
  project beyond the front as documented. District scope (City Hall only,
  rear vault merged) remains flagged, identity confident.
- Regression/detail: Bbox unchanged vs stage-3; paired windows regular on
  front and both sides, dome/weathervane silhouette retained, no window
  irregularity or invented detail introduced.
