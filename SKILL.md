---
name: nrhp-buildings
description: Produce NRHP building 3D models county by county — match NRHP records to Overture GERS footprints, sculpt each building individually from nomination text/photos, judge/regress-check/iterate up to 10 rounds, ship everything with quality noted, and publish stage packages and state GeoParquet from a code-only GitHub repo via uv.
---

# NRHP buildings — county sculpting skill

Goal: decent 3D models of the buildings and structures on the National
Register of Historic Places, linked **Overture GERS ID ↔ NRHP ref ↔ 3D
model**, on an accurate map where ordinary buildings stay quiet extrusions and NRHP
buildings stand out as identifiable models. Buildings first; structures,
sites, objects, and district-contributing buildings later. NRHP nomination
text/photos are canonical for what a building is; Overture roots it in
place and gets the size right. This skill is the producing process:
county matching, individual sculpting, critical judging, and publishing
as stage packages and GeoParquet.

Unit of work is ALWAYS a county, in any state. One county run = one
`index.yaml` census + its buildings' sculpt scripts. Nothing in the
tooling is specific to a state or county: state/county are arguments or
discovered from `models/<state>/<county>/`.

GitHub is code only. Committed per building:
`models/<state>/<county>/<NRHP_REF>/sculpt.py` + `README.md` (front
matter: NRHP info, GERS, status, quality, materials links; body: evidence
+ judge review summaries), plus the county `index.yaml` (authoritative
NRHP ref → GERS) and county `README.md` next to it (overall status +
table per model linking individual READMEs). Each county's actual
models/packages are archived separately as a downloadable zip
(`uv run build-county-package models/<state>/<county>`), eventually S3. Model binaries, stage packages, renders, and parquet
are generated and distributed by zip, eventually direct to S3 — never
committed. Parquet is published only on demand, never on a push.

Every model is sculpted individually for its building. There is no other
kind of model and no procedural generator. `pipeline/sculpt_lib.py` holds
reusable primitives only (frames, walls/caps/roofs/openings, materials,
writers, stage drivers); it chooses no massing, heights, bays, roof form,
or features. Each `sculpt.py` is the individual specification — evidence,
dimensions, one `build()`, custom features — calling
components with explicit values. Do not copy helper classes into scripts;
do not add generator logic to `sculpt_lib`.

## Phase 1 — County match → index.yaml (the matching report)

1. Census all NRHP records in the county (ref, name, category, address,
   city, point/polygon, listed date, significance) from NPS sources;
   record retrieval date + source URLs.
2. Bounds = envelope of NRHP points/polygons expanded by 1 km; record in
   the index header.
3. Fetch Overture buildings intersecting the bounds from the **latest**
   Overture release (discover via `stac.overturemaps.org` at run start,
   record the version, actually fetch it and re-verify GERS — cached older
   geometry is not latest). Never use the OSM Overpass API.
4. Match each building record: candidates within 100 m / intersecting
   polygon, exact-address within 2 km. Score point-in-footprint, distance,
   road-name +25, house-number +15, name similarity, polygon overlap;
   penalties for merged/oversize footprints; already-matched GERS
   excluded; duplicate claims flagged. Decide: score ≥ 34 with margin, or
   nearest footprint ≤ 25 m with matching road (assumptive, flagged).
   The nearest candidate is sometimes the wrong building — explicit
   rejection + reassignment by size/address/name convergence, evidence
   recorded. Unmatched stay in the index tiered A/B/C; structures tier S,
   never forced into a footprint.
5. Write `models/<state>/<county>/index.yaml`: complete census including
   unmatched, match evidence, top candidates, nomination links, status.
   Validate: every record exactly once, no GERS twice (shared-GERS refs
   grouped), counts sum. No review gate — proceed to Phase 2.

## Phase 2 — Sculpt queue, in index order

6. Fetch nomination Text + Photos PDFs cache-first, sequentially with
   pauses, stop on 429; label not-digitized/text-only/substitute. Read
   Section 7, view the photos. Cache is shared by sculptor and judge.
7. Write the building's own `sculpt.py`, rooted in the Overture footprint
   (plan/orientation/scale), form/features from nomination + photos;
   complexes model the matched building only and flag the rest. Work in
   this order: 1 footprint lock + massing, 2 identity (openings/features),
   3 materials + refinement (candidate judged), 4 judge gate, 5+ fix
   rounds. Each round edits `sculpt.py` in place, then saves the model it
   built for the package (see "What a run produces" below).
8. Render from the photo viewpoint, compare, iterate. Most of the time
   budget goes to sculpting and the judge loop — take your time, quality
   over count.

### What a run produces

**The package (not in git)** shows how the model developed. While sculpting,
save each round's model in the building's folder, before changing the script
for the next round:

```bash
mkdir -p rounds && uv run python sculpt.py && cp candidate.gltf rounds/stage-1.gltf
```

Use the numbers in step 7. The judge gate scores stage 3 unchanged, so there
is no `stage-4.gltf`; the first fix is `stage-5.gltf`. A round that made the
model worse is still worth saving: take the change back out of `sculpt.py`,
then save that result as the next round. When the last round is saved, run
`uv run build-sculpting-package <building-dir>`, which puts every saved round
in the viewer. It fails if `sculpt.py` doesn't build the last saved round.
The judge's full reviews go in `JUDGE.md` in the same folder; the viewer shows
their text, scores and verdict. Build the package in the same run: `rounds/`
and `JUDGE.md` exist only on this machine and in the county zip. To continue
an earlier building, restore both from the zip first and number on from there.

**The commit** is only the final `sculpt.py` and `README.md`, plus the
county's `index.yaml` and `README.md`. The building's README describes each
stage in words: what was built or changed and why, the judge's scores and
largest discrepancy, and any change that was taken back out.

### The committed sculpt.py

`build-state-parquet` runs `sculpt.py` with no arguments and ships what it
writes. So the committed script must be a clean, standalone description of
the best model so far:

- **No arguments needed.** `python sculpt.py` writes the best model to
  `candidate.gltf` beside the script and exits 0.
- **Only the final model.** Earlier stages live in the package and the
  README, not here. No stage parameter, no `stage >= N` blocks, no
  superseded geometry or unused code. Fold each accepted fix into `build()`;
  if a round makes the model worse, take it back out.
- **Self-contained.** This is models as code: `sculpt.py` plus the
  shared code in `pipeline/` must be all it takes to build the model.
  Put the Overture footprint in the script as `FOOTPRINTS`: `gersId`,
  `version` and lon/lat `outline`. Record the same `gersId` and
  `version` under `overture:` in the building's index entry, so a
  changed footprint can be spotted and the model re-sculpted (Overture
  raises `version` when a building changes; its registry gives the
  version and file for any GERS ID). Never read anything from
  `conflation/`, and never leave a building's script there: a new
  version replaces `models/<state>/<county>/<ref>/sculpt.py` in the same
  commit as the index change. `tests/test_self_contained.py` checks
  both. No absolute or
  home-directory paths, no other checkouts, no running another building's
  script. Python packages must be in `pyproject.toml`.
- **The index's building.** The script's GERS ID and footprint match
  `index.yaml`. If sculpting shows the match is wrong, fix the index in the
  same change; don't just note it in the script.
- **Footprint verdict.** Set `footprintProblem` in the index entry to what
  the judge found: `none` if the footprint fits, otherwise the main reason it
  doesn't (values in `models/INDEX_SCHEMA.md`). A footprint fit below 3 always
  has a reason. Never use `unchecked` for new work; replace it when you touch
  an older building. `build-mapping-tasks` turns these into mapping tasks.
- **Not for the map.** Held models are still published, with their reason. If
  the judge says not to publish one, also set `leaveOffMap: "<why>"` in its
  index entry; a note in the README doesn't stop it.
- **No previews.** Render for review with `pipeline/render_gltf_png.py`,
  separately from the script.

Check before committing, from the building's folder. It must succeed and
write a new `candidate.gltf` that is the model the judge last scored:

```bash
rm -f candidate.gltf && uv run python sculpt.py && ls -l candidate.gltf
```

Then, from the repository root, run `uv run python -m unittest discover -s tests`.

Older scripts still take a stage. Until they are next edited, `final_stage`
in their `cli_main(...)` call must name the latest one; when a new round
touches one, clean it up to the rules above.

## Judge loop — ship everything, note quality, keep improving

9. A separate, very critical judge (never the sculptor; same-agent second
   passes labeled as such; agent IDs recorded) scores massing/roof,
   openings/bays, features, materials/color, footprint fit against the
   nomination text and photos. Pass bar: mean ≥ 3.5, no category < 3,
   footprint fit ≥ 3. The stage-4 gate never silently changes the
   geometry it scores.
10. Below the bar triggers another fix round addressing the judge's
    largest discrepancy, then independent re-judge — **up to 10 rounds as
    long as the model keeps improving**. A model is never withheld for
    scoring below the bar: it ships with quality scores, verdict,
    footprint fit, and review status recorded (README front matter,
    index, parquet columns), and iteration continues regardless. Only
    no-model / truly impossible (demolished, no footprint after rematch
    search in latest Overture, wrong identity) has nothing to ship, with
    the evidence recorded in the index.
11. **Regression + detail pass** on later rounds: compare each round
    with the previous committed version — complexity added without evidence is a defect (regular square
    windows becoming irregular overlapping shapes is a regression even if
    a mean score rises). Check window/opening regularity and bay rhythm,
    and verify silhouette details against the NPS description and images
    in a separate detail pass: statues vs spires/finials, signage,
    ornament, chimneys, dormers.

## Anchors

Sculpt origin is the footprint ring vertex-mean, recorded at sculpt time.
Placement uses that origin, **never** the NRHP locator point. Unverified
anchors (complex/merged/reassigned) stay flagged.

## Packages and parquet (generated, not git)

- `uv run build-sculpting-package models/<state>/<county>/<NRHP_REF>` —
  inspectable package: `stages.html` viewer (stage stepper/slider,
  ghost-previous, footprint+anchor, judge text + rubric, evidence links),
  `stages.json` manifest, `stages/*.glb` actual stage models fetched
  relatively. View with a local HTTP server or S3/Pages hosting; zip to
  share. No embedded/duplicated variant.
- `uv run build-state-parquet <state>` — crawls
  `models/<state>/<county>/<NRHP_REF>/sculpt.py`, runs each with no arguments,
  captures output directly into `<state>.parquet`: GeoParquet 1.1.0,
  3D envelope geometry + bbox covering, GLB blob, Hilbert-sorted,
  32-row groups, ZSTD-19, quality/provenance columns. Ships every model;
  skipped no-model/impossible entries are listed.
- `uv run check-footprints [state]` — lists buildings whose Overture
  footprint changed (or went away) since they were sculpted.
- `uv run validate-county-indexes` — YAML, sculpt scripts, counts.
- `uv run publish-state-parquet <state> [--execute]` — uploads that file
  to `<state>/` in S3 `yetigeolabs-nrhp-usw2` (versioned + latest), run
  locally or by the `publish-parquet-s3` workflow. The map reads each state's
  `latest.parquet`; for a new state, upload it first, then add it to `STATES`
  in `site/src/geoparquet/client.ts`. GeoParquet is the only catalog; never
  regenerate a web manifest.

## Invariants

NRHP canonical for what the building is; Overture roots/size. Uncertainty
labeled, never smoothed. Pace NPS fetches; stop on 429. New states only
when the owner picks them.
