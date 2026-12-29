# NRHP model pipeline — design

Goal: best possible *okay* 3D model per NRHP building from all available
information, with provenance captured per building in
`models/<state>/<county_slug>/index.yaml` (all metadata, keyed by GERS) + `models-by-gers/<GERS_ID>.gltf`.

## Source hierarchy (per attribute, first non-empty wins, conflicts kept)
1. OpenStreetMap current tags/geometry (baseline truth, update target)
2. Overture release snapshot: footprint (authoritative plan), height, floors,
   roof_shape, facade_color/material, class/subtype, sources, GERS id
3. NRHP nomination text PDF (NPGallery): stories, materials, roof form,
   architectural style, dimensions, additions/dates, description narrative
4. NRHP nomination photo PDF + Wikidata/Commons representative image:
   palette, window rhythm, porch/tower/dome features — inference only,
   no photo textures (per Jennings 2026-12-14)
5. Deterministic defaults (class/area height, palette by ref hash) — labeled

## Stages (each cached, resumable, polite sequential fetching)
1. match      — NRHP record <-> Overture footprint (done: MT/FL/OR)
2. enrich     — fetch nomination Text PDF, extract text (pdftotext, OCR
                fallback flagged), parse structured features with evidence
                snippets + page refs; fetch photo PDF manifest (page count)
3. synthesize — merge attributes by hierarchy; every value carries
                {value, source, evidence, confidence}
4. generate   — procedural glTF from synthesized attributes: footprint
                walls, material palette, roof form, stories->window rows,
                feature cues (porch/tower/dome) when evidenced
5. publish    — county index.yaml entry (status finished) + generated
                model file; push models first, county index last, batched.
                No web manifest: GeoParquet is the only catalog; do not
                regenerate manifest-web (churn/Washington agents included).

## Provenance record (county index.yaml `metadata:`)
nrhp record, gersId, match {score, runnerUp, evidence, confidence,
provisional}, attributes {each synthesized value with source+evidence},
sources consulted with URLs + retrieval dates, generator version + method,
model {path, bytes, triangles}, inference labels.

## Rules
- Never use Overpass. Sequential requests to NPGallery/Wikimedia with
  pauses; stop on 429. Cache everything; reruns are offline.
- Inference is labeled in data and UI. Unseen elevations are not documented.
- Provisional matches generate models but stay flagged; never bulk-tag OSM.

## Governing principle (Jennings, 2026-12-16)
NRHP is the canonical, holy-grail source for what the building *is*
(description, photos, style, materials, features, history). Overture roots
it into place and gets the size right (footprint, height, GERS identity,
location). AI synthesis leverages everything known about the building to
create the most accurate model; every attribute carries provenance.

## Manual modeling method (Jennings, 2026-12-17) — supersedes generate stage
NO generic generator for NRHP models. Each model is manually created
(bespoke script `pipeline/manual/<ref>.py`) by an agent that has actually
read the nomination text (Section 7) and seen the nomination photos,
then a REQUIRED review pass: render the model from the nomination-photo
viewpoint, compare render vs photo side by side, iterate fixing the
largest discrepancies (≥2 iterations), save renders + REVIEW.md under
`public/data/nrhp-enrich/manual-review/`. Compute-heavy is acceptable:
finite buildings, done once, done well. The generic generator
(`build_montana_models.py`) is fallback/placeholder ONLY and its output
must be labeled as such (`applied.manual` absent = placeholder).
Photo-synthesis chunks feed the manual modeling queue (attributes,
bay counts, disagreements as briefs), they do not drive geometry.
Prototype: First Presbyterian Church of Whitefish 04001085 —
`pipeline/manual/04001085.py`, review
`public/data/nrhp-enrich/manual-review/04001085-REVIEW.md`.
