# Mapping tasks

Some Register buildings can't be modelled yet because the building isn't mapped,
or its outline doesn't fit. These files list them as tasks for
[MapRoulette](https://maproulette.org), where people fix OpenStreetMap one
building at a time. Overture takes in OpenStreetMap, so a building fixed there
can turn up in a later Overture release, and then we can sculpt it.

| File | What's wrong | What the mapper does |
|---|---|---|
| [draw.geojson](draw.geojson) | No building within 50 m of the Register's point | Find the building and draw it |
| [find.geojson](find.geojson) | Buildings are there, but we don't know which is listed, or we matched the wrong one | Work out which it is and tag it |
| [redraw.geojson](redraw.geojson) | The outline is too big, too small or the wrong shape | Correct the outline |

GitHub shows each file as a map. To rebuild them from the current indexes,
Register and Overture:

```sh
uv run build-mapping-tasks
```

It keeps the Register's records in `.cache-register/`; `--refresh` downloads them again.
A task's `id` is `nrhp-<reference number>`, so uploading a newer file updates
the same tasks.

## Left out

- Districts, sites, structures and objects. Only single buildings are listed.
- Places whose location the Register restricts. They aren't in the public data we read.
- Listings with no point in the public data.
- Problems mapping can't fix: demolished buildings, listings with several buildings where we matched one, and low-scoring models.
- Buildings marked `unchecked`, because nobody has recorded whether the footprint fits.

"What's wrong" comes from each building's `footprintProblem` in our indexes
(see [INDEX_SCHEMA.md](../models/INDEX_SCHEMA.md)) and, for buildings we haven't
matched, from distances. To fix a wrong task, correct the index and rebuild.

## Before publishing

Nothing here has been uploaded.

1. Read OpenStreetMap's [Organised Editing Guidelines](https://osmfoundation.org/wiki/Organised_Editing_Guidelines)
   and tell the US community what's planned.
2. Do about ten tasks from each file yourself, and drop any kind that is mostly wrong.
3. Make one challenge per file with the instructions below. Keep it unlisted until it reads well.

## Instructions for mappers

Each block is Markdown to paste into the challenge. MapRoulette fills in the `{{…}}` parts.

### Draw

```markdown
**{{name}}**, {{where}}, is on the National Register of Historic Places, but no building is mapped near this point.

1. The point is approximate and can be far off. Use the address, the [nomination]({{nomination}}) and its [photos]({{photos}}) to find the building in the imagery.
2. If it isn't in OpenStreetMap, trace its outline at ground level. Leave out neighbours and separate garages.
3. Add `building=*`, `name={{name}}`, `ref:nrhp={{ref}}`, `heritage=2` and `heritage:operator=nrhp`. Write the name the usual way round.

**Demolished, moved, or you can't tell?** Don't guess. Choose "Can't complete" and say what you saw.
```

### Find

```markdown
**{{name}}**, {{where}}, is on the National Register of Historic Places. Buildings are mapped here, but we don't know which one it is. {{problem}}

1. Compare the address, the [nomination]({{nomination}}) and its [photos]({{photos}}) with the imagery. The point is approximate.
2. If the building is in OpenStreetMap, check its outline. If it isn't, trace it.
3. Add `ref:nrhp={{ref}}`, `heritage=2` and `heritage:operator=nrhp` to that building only.

**Not sure which one?** Don't guess. Choose "Can't complete".
```

### Redraw

```markdown
**{{name}}**, {{where}}, is on the National Register of Historic Places. {{problem}} The outline shown comes from {{outlineFrom}}.

1. Compare the outline with the imagery, the [nomination]({{nomination}}) and its [photos]({{photos}}).
2. If the building in OpenStreetMap is wrong, correct it: split joined buildings, or redraw the outline at ground level. If it isn't there, trace it from the imagery.
3. Add `ref:nrhp={{ref}}`, `heritage=2` and `heritage:operator=nrhp` to the listed building only.

**Outline already right?** Choose "Not an issue".
```
