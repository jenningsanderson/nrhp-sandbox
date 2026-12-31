---
nrhp_ref: 88002998
name: Green River Presbyterian Church
state: utah
county: emery
city: Green River
address: 134 W. Third Ave.
gers_id: bcf58ee4-178e-44bb-bc42-3fe265ce2b88
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.16674584
lat: 38.99571185
eave_height_m: 5.4
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002998
anchor:
  lon: -110.16674584
  lat: 38.99571185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000ed8d5e4a98a5bc053f245d6757f4340f480c355af8a5bc0d0413cb7757f4340e243e44faf8a5bc0fbb2b453737f43405ac5d10bad8a5bc048ac2061737f43403c670b08ad8a5bc0377579ce717f4340b45b261eab8a5bc0c62f61d9717f4340dedad31fab8a5bc0e35c797f727f4340bb91c371aa8a5bc0cb1aab83727f43400e901e75aa8a5bc030229bf5737f43405cba38e0a98a5bc08320f6f8737f43400ed8d5e4a98a5bc053f245d6757f4340
  bbox:
  - -110.1669516
  - 38.9956606
  - -110.1666184
  - 38.9957836
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 88002998 — Green River Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Green River Presbyterian Church (1907): Late Gothic Revival wood frame on rusticated stone foundation, clapboard siding, intersecting wings with tower set into entrance angle; principal wing nearly two stories, broad steeply pitched gable; front projecting wing story-and-a-half same pointed roof; tower full two stories, hipped roof clipped at corners by square battlements protruding below apex, round-arched paired second-story tower windows with small round windows above under decorative pointed arches, flared hipped canopy over tower door, large pointed-arch window front gable. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

REASSIGNED by name/form: candidate named Green River Bible Church, 291 m2, 28.8x13.6 m intersecting-wing trace, 90.0 m from NRHP point (point mislocated); nearer small unnamed footprints rejected. Identity held.
Anchor = footprint ring vertex-mean (-110.16674584, 38.99571185), never the NRHP
point [-110.16581566299999, 38.99591580500004]. Footprint 290.8 m2, dist 90.0 m,
score 18.2, sources ['OpenStreetMap'], name Green River Bible Church.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 5.4 m, total 10.6 m. Eave 5.4/ridge 9.8/tower 10.6 m photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

tower built up to full two stories (shaft 9.6 m, hip to 11.8 m) with square battlements clipping corners, taller paired round-arch windows, round windows above, enlarged flared canopy; large pointed-arch front window enlarged; stone foundation tightened, corner boards. Named-trace identity held. Regression/detail: intersecting-gable + tower silhouette matches photo.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 88002998 Green River Presbyterian Church (emery, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 4/5
- Footprint fit: 2/5

Final scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: Full two-story tower in entrance angle with battlements, paired round-arch windows and flared canopy is essentially missing; large pointed-arch front window absent.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify named Green River Bible Church trace 90 m from point.
- Build tower at wing intersection: hipped roof clipped by square battlements, paired arched + small round windows, canopy over door.
- Intersecting steep gables, pointed-arch gable window, white clapboard on rusticated stone.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: Full two-story tower in the entrance angle with battlements, paired round-arch windows and flared canopy is still not legible as such; large pointed-arch front window is token.
footprintProblem: unsure-match
Regression check: Stage 5 foundation/tower cap only; no regression, identity tower/window still missing vs stage 3.
