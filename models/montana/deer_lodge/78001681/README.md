---
nrhp_ref: '78001681'
nrhp_refs_all:
- '78001681'
name: Deer Lodge County Courthouse
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: U.S. 10
gers_id: a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3
status: finished
publishable: true
held_reason: null
lon: -112.955147
lat: 46.1232232
eave_height_m: 10.66
total_height_m: 27.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001681
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001681.py
model_file: models/montana/deer_lodge/models-by-gers/a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3.gltf
index: models/montana/deer_lodge/index.yaml
---

# 78001681 — Deer Lodge County Courthouse

U.S. 10, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001681.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- stately three story stone structure has a lofty dome elevated above a two-tiered tower centrally positioned in the balanced composition
- exterior walls are load bearing and are of a dressed sandstone, buff in color
- steep hip roof is broken in line by the gabled roofs of the east and west wings which project slightly and by the main (north) entry projection
- corners project slightly, as does the rear wing, and these have hipped roofs
- central tower has two tiers, with the upper one being smaller than the lower. Both are penetrated by openings, arched, small circular or flatheaded
- four point dome surmounted by a small cupola with a steep pyramidal roof

## Gaps

- TEXT-vs-PHOTO MISMATCH flagged: text steep hip roof + four-point dome + steep pyramidal cupola cap; photo p.1 shows shallow roof behind cornice, smooth round/bell dome, small open cupola with spire. Modeled as photographed.
- Single north photo, trees obscure wing bays; east entry from text, south/west fenestration inferred symmetrically. Tower arcade interiors dark/inferred.
- Overture height 10.66 m treated as cornice approx; tower/dome heights by photo proportion, labeled inference. Lettering on pediment not modeled as text geometry.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
