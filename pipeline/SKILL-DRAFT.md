# NRHP county pipeline — skill draft v2 (Jennings 2026-12-28)

Unit of work is ALWAYS a county. One county run = one index.yaml + its models.

## Phase 1 — County match -> index.yaml (matching report)
Input: state + county.
1. Census: all NRHP records in county (ref, name, category, address, city, point/polygon, listed date, significance).
   Source: NPS spreadsheet/GIS + NPGallery; record retrieval date + source URLs.
2. Bounds: envelope of all NRHP points/polygons in county, expanded by 1 km.
   Record bounds in index.yaml header (bbox, expansion, CRS WGS84).
3. Fetch Overture buildings intersecting bounds from latest Overture release (discover via stac.overturemaps.org at run start, record version in index header)
   (record release version; cache extract locally, never Overpass).
   Fields: GERS id, footprint geometry, height, floors, roof, names, addresses, sources.
4. Match each NRHP building record to a footprint:
   Candidates: footprints within 100 m of point / intersecting polygon; exact-address within 2 km.
   Score: point-in-footprint +30 else distance decay; road-name match +25; house-number +15;
   name similarity up to +20; polygon overlap up to +20;
   penalties: merged/oversize footprint -15; already-matched GERS excluded; duplicate claim -> hold.
   Decide: score>=34 & margin>=2 => matched; nearest <=25m & road matches => matched (assumptive, flagged);
   else unmatched, tier A/B/C; structures tier S, never forced into footprint.
5. Write models/<state>/<county>/index.yaml — the matching report. Per record:
   nrhp {ref,name,category,address,city,county,state,lon,lat,listed,significance,
         description (NRHP text summary), nominationTextUrl, nominationPhotosUrl, nrhpUrl}
   match {status: matched|unmatched|held, gers, score, margin, evidence[], assumptive,
          candidates: top5 {gers,distanceM,name,address,sources,geometry}}
   model {status: queued|finished|held, file, bytes, sha256, iterations, reviewer}
   Header: county, state, bounds, overtureRelease, generatedAt, counts by status.
   Index is complete census: unmatched records included, no model file.
6. Validate: every record exactly once, no GERS assigned twice (shared-GERS refs grouped),
   counts sum, YAML parses. Report: matched/unmatched/held counts + tier breakdown. No review gate: proceed straight to Phase 2.

## Phase 2 — Model queue (iterate index.yaml)
For each entry with model.status == queued, in index order:
7. Fetch evidence: nomination Text + Photos PDFs cache-first, sequential 2s pauses, stop on 429.
   Label not-digitized/text-only/substitute. Read Section 7, view photos.
   Append to index entry: evidence {stories,materials,roof,style,dimensions,features, quotes+pages, materialsLinks[]}.
8. Sculpt: bespoke pipeline/manual/<ref>.py, rooted in Overture footprint (plan/orientation/scale),
   form/features from nomination+photos, complex = matched building only.
   Render from photo viewpoint, compare, iterate >=2. Renders + REVIEW.md saved (not in repo bundle).
9. Independent review: separate agent re-reads/views, fixes largest discrepancy, render3,
   or demotes: model.status=held, heldReason, excluded from publication.
10. Publish entry: model file models/<state>/<county>/models-by-gers/<GERS>.gltf (only copy),
    index updated status=finished, bytes/sha256/iterations/reviewer/provenance.
    Validate paths/hashes/no duplicates/held absent. STOP manifest regen: no web manifest; GeoParquet is the only catalog (churn/Washington agents: do not regenerate manifest-web).
11. Bundle zip (index+models+scripts+reviews text, no images) for Jennings commit/push.
    County complete when queue empty: report finished/held/unmatched counts.

## Invariants
NRHP canonical for what building is; Overture roots/size. No generator counted as manual.
Never Overpass. No OSM edits without explicit say-so. Uncertainty labeled, never smoothed.

## Critical judge loop (Jennings 2026-12-28)
Spend most time on sculpting. Reviewer is a very critical judge, not a rubber stamp:
- Judge compares render vs nomination photos + Section 7, scores: massing/roof, openings/bays,
  porch/tower/features, materials/color, footprint fit. Each below bar => specific fix, re-render, re-judge.
- Loop until judge passes or footprint itself is wrong => held with reason.
- Judge never sculpted that building. Demotions and fix lists recorded in REVIEW.md + index.

## Lessons from Lewis & Clark test 2026-12-28 (4 finished, 6 held / 10)
- Latest Overture via STAC must be actually fetched + GERS re-verified; cached older geometry is not latest.
- Candidate rejection + reassignment step required: nearest was wrong in 3/10; reassign by size/address/name/marker convergence, record rejection evidence.
- Validator must allow unmatched/held census entries with no GERS/file (unmatched-<ref>).
- Judge footprint-fit <2.5/5 => demote held.
- Nomination PDF cache paths recorded in index, shared sculptor+judge.

## Publishing (2026-12-28)
Generated GeoParquet models/nrhp_buildings.parquet per pipeline/PUBLISHING.md:
Hilbert-sorted (state,hilbert), 64-row groups, bbox covering, Polygon Z envelope,
model blob embedded. Browser range connector site/parquet-connector.js (hyparquet).

## Anchor rule (2026-12-28, Civic Center)
Sculpt origin = footprint ring vertex-mean (all builders). County-index web
lon/lat must be that origin, NEVER the NRHP locator point (Civic Center was
57.7 m off; Wold Barn index lon had a digit error, 467 km). Record anchor at
sculpt time; pipeline/model_anchors.py backfills/audits models/model-anchors.json
(bounds-validated); GeoParquet consumers override with verified anchors.
Unverified (bounds mismatch: complex/merged/reassigned) keep index anchor, flagged.

## Sculpting directory protocol (Jennings 2026-12-29)
Per county: models/<state>/<county>/sculpting/<NRHP_ID>/
- sculpt.py — new bespoke script, stage parameter (1 massing/roof, 2 openings/features/materials, 3 refinement, 4 judge fix)
- iteration-1.png, iteration-2.png, iteration-3.png, iteration-4-judge.png — PNG render each round (small, pipeline/render_gltf_png.py)
- README.md — evidence read/viewed, materials links, anchor (sculpt origin), what improved each round with renders embedded, gaps
- JUDGE.md — independent blind judge (different agent id recorded), rubric massing/openings/features/materials/footprintFit, initial+final scores, largest discrepancy, fix, verdict. Pass: footprintFit>=3, no category<3, mean>=3.5. Else held.
- candidate.gltf until judge passes; only then copy to models-by-gers/<GERS>.gltf and update index review block (sculptorAgentId, judgeAgentId, independence, scores, iterations).
Rebuild-from-scratch proof: Lewis & Clark County 2026-12-29, all 55 records.
