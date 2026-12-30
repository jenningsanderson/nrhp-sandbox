# nrhp-sandbox

The goal of this project is to generate decent 3D models of buildings and
structures on the [National Register of Historic Places](https://www.nps.gov/subjects/nationalregister/)
(NRHP).

**[See the models on the map](https://nrhp.yetigeolabs.com/)**:
Montana, Oregon and Washington so far.

## How it works

An LLM makes each model by following the instructions in
[SKILL.md](SKILL.md), one county at a time:

1. **Identify the building.** Match its NRHP record to a building footprint in
   [Overture Maps](https://overturemaps.org/), which gives its location and size.
2. **Gather the evidence.** Fetch the text and photos from its NRHP nomination.
3. **Sculpt the model.** Build it up over several rounds. A separate, critical
   reviewer compares it with the photos and text, and the next round fixes what
   the reviewer found.
4. **Save the script.** The result is a single, standalone `sculpt.py` that
   rebuilds the final model whenever it's needed.

Each model is made for its own building. The scripts share basic parts such as
walls, roofs and windows, but not designs.

## What's in the repo

```
SKILL.md                               instructions for the LLM
models/<state>/<county>/index.yaml     the county's NRHP records and their matches
models/<state>/<county>/<NRHP_REF>/    one building: sculpt.py and a README.md
                                       with its evidence, rounds and reviews
pipeline/                              shared modeling code and the commands below
conflation/                            notes and data from matching records to footprints
mapping-tasks/                         buildings that need mapping before we can model them
site/                                  the map (see site/README.md)
slides/                                a presentation about the project
```

Only code and text are kept in git. Models, renders and data files are
generated from the scripts.

## Rebuild the models

You need [uv](https://docs.astral.sh/uv/). To rebuild one model, run its script.
This one writes the Grand Union Hotel to `candidate.gltf` beside it:

```bash
uv run python models/montana/chouteau/76001121/sculpt.py
```

Each script holds its own Overture footprint, so it needs nothing else. To list buildings whose footprint has changed in Overture since:

```bash
uv run check-footprints
```

To rebuild a whole state into one GeoParquet file, `montana.parquet`:

```bash
uv run build-state-parquet montana
```

To run the tests:

```bash
uv run python -m unittest discover -s tests
```

## Find buildings that need mapping

A model needs a good footprint. This lists the Register buildings that don't
have one, as MapRoulette tasks (see [mapping-tasks](mapping-tasks/README.md)):

```bash
uv run build-mapping-tasks
```

## Publish a state

Run the [publish-parquet-s3](https://github.com/jenningsanderson/nrhp-sandbox/actions/workflows/publish-parquet-s3.yaml)
workflow and pick a state. It rebuilds the state and uploads it to
`https://nrhp.yetigeolabs.com/<state>/latest.parquet`, with a list of its
buildings that the map opens from.

To upload a file you built yourself, sign in to AWS and run this. Leave out
`--execute` to check the file without uploading it.

```bash
uv run publish-state-parquet montana --execute
```

## Slides

[The deck](https://jenningsanderson.com/nrhp-sandbox/) is built from the
Markdown files in `slides/` by [slides-builder](https://github.com/jenningsanderson/slides).
Changes are published when they land on `main`. Put images in `assets/`.

To preview it at http://localhost:3000, with slides-builder checked out at `~/slides`:

```bash
./scripts/slides_serve.sh
```
