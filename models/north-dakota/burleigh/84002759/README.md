---
nrhp_ref: '84002759'
name: Van Horn Hotel
state: north-dakota
county: Burleigh
city: Bismarck
address: 114 N. 3rd St.
gers_id: 656156d5-33b6-41ee-89ca-f3d43f07f40f
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Oversize merged
  portion unchanged; pilasters/capitals now span fronts but windows sparse and dentil cornice/sign weak.
lon: -100.7882294
lat: 46.806171
eave_height_m: 14.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002759
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Oversize merged
    portion unchanged; pilasters/capitals now span fronts but windows sparse and dentil cornice/sign weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -100.7882294
  lat: 46.806171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e222f774753259c0d862b7cf2a67474075012f336c3259c02600ff942a67474064963d096c3259c0d74b530438674740003ca242753259c0ba32a83638674740a0336953753259c0c2bf081a33674740ee04fbaf733259c0f243a51133674740bf805eb8733259c09f1d705d31674740b875374f753259c04015376e3167474088f19a57753259c0e831ca332f6747401b82e3326e3259c0d6c6d8092f674740ebfd463b6e3259c07235b22b2d674740f964c570753259c084a0a3552d674740e222f774753259c0d862b7cf2a674740
  bbox:
  - -100.788419
  - 46.805987
  - -100.787844
  - 46.806403
publishable: false
---

# 84002759 — Van Horn Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Van Horn (Prince) Hotel: 4-story steel/concrete, tapestry Hebron brick, facade (east) + south pilasters with terra-cotta capitals as cornice supports, 1/1 double-hung brick-header openings, brick string course 1st/2nd, large fixed street panes ribbed transoms, dentil cornice, 1926 north wing matching. Photo viewed (facade+south 1919). Footprint 1702m2 oversize/merged; east portion modelled.

Chosen GERS `656156d5-33b6-41ee-89ca-f3d43f07f40f` v2, score 37.2, dist 2.8m,
area 1701.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: oversize/merged footprint dist 2.8m score 37.2; portion modelled, held.
Status: held pending judge. Held: footprint 1702m2 oversize vs hotel; east portion modelled, identity held.
Anchor = footprint ring vertex-mean (-100.7882294, 46.806171), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 14.6m, total 15.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): pilasters with terra-cotta capitals across east+south fronts, dentil cornice, vertical sign board and large street panes; windows no longer corner-only; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
