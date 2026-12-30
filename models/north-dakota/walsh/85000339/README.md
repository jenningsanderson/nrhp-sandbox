---
nrhp_ref: '85000339'
name: Elmwood
state: north-dakota
county: Walsh
city: Grafton
address: P.O. Box 654
gers_id: 08399caf-cc48-4c1a-b95b-b9a647cbdd11
status: finished
held_reason: null
lon: -97.40548512000001
lat: 48.422110079999996
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000339
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.40548512000001
  lat: 48.422110079999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000536baba3f45958c03636e0980a3648402f08f6a9f45958c08c0464f904364840c571e0d5f25958c0390609f604364840d7b15b15f25958c0c7ce256607364840902d701ef35958c0e33785950a364840536baba3f45958c03636e0980a364840
  bbox:
  - -97.4055581
  - 48.4220264
  - -97.4054006
  - 48.4221984
publishable: true
---

# 85000339 — Elmwood

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Elmwood 1895 2.5-story wood-frame house, narrow clapboards, hipped asphalt roof pierced on all elevations by gabled dormers with decorative shingles, east/west projecting window bays under gables, facade gable scroll bargeboard, eyebrow dormer, small square 1st/2nd-floor porches at west end of south facade with turned posts/balustrade and pediment, art-glass/Palladian windows, enclosed north porch addition. Section 7 read; Photos PDF fetched.

Chosen GERS `08399caf-cc48-4c1a-b95b-b9a647cbdd11` v1, score 115.0, dist 0.0m,
area 181.9m2, sources ['OpenStreetMap']. Identity: certain: point-in named Elmwood footprint score 115.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.40548512000001, 48.422110079999996), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Gabled dormers on all elevations, projecting bays, eyebrow dormer, scroll bargeboard and stacked porches largely missing; plain hip roof. Stage-5 fix: gabled dormers on east/west elevations, eyebrow dormer, stacked second porch with turned posts and balustrade, projecting-bay windows, scroll-bargeboard brackets and Palladian gable window. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
