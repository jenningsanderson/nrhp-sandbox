---
nrhp_ref: '85002984'
name: Hettinger County Courthouse
state: north-dakota
county: Hettinger
city: Mott
address: 336 Pacific St.
gers_id: 9a5c92a4-2495-4043-8c73-c3b87242d1df
status: finished
held_reason: null
lon: -102.32909717999999
lat: 46.37477928
eave_height_m: 15.5
total_height_m: 16.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002984.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002984.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002984
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -102.32909717999999
  lat: 46.37477928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004cf6741a0e9559c04a343795fb2f47401a4927b7129559c03efc4685fb2f474097af26aa129559c077b7578bf42f474094bcdf0d0e9559c083ef479bf42f47404cf6741a0e9559c04a343795fb2f4740
  bbox:
  - -102.3292673
  - 46.3746504
  - -102.3289828
  - 46.3748652
publishable: true
---

# 85002984 — Hettinger County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Hettinger County Courthouse (1934), 336 Pacific St, Mott. Section 7 + Photo 10 viewed: generally rectangular 3 stories + raised basement, light Hebron brick + Kasota limestone, flat roof, windows/spandrels equal width vertical emphasis, projecting 2-story corner bays stepped profile, limestone framing outer window banks + entrance, central window bank/stair shaft front (north), Art Deco/Moderne piers.
Match: score 39.1 margin, 0.9m, footprint 21.9x23.7m courthouse block.
Chosen GERS `9a5c92a4-2495-4043-8c73-c3b87242d1df` v2, score 39.1, 0.9m from
NRHP point, 512.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.32909717999999, 46.37477928), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 15.5m, total 16.3m. Eave 15.5m from photo (basement+3 tall stories); Overture height 8.81m mean rejected.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Window/spandrel strips widened and segmented per floor with spandrel bands and piers; projecting stepped corner bays made to protrude and step; limestone entrance framing and central stair bank strengthened; dark glazing against light Hebron brick explicit; centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
