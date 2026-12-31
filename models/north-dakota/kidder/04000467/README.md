---
nrhp_ref: '04000467'
name: First Presbyterian Church of Steele
state: north-dakota
county: Kidder
city: Steele
address: Mitchell Ave. N and First St.
gers_id: 63cdee44-578e-43f3-85c8-be2500362606
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Dark-shingled tower
  with pale louvers/crosses now reads, but sanctuary/basement windows still render as sparse small triangles
  rather than the regular paired stained-glass rhythm; assumptive identity caps footprint.
lon: -99.91610725000001
lat: 46.854847125
eave_height_m: 5.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000467
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Dark-shingled
    tower with pale louvers/crosses now reads, but sanctuary/basement windows still render as sparse small
    triangles rather than the regular paired stained-glass rhythm; assumptive identity caps footprint.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.91610725000001
  lat: 46.854847125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000055d4aaa7a0fa58c0be77e5c4686d4740c014d4a6a0fa58c0448bc7a06e6d47401e5cf058a2fa58c0036e275b6e6d4740b31bc759a2fa58c0be77e5c4686d474055d4aaa7a0fa58c0be77e5c4686d4740
  bbox:
  - -99.9161591
  - 46.8547598
  - -99.9160554
  - 46.8549386
publishable: false
---

# 04000467 — First Presbyterian Church of Steele

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

First Presbyterian Church of Steele (1922, Harry Wild Jones), Mitchell Ave N, Steele.
Section 7 + Photos #1-6 viewed: one-story light-tan stucco Richardsonian Romanesque/
Gothic/Craftsman, faces east; rectangular main block, steep side-gable asphalt roof,
wide eaves exposed rafters, three triangular gable dormers each E/W slope; square
bell tower attached to east wall behind gabled vestibule, parapet, dark shingle
cladding, wide gothic louver + white cross each side; rose window 74in in north
gable, inset gothic-arch window series in south gable; E/W sanctuary windows
63x76in leaded stained glass (three pairs + two singles each wall), basement
paired sash; red brick chimney NW corner; five concrete steps (now facing south).

Chosen GERS `63cdee44-578e-43f3-85c8-be2500362606` v1, score 29.2, 10.8m from
NRHP point, 153.1m2, sources ['OpenStreetMap']. Identity: assumptive reassignment: unnamed N-S rectangle 7.9x19.8m matches stucco nave, rose N/gothic S gables, E tower; Depot-named 15.3x21.5m footprint rejected as moved depot, 5.5x18.8m W building rejected as house.
Anchor = footprint ring vertex-mean (-99.91610725000001, 46.854847125), never the NRHP point.
Status: held pending judge; held: identity assumptive: reassigned to unnamed 7.9x19.8m rectangle W of Mitchell Ave; nearest Depot-named footprint rejected (depot moved/vacant per nomination, E of church lot), small W house rejected; score 29.2, 10.8m.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.6m, total 11.4m. Eave 5.6m/ridge 9.2m/tower parapet 11.4m from 2003 photos (basement+sanctuary, steep side gable); plan 7.9x19.8m footprint.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

dark-shingle tower, wide pale louvers + larger crosses, regular 3-pair+2-single stained-glass rhythm, paired basement sash, concrete (not blue) basement, wall baseColorFactor.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
