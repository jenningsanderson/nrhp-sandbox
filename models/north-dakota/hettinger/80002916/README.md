---
nrhp_ref: '80002916'
name: Hill, Dr. S. W., Drug Store
state: north-dakota
county: Hettinger
city: Regent
address: Off ND 21
gers_id: 51252b87-c667-43fe-be33-a21c0e6cf455
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; False-front facade,
  display windows and upper windows now read, but merged museum-complex footprint and assumptive placement
  fail fit; roof still heavy behind parapet.
lon: -102.55528788333334
lat: 46.422447049999995
eave_height_m: 7.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002916
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; False-front facade,
    display windows and upper windows now read, but merged museum-complex footprint and assumptive placement
    fail fit; roof still heavy behind parapet.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.55528788333334
  lat: 46.422447049999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000002073afdd87a359c0097140a61036474012a5187b8aa359c0d736209d153647403c80eac48aa359c05a71602816364740fae648788ca359c0074b2b7414364740a839799189a359c0b74a0bf20e3647402073afdd87a359c0097140a610364740
  bbox:
  - -102.5554486
  - 46.4223311
  - -102.5551676
  - 46.4225512
publishable: false
---

# 80002916 — Hill, Dr. S. W., Drug Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Dr S W Hill Drug Store (1910), Regent. Section 7 + Photo 1 viewed: 2-story frame false-front facing Main St (south facade), tall display windows on low paneled wall 1st story, recessed slightly off-center main entry, second flush entry extreme east to 2nd-story doctor office, 4 evenly spaced 2nd-story windows in clapboard below flat parapeted roofline, cornice band, west double-sash 2nd-story front bay, rear 4 windows. Lot front 45ft.
Match: assumptive+merged: named Hettinger Co Historical Society footprint (museum complex) 12.3m, score 27.7; drugstore block modelled within merged outline, held.
Chosen GERS `51252b87-c667-43fe-be33-a21c0e6cf455` v1, score 27.7, 12.3m from
NRHP point, 228.2m2, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-102.55528788333334, 46.422447049999995), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 8.2m. Eave 7.2m/false front 8.2m from photo.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

False-front south facade made full-height with cornice band, stepped crest and corner pilasters; roof lowered and set behind the parapet; four evenly spaced second-story windows, tall display windows on paneled bulkheads, recessed main entry and east office entry clarified. Merged museum-complex footprint trap remains as judged; centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
