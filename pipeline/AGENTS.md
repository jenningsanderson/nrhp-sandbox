# AGENTS.md — Helena Procedural Buildings

Operating manual for this repository. Helena is the prototype; the target is
every building on the National Register — about 69k individually listed
building-category properties first, then contributing buildings inside
historic districts within the roughly 1.4–2 million contributing resources
NPS describes. The project is an accurate map, first and foremost. National
Register buildings are then
replaced with procedurally generated or 3D-object models carrying just enough
detail to stand out and help a person on the ground identify the building in
meatspace.

## Prime directive: accuracy, labeled inference

- Never guess or make assumptions silently. Ground claims in source data,
  state gaps explicitly, and ask follow-up questions when a choice would
  change the map, the join, or the model.
- Footprints, boundary, roads, addresses, places, names, and source
  attributes are authoritative only to the extent their source is. Preserve
  provenance: Overture release, GERS/building ID, source datasets, NRHP ref,
  photo title/credit/license/page.
- Anything estimated must say so where a user or downstream consumer will see
  it: `heightSource`, `floorsSource`, `readiness`, `issues`, UI copy, model
  manifest, and README. Do not let a plausible-looking roof, window grid,
  palette, or facade texture imply surveyed detail.
- Recognition detail is the target for NRHP models: correct footprint and
  massing, principal facade, roof form, material color, and landmark features
  (dome, spires, minaret, turret, portico). Do not add ornamental detail that
  cannot be sourced, and do not remove a sourced landmark feature because the
  generic generator lacks it — extend the generator.
- Ordinary buildings stay quiet. Context extrusions should not compete with
  NRHP replacements visually.

## Source hierarchy

1. **OpenStreetMap** is the best source and the update target. Existing OSM
   geometry/tags are the baseline; do not overwrite them from derived data
   without a reviewed change record (see `OSM_CHANGE_FLOW.md`).
2. **Overture Maps release** is the working dataset/snapshot, used as Overture
   works: a pinned, versioned conflation for candidate discovery, GERS IDs,
   source datasets, and OSM record IDs. Pin the release in every manifest and
   change record; do not silently mix releases. Overture source element
   versions can be stale versus current OSM, so candidates start as
   `needs-osm-check`.
3. **NPS National Register** GIS, nomination text, and nomination photo PDFs
   for NRHP identity, significance, dimensions, descriptions, and historic
   photographs. NRHP geometry is a locator, not a footprint.
4. **Wikidata/Wikimedia Commons** for representative images, categories, and
   temporal photo discovery — only after auditing title, date, subject, and
   license. Commons metadata can be wrong: an automated pick once selected an
   “1876” book image for the Montana State Capitol, which predates the
   building. If Wikimedia returns HTTP 429, stop requesting and use cached or
   NPS sources; do not retry around the rate limit.
5. **Local knowledge / field checks** may correct a join or facade choice, but
   record who/what/when in the manifest or review notes. A memory is not a
   source until it is written down.
- Fill missing data from lower sources only where higher sources are silent,
  and keep provenance on every filled value. Conflicts route to review.

## Scope and inclusion rules

- Scope is the Overture Helena locality polygon
  `24488153-7880-43e6-bf28-401931ed425f`, not the Helena Valley, East Helena,
  or a hand-drawn bbox. Changing scope is a product decision; ask first.
- Include a building when its representative point is inside the boundary,
  footprint area is at least 4 m², and it is not underground.
- Metric area/distance uses UTM Zone 12N (`EPSG:32612`). The earlier Portland
  Zone 10N calculation produced 20,886 buildings; the corrected Helena count
  is 20,876. Do not revert.
- Boundary-crossing buildings whose representative point falls outside are
  excluded by rule. If that rule changes, update counts, README, manifest,
  and matching list in the same change.

## Matching and mapping-priority rules

- “Matched” currently means an Overture address and/or place point inside the
  footprint. `near-address` means no address inside but nearest within 25 m.
  `unmatched` means neither. Do not reuse these words for a different join
  (OSM, parcels, NRHP) without renaming the fields.
- Priority score = attribute deficits weighted against building importance.
  It is a mapping-work queue, not a quality certification. Suspicious matches
  (wrong place name/category, implausible height/floor ratio, non-OSM-only
  footprint) must be flagged in `issues`, not silently trusted or deleted.
- When the matching definition, thresholds, or weights change, regenerate the
  full list, update the top-500 JSON, README counts, and UI explanation
  together.
- NRHP-to-Overture matching is a different join from the Helena
  address/place matching above; its fields are `matchStatus`, `confidence`,
  and `provisional` in `public/data/nrhp-match/`. Oregon and Montana are the
  test cases (see `NRHP_MATCHING.md`): building match rates 86.0% and 72.7%,
  most matched footprints OSM-sourced. Near-miss unmatched records go to a
  review tier; do not lower the threshold silently to inflate the rate.
  Exact-address evidence must stay distance-constrained so identical street
  addresses in other towns cannot match.

## NRHP model rules

- Model only after the NRHP-to-Overture join is defensible: name/address/place
  agreement, footprint containment or proximity, and a recorded building ID.
  District polygons are memberships, not individual building listings.
- Principal facade selection must be justified by street frontage, NRHP
  description, or photo viewpoint — not merely longest edge. Check the QA
  contact sheet after generation; detached towers, offset domes, floating
  porches, and wrong principal edges are defects, not style.
- Heights from NRHP text override generic estimates when Overture height is
  missing or clearly main-block-only. Record the override in `heightNote`.
  Examples: Capitol dome 48.8 m, Cathedral spires 70.1 m, Shrine minaret
  53.3 m.
- Photo textures are perspective images on a facade plane unless rectified.
  Say so. Do not crop out context in a way that fabricates a clean elevation,
  and do not colorize nomination photographs without labeling the result.
- Export models as embedded-texture `.gltf` unless there is a reason to change
  format. Single-file text glTF opens in Blender/Three.js and remains
  pushable through GitHub snapshot tooling without Git LFS.
- Every model manifest entry needs: slug, name, NRHP ref, Overture building
  ID, photo credit/page, eave/total height, height note, triangles, bytes,
  generation time.

## Temporal model rules

- Treat time as a dimension. Photos from different epochs are change
  evidence, not additional camera views of the same scene. Do not triangulate
  across epochs.
- Same-epoch overlapping views may support SfM/MVS/Gaussian splatting.
  Cross-epoch photos update parameters: footprint extent, additions,
  demolition, height, roof, material, facade texture, landmark features.
- Label unbuilt designs as unbuilt. The 1896 Capitol variant is an
  interpretive massing model, not a reconstruction.
- Date every epoch texture. If a modern photo cannot be fetched (rate limit,
  license, missing metadata), use generated texture and disclose why.

## Repository and publishing rules

- Do not publish, push, deploy, or share a preview without the owner's
  explicit say-so for that destination. Preparing files is not publishing.
- Keep every repository file below GitHub snapshot-push limits. Buildings and
  matching CSV stay chunked; push batches stay under 4.5 MB. Do not commit
  `node_modules/`, `dist/`, `.cache/`, `.cache-nrhp/`, or the unchunked
  root `matching-list.csv`.
- Muse's GitHub App cannot add `.github/workflows/*` (no Workflows
  permission). Prepare `pages.yml`, but the repository owner adds it. Never
  include workflow files in a Muse bulk push.
- After any push/deploy, verify the served site directly: homepage, manifest,
  one data chunk, one model file, and a bogus URL that should 404. A push
  success message is not verification.
- Update README counts and view descriptions in the same change as data,
  model, or UI changes. Stale counts are accuracy defects.

## Development workflow

```bash
npm install
python3 -m pip install pyarrow pyproj requests shapely
npm run data     # Overture extract, matching list, chunked city data
npm run models   # NRHP landmark + Capitol temporal glTFs + QA contact sheet
npm run build    # production build; chunk-size warning is known
```

- `pipeline/overture_reader.py` is vendored so the repo is standalone. It
  range-reads overlapping GeoParquet row groups; do not replace it with whole
  part-file downloads without measuring transfer size.
- `pipeline/build_data.py` owns city data and matching.
  `pipeline/build_nrhp_models.py` owns landmark models.
  `pipeline/build_capitol_temporal.py` owns Capitol epochs.
  `pipeline/render_model_preview.py` owns the QA contact sheet.
  `pipeline/match_nrhp_states.py` owns NRHP state matching.
  `pipeline/build_osm_change_candidates.py` owns OSM change-record candidates.
- Frontend views are hash-addressable: `#city`, `#models`, `#capitol-time`, `#review`.
  Keep deep links working when adding views.
- Before finishing a change: run the relevant generator, run
  `npm run build`, inspect the model contact sheet if geometry changed, and
  check that manifest totals match shipped files.

## Known limitations — do not paper over

- Not surveyed LoD2/LoD3; terrain is flat; facade material/color are absent in
  the Helena Overture extract; roof shape exists for only 12 buildings.
- NRHP models are in dedicated views; in-city replacement of the merged
  extrusions is not done yet.
- Only four NRHP landmarks have object models, out of 55 NRHP records in the
  Helena locality bbox including districts and about 69k individually listed
  building-category properties nationally.
- Principal-facade photos are not rectified or semantically cropped.
- The 2025 Capitol epoch uses generated facade texture because Wikimedia
  rate-limited the color photo download.
- Static payload is heavy. Compression, tiling, binary geometry, or 3D Tiles
  are future scaling work, not silent optimizations that change accuracy.


Buildings only (2026-12-13): optimize the NRHP/OSM flow for building-category records and OSM building elements. Structures, sites, objects, and district-contributing buildings are later phases; do not let them dilute the building queue, validation, or tag-diff design.

## Manual modeling directive (Jennings, 2026-12-17)

NO generic generator for NRHP models. Each model is manually created
(bespoke script `pipeline/manual/<ref>.py`) by an agent that has actually
read the nomination text and seen the nomination photos, followed by a
required review pass: render the model from the photo viewpoint, compare
render vs photo, iterate until largest discrepancies are fixed; renders +
REVIEW.md in `public/data/nrhp-enrich/manual-review/`. Compute-heavy is
acceptable — finite buildings, done once, do it well. Generator output is
placeholder only and must be labeled as such everywhere it appears.
Prototype: First Presbyterian Church of Whitefish `04001085`.
