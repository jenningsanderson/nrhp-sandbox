---
nrhp_ref: 15000847
name: Guard, J.B., House
state: hawaii
county: Honolulu
city: Honolulu
address: 305A Portlock Rd.
gers_id: 161111e6-1d18-4100-b57d-f056a26713ee
status: held
held_reason: "merged footprint incl garage/lanais; split approximate"
footprint_problem: too-big
lon: -157.708693625
lat: 21.275690299999997
eave_height_m: 3.1
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000847
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3, openings_bays: 3.5, features: 3, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "merged footprint incl garage/lanais; split approximate"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.708693625
  lat: 21.275690299999997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000045bc75feadb663c089bbd5ce8b46354080780206aeb663c0822678f98c463540522b4cdfabb663c0049dff0d90463540cfd66608acb663c078fd3850964635400a06216aacb663c0f5c2f8c49546354084ba48a1acb663c0fc9419259e4635408c0c175eaeb663c021d390a79b463540cba88d45aeb663c059b043eb974635400fd4298faeb663c041e43e8397463540e2186e65aeb663c02d8c3e309146354062bb7b80aeb663c06e1fa80991463540390ebc5aaeb663c0d6fcf84b8b46354045bc75feadb663c089bbd5ce8b463540
  bbox: [-157.7088085, 21.275563, -157.7084805, 21.2758506]
publishable: false
---

# 15000847 - Guard, J.B., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (judge fix round, = candidate, pending re-judge). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict PENDING-JUDGE.

## Evidence

One-story Dickey house: steep double-pitch hipped wood-shake roof (upper 10/12, lower 6/12, transition 3.5ft from rafter ends), L roof over garage/breezeway/kitchen/living/open lanai/guest, separate hip master, flat enclosed-lanai roof ocean side, white stucco CMU, patterned masonry grillwork, chimney art-deco fluted cap. Photos viewed: rear ocean elevation + courtyard (shake roof, white walls, sliders).

## Match decision

Chosen 161111e6 score37.7, 2.3m, 706.6m2 ML - merged roof outline incl garage/breezeway/lanais, L-shaped matching nomination. Oversize vs enclosed floor area explained by roof/lanai coverage; flagged merged.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.

## Palette / heights

Wall [0.94, 0.92, 0.87, 1], roof [0.56, 0.47, 0.38, 1], accent [0.3, 0.26, 0.22, 1], texture
stucco. Eave 3.1 m, total 6.4 m.

## Gaps

merged ML roof footprint incl garage/lanais; internal split approximate. Footprint problem: merged-roof.

## Judge round (stage 3) and stage-5 fix

Independent judge: mean 3.00, HELD. Largest discrepancy: facade treatment —
oversized black X-muntin sliders and grill panels on a merged prism instead
of the white-walled, recessed-lanai, garage-breezeway composition; flat
enclosed-lanai roof missing. Full review in JUDGE.md (intact).

Stage 5 (pending independent re-judge; no new verdict/score set): sliders
shrunk to photo scale (1.55 m) with pale trim-mat masonry grill panels
between them on mostly white stucco; breezeway/open-lanai notch carved into
the long wall under the continuous roof, with mouth columns, floor slab and
entry sliders on the recessed back wall; garage bay kept at the east end
with grill panel beside it; ocean enclosed lanai given its nearly flat roof
with parapet lip (main hip now starts east of it); eaves deepened and the
double-pitch break sharpened (shallow lower skirt, steep upper hip); chimney
enlarged with stepped art-deco fluted-corner cap; panelization/X-muntin look
removed; shake tone lightened. FOOTPRINTS/GERS unchanged (merged roof
outline incl. garage/lanais). Regression pass: openings regular, silhouette
vs Section 7/photos checked, no complexity without evidence. Build verified
`uv run python sculpt.py` exit 0; render viewed; saved rounds/stage-5.gltf.
