## Models as code

We keep the script, not the model. This rebuilds the Grand Union Hotel:

```bash
uv run python models/montana/chouteau/76001121/sculpt.py
```

Each script holds its own footprint, tied to a building ID and version in Overture.

Note:
If the footprint changes in Overture, we can tell which models to revisit.
