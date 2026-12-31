---
nrhp_ref: '100002253'
name: Robinson Hall
state: north-dakota
county: Kidder
city: Robinson
address: 118 Main St.
gers_id: deccd7ad-bbe5-45df-b900-c41d965aff0d
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Granite-brown walls,
  faceted bowstring roof and front stripes/1936 block improved, but ashlar fieldstone texture and boarded
  multi-lite rhythm remain only suggested.
lon: -99.7816667
lat: 47.1429202
eave_height_m: 6.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002253
  photos_digitized: false
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Granite-brown
    walls, faceted bowstring roof and front stripes/1936 block improved, but ashlar fieldstone texture
    and boarded multi-lite rhythm remain only suggested.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.7816667
  lat: 47.1429202
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bdc282fb01f258c08c6a11514c924740bd8e386403f258c0bbeead484c924740a54c6a6803f258c08445459c4e92474072deffc709f258c013d21a834e9247408a20cec309f258c021e868554b9247400ce544bb0af258c021e868554b9247403c69e1b20af258c0bd56427749924740ea5c514a08f258c08dd2a57f49924740029f1f4608f258c04069a85148924740ed461ff301f258c0b1dcd26a48924740bdc282fb01f258c08c6a11514c924740
  bbox:
  - -99.781905
  - 47.142832
  - -99.781369
  - 47.143024
publishable: false
---

# 100002253 — Robinson Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized (Photos PDF not digitized; Text PDF figures used).

## Evidence + match decision

Robinson Hall (1937 WPA Rustic), 118 Main St, Robinson. Photos not digitized;
Section 7 + Text-PDF photos/sketch viewed: ashlar granite fieldstone auditorium
40x90ft clear span, bowstring truss roof, facade on east end, centered entry
(former French doors), boarded multi-lite wood windows in concrete frames,
concrete vertical stripes in sets of three above front windows, centered 1936
sandstone block; fire hall/jail block west end 1937 (garage door west, barred
jail window south), stage addition 1942 north side shed roof four multi-lite
windows, Senior Center 1983 NW concrete block shed roof. South windows grouped
singly/pairs/even three.

Chosen GERS `deccd7ad-bbe5-45df-b900-c41d965aff0d` v4, score 90.0, 0.0m from
NRHP point, 709.4m2, sources ['Microsoft ML Buildings']. Identity: certain: point-in-footprint 709m2, four-block plan matches sketch map (auditorium E, stage N, fire hall/jail W, senior NW).
Anchor = footprint ring vertex-mean (-99.7816667, 47.1429202), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 8.2m. Auditorium eave 6.4m/bowstring crown 8.2m from photos; Overture height 3.34m is mean. Clear span 40x90ft in 29x13.4m main block.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

granite fieldstone colour/texture + wall factor, 6-facet bowstring roof with stepped stone gable ends, boarded multi-lite front windows in concrete frames, south single/pair/three grouping, larger concrete stripes + 1936 block.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
