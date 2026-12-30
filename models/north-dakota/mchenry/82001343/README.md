---
nrhp_ref: '82001343'
name: Hotel Berry
state: north-dakota
county: McHenry
city: Velva
address: 100 W. Central Ave.
gers_id: 0f2e79ec-bf8f-4ce7-b108-90ad40aad16b
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Six-by-four-bay
  rhythm and canted corner entrance still not clearly legible; one long wall near-blank; identity assumptive/rival.
lon: -100.93215512
lat: 48.06014942
eave_height_m: 10.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001343
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Six-by-four-bay
    rhythm and canted corner entrance still not clearly legible; one long wall near-blank; identity assumptive/rival.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.93215512
  lat: 48.06014942
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3bcc799a63b59c0f112f7b3b307484008a23891aa3b59c00f266a0eb50748409714692cab3b59c046bb65e2b107484087cf8c34a73b59c0bd67c988b0074840c3bcc799a63b59c0f112f7b3b3074840
  bbox:
  - -100.9323226
  - 48.0600749
  - -100.9320435
  - 48.0602129
publishable: false
---

# 82001343 — Hotel Berry

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Three-story six-by-four-bay rectangular brick hotel fronting two streets; hard-brick front facades divided by pilasters (three east, four south), brick corbelling, stone lintels/flat jack arches upper, large single-pane first-floor windows with stained/leaded transoms, decorative wood cornice on brackets at parapet, four brick chimneys, sandstone foundation, canted main entrance SE corner behind square brick column. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `0f2e79ec-bf8f-4ce7-b108-90ad40aad16b` v1, score 32.2, dist 7.8m,
area 206.7m2, sources ['OpenStreetMap']. Identity: held assumptive nearest: 206.7m2 18.6x11.0m footprint 7.8m from point; six-by-four bay hotel form converges, rival footprint NE noted.
Status: held pending judge. Held: assumptive nearest <=25m (7.8m, score 32.2 <34); rival 223.3m2 at 10.5m.
Anchor = footprint ring vertex-mean (-100.93215512, 48.06014942), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.8m, total 11.6m. Eave 10.8m three stories; parapet/cornice total 11.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Pilasters on south and east facades, denser cornice brackets with cap band, stained/leaded transom bands with dividers over first-floor windows, canted SE corner entrance prism with diagonal door (protruding column removed) and steps. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
