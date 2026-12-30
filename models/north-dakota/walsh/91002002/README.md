---
nrhp_ref: '91002002'
name: Minto School
state: north-dakota
county: Walsh
city: Minto
address: Jct. of Major Ave. and Third St.
gers_id: 661b74a3-fdaa-4de1-ba9f-3d40f40ab4fb
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Buff brick/dormers/raised
  basement improved; central arched entry on far facade barely legible.
lon: -97.37374023076924
lat: 48.29333032307692
eave_height_m: 8.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91002002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91002002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91002002
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Buff brick/dormers/raised
    basement improved; central arched entry on far facade barely legible.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.37374023076924
  lat: 48.29333032307692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000fe54cb8ced5758c0ffe5fffa8d2548409e35898bed5758c00034efdd8b2548400976b28aed5758c0bf4a992f8a2548409f0a13a1ec5758c0540a70308a2548403febd09fec5758c079a40bfb8725484017bdaebae95758c037e38ffd8725484077dcf0bbe95758c01349f4328a254840e8f692c6e85758c03cc8a1348a254840dcd5abc8e85758c07c6308008e2548406bbb09bee95758c0e7a331ff8d254840351b75bee95758c08d8642ba8e25484028a902a4ec5758c0cf47beb78e2548405d4997a3ec5758c094a5d6fb8d254840fe54cb8ced5758c0ffe5fffa8d254840
  bbox:
  - -97.3738739
  - 48.2932123
  - -97.3735825
  - 48.2934182
publishable: false
---

# 91002002 — Minto School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Minto School 1895 2.5-story buff brick, 62x70ft, raised basement face brick, American bond, hipped asphalt roof, shed-roofed dormers facing four cardinal directions, original 4/4 wood windows, rear additions/Quonset gymnasium excluded, faces east. Section 7 read; Photos PDF fetched.

Chosen GERS `661b74a3-fdaa-4de1-ba9f-3d40f40ab4fb` v1, score 31.8, dist 8.2m,
area 408.7m2, sources ['OpenStreetMap']. Identity: reassigned: 409m2 footprint matches 62x70ft school; top 55m2 fragment rejected; held.
Status: held pending judge. Held: reassignment by 62x70ft size (small top candidate rejected), held.
Anchor = footprint ring vertex-mean (-97.37374023076924, 48.29333032307692), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 12.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Central arched entry, shed dormers on four sides and raised-basement articulation missing/weak; buff brick beige. Stage-5 fix: buff brick via baseColorFactor, dormers on all four roof sides, projecting arched central entry, raised-basement band with basement windows and entrance stair. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
