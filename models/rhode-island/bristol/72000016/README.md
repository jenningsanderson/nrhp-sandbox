---
nrhp_ref: '72000016'
name: Longfield
state: rhode-island
county: Bristol
city: Bristol
address: 1200 Hope St.
gers_id: 25a321b6-6d45-46d6-92ae-3fc60712cc2c
overture_version: 1
status: finished
lon: -71.27898462499999
lat: 41.69708575
eave_height_m: 6.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000016
sculpt: sculpt.py
anchor:
  lon: -71.27898462499999
  lat: 41.69708575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008448861cdbd151c0223317b83cd94440001c7bf6dcd151c0823b50a73cd944408fa850dddcd151c0ead0e97937d9444090f63fc0dad151c08ac8b08a37d9444078b471c4dad151c0f54a598638d9444002b859bcd8d151c066be839f38d94440bbf1eec8d8d151c0e7340bb43bd944409c8a5418dbd151c076c1e09a3bd944408448861cdbd151c0223317b83cd94440
  bbox:
  - -71.2791115
  - 41.6970055
  - -71.2788535
  - 41.6971655
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 13ca682f-2f7f-499a-9dd0-4a0ed951681c
  judge_agent: 78e283ea-5b69-4154-a0d5-c243c948fae3
  fix_agent: 103dad3d-b0a3-4285-8cda-c29fdcf95a25
  rejudge_agent: fd7ab70b-7c42-40c8-bd78-ea248aa1648b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000016 — Longfield

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- 1848-50 wooden Gothic Revival (attrib. Russell Warren), faces west; front portion 44ft4in across by 25ft6in deep excluding porch, 26x38ft rear wing giving T plan, later low laundry/garage at rear.
- Two stories, crossed-gable roof of four gables plus fifth full-gable dormer south in rear wing; four chimneys, three internal, front pair with clusters of four pots.
- Symmetrical three-bay front, single-story Gothic porch across entire width with octagonal posts/caps, bracing, roof railing and octagonal pinnacles on raised centre pavilion; full gable over central entrance, sidelights and three-section transom.
- Narrow clapboards, wooden labels over doors/windows, long first-floor casements with transoms, second-floor double-hung, paired pointed Gothic windows over entrance, six attic windows (front and western south gable lancets). South porch similar, north porch simpler later. Photo p.1 from northwest pre-1907: steep crossed gables, bargeboard, finials, porch.

## Match decision

Chosen 25a321b6 score 36.4 dist 3.6m area 287.6m2, T-shaped outline (west front block + east rear wing) matching Section 7 plan; all other candidates score 0 at 79-192m, rejected as neighbours/outbuildings. Identity confident. Anchor = footprint ring vertex-mean (-71.27898462499999, 41.69708575),
never the NRHP point (-71.27915515199999, 41.69716170100003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m (two stories), front ridge 10.2m, finials 11.0m from steep Gothic roof in photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is not modelled.

## Stage-5 fix round (judge HELD, 3.00)

Addressed largest discrepancy first: model was far larger than documented
dimensions. GERS/footprint/anchor unchanged; T-plan shrunk inside the
footprint to documented size — front block 13.5x7.8 m (44'4"x25'6" excl.
porch, front face rooted at footprint west edge), rear wing 7.9x11.6 m
(26x38 ft) — and the footprint excess at the east end is now modelled as
the later low laundry/garage ell the text describes, explaining the merged
outline. Front porch given a pitched shingled roof with raised centre
pavilion, octagonal posts/caps, bracing, roof railing and pavilion
pinnacles; south porch (octagonal posts, Gothic rail, door) and a simpler
later north porch added. Long first-floor casements with transoms and
wooden labels, sidelights + three-section transom at the door, paired
Gothic windows over entrance, attic lancets only at front and western south
gable (plain elsewhere, per text), stepped cut-out bargeboard trim on
entrance/end gables, chimney pots only on the front pair (rear pair plain
brick Gothic). Regression check vs stage-3: symmetrical regular bays kept,
finials remain finials (no spires/statues), fifth south full-gable dormer
kept as documented. Unimplemented: none of the judge's concrete items;
porch/laundry-garage exact extents remain inference from footprint excess.
Verified `uv run python sculpt.py` exit 0, `rounds/stage-5.gltf` =
candidate, rendered and compared with stage-3 and nomination photo p.1.
Front-matter quality/status untouched.

## Judge reviews

# Judge — 72000016 Longfield (independent, did not sculpt)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Model is far larger than documented dimensions (front block 17.4 m wide x 11.2 m deep vs 44 ft 4 in x 25 ft 6 in), inflating the whole T-plan.
footprintProblem: too-big

## Per-category justification
- Massing/roof 3: T-plan, two storeys, crossed steep gables and rear wing read correctly in render, but front/rear blocks are overscale and roof planes are huge blank slabs; fifth south full-gable dormer is a small generic dormer, north porch missing, south porch is a flat slab.
- Openings/bays 3: Symmetrical front with centre door and paired Gothic windows above is present, regular side/rear bays; front side bays are single plain windows rather than long first-floor casements with transoms/labels, sidelights/three-section transom absent, attic lancets generic.
- Features 3: Full-width porch, raised centre pavilion, rails, pinnacle cones (finials, correctly not spires/statues), four chimneys with pots; no bargeboard/cut-out trim, octagonal posts/caps/bracing not legible, porch roof flat not shingled/steeper, pots added to all four chimneys though text specifies clusters on the front pair.
- Materials/color 3.5: Cream/white clapboard with dark roof and trim matches present white/olive-black description; texture/contrast is flat and porch/roof materials merge.
- Footprint fit 2.5: T shape matches, but 287.6 m2 footprint vs documented front (~13.5x7.8 m) + rear wing (26x38 ft) is substantially too big; porch/additions may be merged into outline.

## Identity / regression-detail
Identity confident (only plausible candidate, T outline) — concern is scale/merged porch-addition outline, not wrong building. Bay rhythm regular; complexity is evidence-based except uniform chimney pots and generic dormer. Finials are appropriate silhouette details.

## Concrete fix instructions
1. Reconcile footprint scale with documented 44'4"x25'6" front and 26x38 ft rear wing; shrink blocks or explicitly justify merged porch/laundry-garage outline and label it.
2. Give front porch a pitched shingled roof, octagonal posts/caps/bracing, centre pavilion pinnacles; add simpler north porch and proper south porch.
3. Long casements with transoms + wooden labels on first floor, sidelights/transom at door, lancet attic windows; bargeboard trim on gables.
4. Chimney pots only on front pair; rear chimneys plain brick Gothic.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Roof planes remain huge blank dark slabs and the footprint excess/laundry-garage ell extent is inference, so the outline is explained rather than proven; front porch roof merges with the main roof in render.
footprintProblem: too-big

Justification: Massing 4 — T-plan at documented size (front 13.5x7.8 m, rear wing 7.9x11.6 m), crossed steep gables, fifth south dormer, porches and low east ell read correctly. Openings 3.5 — symmetrical front, long casements with transoms/labels, sidelights and three-section transom, paired Gothic windows and attic lancets; side/rear bays regular but inferred. Features 4 — pitched porch with raised centre pavilion, octagonal posts/caps, bracing, railing, pinnacles (finials, not spires), stepped bargeboard, south and north porches, chimney pots only on the front pair. Materials 3.5 — cream clapboard, dark roof/trim match description; contrast flat. Footprint 3.5 — model shrunk to documented dimensions inside the oversize T outline, excess modelled as the documented later laundry/garage; exact ell/porch extents remain inference and porch projects past the outline.
Prior discrepancy fixed? Yes — overscale corrected to documented dimensions, all concrete porch/opening/bargeboard/chimney-pot items implemented.
Regressions vs stage-3: None material; bays stay regular, finials remain finials, added detail is evidence-based. Bargeboard stepping is chunky and south porch canopy dark, but not a silhouette error. Candidate verified identical to rounds/stage-5.gltf; rendered rejudge-render.png and compared with stage-3 and nomination photo p.1.
