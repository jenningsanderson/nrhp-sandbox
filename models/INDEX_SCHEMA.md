# County index schema — nrhp-county-index/v1

GitHub is code only:

```
models/<state>/<county_slug>/index.yaml            # census; authoritative NRHP ref -> GERS
models/<state>/<county_slug>/<NRHP_REF>/sculpt.py  # the building's individual sculpt script
models/<state>/<county_slug>/<NRHP_REF>/README.md  # front matter + materials + judge summaries
```

Model binaries, stage packages (`stages.html`/`stages/*.glb`), renders,
and parquet are generated from the scripts and distributed by zip/S3 —
never committed (`.gitignore` enforces this). There is no model file in
git to point at; `sculpt.py` *is* the model, and its final stage builds
the final geometry.

Per-ref `README.md` front matter is consistently formatted: NRHP
ref/name/county/city/address, GERS ID, status, lon/lat, heights, quality
scores/verdict/footprint fit, and materials links (nomination text/photos);
the body carries evidence and a summary of each judge review. Entries with
no sculpt script yet (queued/unmatched, or no defensible footprint) have
no per-ref directory; the index records why.

County slug is snake_case (`lewis_and_clark`). Shared-GERS entries carry
multiple `nrhpRefs` in their primary county; multi-county properties list
other counties in `alsoInCounties`. Nothing is duplicated.

## index.yaml

```yaml
schema: nrhp-county-index/v1
state: oregon
county: Marion
countySlug: marion
counts: {entries, finished, held, queued, publishableRefs}
models:            # keyed by GERS ID (unmatched-<ref> if no GERS)
  <GERS_ID>:
    gersId: <GERS_ID>
    overture: [...]          # gersId + version of each footprint the model uses
    footprintProblem: ...    # finished/held only; one of the values below
    nrhpRefs: [...]          # all refs sharing this GERS/model
    status: finished|held|queued|unmatched
    publishable: true|false  # legacy mirror of status == finished
    held: true|false
    heldReason: ...|null     # quality/identity note, see below
    heldRefs: [...]          # shared refs with a quality/identity note
    county: Marion
    countySlug: marion
    alsoInCounties: []
    modelFile: ...|null      # legacy generated-model path (not in git)
    modelPath: ...|null      # legacy; sculpt.py is the source of truth
    bytes: int|null          # last generated model, informational
    sha256: hex|null         # last generated model, informational
    web: [...]               # per-ref lon/lat/name/heights for consumers
    metadata: {...}          # full packet metadata, verbatim: nrhp,
                             # provenance/materials, match evidence,
                             # synthesis, review, gaps
```

## Status semantics — ship everything, note quality

- Every building with a model **ships** (parquet, packages), whatever its
  judge scores. Quality is recorded honestly — `quality_score`,
  `footprint_fit`, `verdict`, `review_status`, `held_reason` in parquet;
  front matter in the building README — never used to withhold a model.
- `finished` — model exists and passed the judge bar (mean ≥ 3.5, no
  category < 3, footprint fit ≥ 3), or predates documented judging
  (labeled undocumented-legacy in consumers).
- `held` — model exists but is below the bar or its footprint/identity is
  questionable (wrong/merged/oversize footprint, complex unidentifiable).
  `heldReason` required. It still ships with that note, and iteration
  continues: fix/re-judge rounds up to 10 while the model keeps improving.
- `queued` — matched, no sculpt script yet. `unmatched` — no defensible
  footprint; census entry only. These are the only entries with nothing
  to ship, and the index says why.

Entry-level `status`/`heldRefs`/`staleHeldReason` win over stale flags
nested in `metadata`.

## footprintProblem — why a footprint doesn't fit

Every `finished` or `held` entry has exactly one of these. The list lives in
`FOOTPRINT_PROBLEMS` in `pipeline/county_index.py`.

| Value | Meaning | Mapping task |
|---|---|---|
| `none` | It fits, or is close enough to build on | |
| `too-big` | It also covers something else, or is much larger than the building | redraw |
| `too-small` | It covers only part of the building | redraw |
| `wrong-shape` | Its size, shape or direction contradicts the nomination | redraw |
| `wrong-building` | It belongs to a different building | find |
| `unsure-match` | We can't tell whether it is this building | find |
| `missing` | Overture has no footprint for the building | draw or find |
| `one-of-several` | The listing has several buildings and this is only one of them | |
| `demolished` | The building no longer exists | |
| `unchecked` | Nobody has recorded whether it fits. Older entries only | |

Don't use other words, such as `merged` or `complex`. `merged` with a neighbour is
`too-big`; a building's own wing or addition isn't a problem. Pick the main problem if there are several. Details still go in `heldReason`
or `footprintMismatch`, but nothing reads those to decide what's wrong.

## Leaving a model off the map

`leaveOffMap: "<why>"` keeps a building's model out of the published file. Use
it when the judge says not to publish the model; delete it once that's settled.

## Tooling

```bash
uv run validate-county-indexes          # YAML, sculpt scripts, counts
uv run build-state-parquet montana      # crawl sculpt.py -> montana.parquet
uv run build-sculpting-package models/montana/lewis_and_clark/81000660
# No web manifest exists or is generated: GeoParquet is the only catalog.
```
