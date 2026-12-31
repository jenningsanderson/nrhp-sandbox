---
nrhp_ref: '99000274'
name: South Junior High School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1224 Walnut St.
gers_id: 8f2f99f5-1f87-461a-a9f9-7cae76079447
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Oversize 3677m2
  additions footprint; central roof block instead of documented twin Collegiate Gothic entrance towers.
lon: -97.03251636
lat: 47.90921463
eave_height_m: 9.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000274
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Oversize 3677m2
    additions footprint; central roof block instead of documented twin Collegiate Gothic entrance towers.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.03251636
  lat: 47.90921463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000c5e4fcf164258c04a592b7f63f44740f6bd3c531e4258c097aebbd463f44740df9277691e4258c0fdb8a23957f44740f43d7eca0c4258c0eba9d55757f44740be41c5820c4258c0764f1e166af447402b210ec8144258c0edc737256af44740253328e4144258c003379c4363f4474033631b02114258c0f1f9bc3d63f44740e597c118114258c024f25d4a5df447406578a2da164258c000d4c3865df447400c5e4fcf164258c04a592b7f63f44740
  bbox:
  - -97.0331062
  - 47.9089119
  - -97.0320136
  - 47.9094893
publishable: false
---

# 99000274 — South Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

South Junior High 2-story U-shaped 208x120ft Collegiate Gothic brick flat composition roof parapets, rear light court; text read. Footprint includes later additions.

Chosen GERS `8f2f99f5-1f87-461a-a9f9-7cae76079447` v2, area 3676.9m2, score 34.9, dist 5.1m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.1m'].
Identity: held: footprint 3677m2 larger than 208x120ft original, additions included. Status: held.
Anchor = footprint ring vertex-mean (-97.03251636, 47.90921463), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.0m, total 10.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.0: "2-story U-shaped Collegiate Gothic school collapses into a flat pancake slab on oversize additions footprint." Stage-5 fix in `sculpt.py` `refine()`: U-shaped school massing raised over the additions footprint: front and two side wings at full 2-story-plus-parapet height around a recessed court, central Collegiate Gothic entrance tower with tall arched openings, corner pavilions, and three regular rows of larger classroom windows (additions footprint unchanged, still flagged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
