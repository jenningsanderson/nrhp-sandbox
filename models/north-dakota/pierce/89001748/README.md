---
nrhp_ref: '89001748'
name: US Post Office--Rugby
state: north-dakota
county: Pierce
city: Rugby
address: 205 SE. Second St.
gers_id: f874ae1e-80d9-4f79-8fb3-21c5dd2e22af
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Cupola, triple-hung
  windows and eagle disc enlarged, but E annex/footprint (1127 m2) still overwhelms the foursquare post
  office.
lon: -99.99411135
lat: 48.36953265
eave_height_m: 6.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001748
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Cupola, triple-hung
    windows and eagle disc enlarged, but E annex/footprint (1127 m2) still overwhelms the foursquare post
    office.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -99.99411135
  lat: 48.36953265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a0d513a7a4ff58c046b01644492f4840ed9458639aff58c046b01644492f4840ed9458639aff58c09bddff6c502f4840a0d513a7a4ff58c09bddff6c502f4840a0d513a7a4ff58c046b01644492f4840
  bbox:
  - -99.9944246
  - 48.3694234
  - -99.9937981
  - 48.3696419
publishable: false
---

# 89001748 — US Post Office--Rugby

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

US Post Office Rugby (1940, Louis Simon), 205 SE 2nd St, faces south.
Section 7 + Photos viewed: light tan matte brick American bond, poured concrete
foundation/window wells, triple-hung wood windows 3x2 lights each sash, limestone
moulded sills with tan limestone panels to grade, gray limestone lintel band ~30in
to coping, limestone coping; copper hip roof over lobby/service areas, flat
composition roof workroom, oversize faint-Moderne metal cupola, granite front
steps, original light standards/railings, eagle motif disc above entry (disc
only), foursquare plan L lobby S+E, dock extends north wall long axis N-S,
supermarket south across street. E portion of footprint modelled as low annex.

Chosen GERS `f874ae1e-80d9-4f79-8fb3-21c5dd2e22af` v2, score 14.0, 26.0m from
NRHP point, 1127.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: faces S, S of BN tracks, NE corner 2nd Ave/2nd St SE; no alternative footprint, but size exceeds foursquare nomination plan.
Anchor = footprint ring vertex-mean (-99.99411135, 48.36953265), never the NRHP point.
Status: held pending judge; held: identity assumptive + oversize: only footprint near point is 46.3x24.2m rectangle 26m S (score 14.0), likely PO merged with E annex/supermarket fabric; historic core modelled W/centre, E low annex flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.2m, total 10.4m. One story+basement eave 6.2m/hip 8.4m/cupola 10.4m from photos; Overture height 5.14m mean of merged rectangle.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

tan-brick wall factor, oversize Moderne cupola (base/drum/louvers/cap), lowered E annex, taller triple-hung windows with sash rails, enlarged eagle disc, thicker limestone band; footprint caveat unchanged.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
