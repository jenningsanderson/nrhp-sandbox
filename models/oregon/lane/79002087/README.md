---
nrhp_ref: '79002087'
nrhp_refs_all:
- '79002087'
name: Oregon Electric Railway Passenger Station
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 27 E. 5th St.
gers_id: 60701f1f-35ca-458b-bad1-4e372eb62723
status: finished
publishable: true
held_reason: null
lon: -123.09217755806452
lat: 44.054652935483865
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002087
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002087.py
model_file: models/oregon/lane/models-by-gers/60701f1f-35ca-458b-bad1-4e372eb62723.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09217755806452
  lat: 44.054652935483865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000001f0000007bc102f3ebc55ec0588748f2010746403a0087f5ebc55ec0bbdbab45fa0646400624ab6ce9c55ec0925cfe43fa064640d083166de9c55ec0c28476f3f9064640b44b659be5c55ec00346f2f0f9064640b44b659be5c55ec01be4e434fa064640d36de415e3c55ec0f1643733fa064640744ea214e3c55ec08aef7a1ffd0646409cf28d8de5c55ec0b46e2821fd0646409cf28d8de5c55ec0ef86d970fd064640ae15c847e6c55ec08446b071fd064640ae15c847e6c55ec07ef9090cfe0646402baad95ee6c55ec07ef9090cfe0646402baad95ee6c55ec01f4df564fe0646402b966c86e5c55ec01f4df564fe0646402b966c86e5c55ec02b71789cfd064640df32a7cbe2c55ec001f2ca9afd06464015d33bcbe2c55ec02552e45afe064640b0b1a60de2c55ec02552e45afe064640b0b1a60de2c55ec0cb62073aff064640d4b837bfe1c55ec0cb62073aff0646403ff960bee1c55ec0525447d8010746401b09d91ee2c55ec0525447d8010746408649021ee2c55ec0a5a88eb00307464072c9cc60e7c55ec0f8a6e9b3030746403c293861e7c55ec0b72d2526030746401b576d48edc55ec00a2c802903074640e6b6d848edc55ec0c32396390207464066d6f786e7c55ec0db6564350207464066d6f786e7c55ec00589edee010746407bc102f3ebc55ec0588748f201074640
  bbox:
  - -123.0926077
  - 44.0545026
  - -123.0919033
  - 44.0548005
  index_anchor_offset_m: 4.63
---

# 79002087 — Oregon Electric Railway Passenger Station

27 E. 5th St., Eugene, Lane County, Oregon.

Status **finished**. GERS `60701f1f-35ca-458b-bad1-4e372eb62723`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 56.4x32.9m vs station 140x36ft (42.7x11.0m)

## Gaps

- North complex not modelled; shared polygon split needed

## Judge / review summary

Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002087 Oregon Electric Railway Passenger Station (Eugene) — REVIEW**

Status: **HELD** — merged footprint (adjacent northern building)

Evidence: Nomination Text read (Sec.7), Photos PDF rendered and viewed. 1914 Georgian Revival red brick, central block 58x36ft/25ft high with 3 arched lights N+S, wings 41x30ft, copper marquee over S entries, stone lintels/voussoirs/bas-reliefs, belt course, balustrade over cornice, hipped roofs, stone base.

Iteration: Render1 flat front-on, arches/marquee weak; changed to 3/4 azimuth, widened Palladian arches, strengthened marquee. Render2 viewed: tall centre + lower wings + balustrade bands match photo (trim/marquee partly painter-sort-hidden in preview).

Gaps/held: **HELD** — footprint 56.4x32.9m merges station with adjacent building north (text canopy connection). Only station south strip modelled (43.3m vs text 140ft=42.7m; central notch matches 58ft); northern complex omitted. Needs footprint split. Balustrade as band+posts; brick pattern not modelled.

Script: `pipeline/manual/79002087.py` · Renders: render1, render2

Independent review (iteration 3): Reviewer did not sculpt; cache Text re-read, Photos viewed, render2/script/metadata checked. Fix: Render azimuth changed 145->325 so south principal facade (marquee/arched entries) is shown instead of rear; stepped semicircular arch heads with voussoirs, deepened copper marquee, taller balusters + south balustrade top rails; render3 viewed — matches panoramic photo composition. HELD preserved: merged northern complex footprint.

Verdict: **HELD** — held preserved, needs footprint split.

Renders: render3 (added)
