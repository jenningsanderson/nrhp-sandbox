---
nrhp_ref: '01000732'
name: Dickerman, Jerry E., House
state: vermont
county: Orleans
city: Newport
address: 36 Field Ave.
gers_id: 63893fe7-483d-4a44-b200-65d4a695322d
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Two-pitch mansard
  is correct in intent but renders as a jumbled silhouette with cream triangular patches and crowded dormers
  on the side slopes (az0/270), a detail regression from the clean stage-3 hip even though the section
  is now mansard-like; front bays/pavilion are much improved, but rear-wing ground-floor fenestration
  is still incomplete on the south face and porch is a flat slab vs the low mansard porch roof in photo
  3.
lon: -72.21000537
lat: 44.93605754
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000732.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000732.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000732
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Two-pitch mansard
    is correct in intent but renders as a jumbled silhouette with cream triangular patches and crowded
    dormers on the side slopes (az0/270), a detail regression from the clean stage-3 hip even though the
    section is now mansard-like; front bays/pavilion are much improved, but rear-wing ground-floor fenestration
    is still incomplete on the south face and porch is a flat slab vs the low mansard porch roof in photo
    3.
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.21000537
  lat: 44.93605754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d25048d7710d52c0e89f85a9d27746407259e086730d52c0c4b5357dd177464090190346720d52c07f43f2dfcd77464049fdab7d700d52c04325091dcf77464079985187700d52c072d7b738cf77464014048f6f6f0d52c0bfb67efacf774640cd542d8e6f0d52c0368bbc51d07746401bf5108d6e0d52c00cf26904d17746403e833c716f0d52c07069eb96d3774640312b6fa2710d52c0ac2bb011d2774640d25048d7710d52c0e89f85a9d2774640
  bbox:
  - -72.2101762
  - 44.9359703
  - -72.2098725
  - 44.9361447
publishable: false
---

# 01000732 — Dickerman, Jerry E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- c.1875 2.5-story wood-frame clapboard Second Empire, 3x2-bay main block, mansard roof with flared eaves, denticulated cornice, two gable dormers per slope with segmental-arch 2/1 sash.
- 2.5-story gambrel-roof central pavilion with bargeboard, round-arch window, paired 1/1 below, one-bay mansard front porch, double door with round-arch windows.
- Two-story trapezoidal bay windows flank pavilion, each floor mansard-capped; contemporaneous 2-story hipped-roof rear wing 4x3 bays with north/south porches. Photos 2-3 front, 5-7 wing/sides.

## Match decision

Chosen 63893fe7 score52 name Jerry E. Dickerman House dist4.3m; rejected nearer 9ba52f5d (3.5m, unnamed rectangle) as neighbouring tenement and 609de45c as Goodrich-side block. Anchor = footprint ring vertex-mean (-72.21000537, 44.93605754), never the
NRHP point (-72.21012683199996, 44.93614135000007). Identity: confident (name match, 4.3m; nearer unnamed candidate rejected).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.6m from 2.5-story mansard main block in photos; Overture height 5.80m rejected as under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Mansard rebuilt two-pitch (steep lower slope, shallow upper hip, flared eave band) with segmental-arch gable dormers two per slope; trapezoidal three-window front bays (front + angled sash, floor band, mansard caps); central pavilion deepened to 2.7 m with two-pitch gambrel, paired arch sash and closed porch railing; main-block sides paired sash, rear wing 4x3-bay fenestration on all faces.
Regression check: regular window/bay rhythm retained, no silhouette detail invented beyond nomination text/photos; candidate.gltf == rounds/stage-5.gltf (cmp-verified), rendered with pipeline/render_gltf_png.py. Quality verdict remains PENDING independent re-judge; no self-score.
