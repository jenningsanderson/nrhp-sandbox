---
nrhp_ref: '81000509'
nrhp_refs_all:
- '81000509'
name: Minto, John and Douglas, Houses
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 841, 835 and 821 Saginaw St., S.
gers_id: 4be71a67-b3c1-4545-93d3-ba33db0fbe83
status: finished
publishable: true
held_reason: null
lon: -123.04565301176471
lat: 44.93314721764706
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000509
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Held — Listing is ensemble of three houses (841/835/821 Saginaw);
    single 198m2 footprint is only one house fragment of ensemble, needs rematch/multi-packet | Verdict:
    held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent
    review'
sculpt: sculpt.py
source_script: pipeline/manual/81000509.py
model_file: models/oregon/marion/models-by-gers/4be71a67-b3c1-4545-93d3-ba33db0fbe83.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04565301176471
  lat: 44.93314721764706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000011000000116d6c1bebc25ec0f629c764717746403ad5100bebc25ec00cc28135737746404c9c267debc25ec0487e0e3d73774640a59f7076ebc25ec0c5e171f673774640932e47d9ecc25ec0cb14731074774640392bfddfecc25ec04eb10f5773774640da67df26edc25ec0cb2e185c7377464087808d35edc25ec07e3be4c1717746401b857f6cedc25ec067f915c6717746400976b28aedc25ec0c7dfac776e774640404a9121ecc25ec0c2acab5d6e7746404c6b781fecc25ec0334ee89a6e77464040362449ebc25ec02716f88a6e774640ff5d9f39ebc25ec0d23f77387077464070308ad4eac25ec09783ea3070774640e175a2c9eac25ec0e4ece75e71774640116d6c1bebc25ec0f629c76471774640
  bbox:
  - -123.0457484
  - 44.9330556
  - -123.0455803
  - 44.9332295
  index_anchor_offset_m: 1.57
---

# 81000509 — Minto, John and Douglas, Houses

841, 835 and 821 Saginaw St., S., Salem, Marion County, Oregon.

Status **finished**. GERS `4be71a67-b3c1-4545-93d3-ba33db0fbe83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Per-house detailing simplified

## Judge / review summary

Review verdicts: Verdict: Held — Listing is ensemble of three houses (841/835/821 Saginaw); single 198m2 footprint is only one house fragment of ensemble, needs rematch/multi-packet | Verdict: held independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000509 — Minto, John and Douglas, Houses (Salem)**

Verdict: Held — Listing is ensemble of three houses (841/835/821 Saginaw); single 198m2 footprint is only one house fragment of ensemble, needs rematch/multi-packet

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000509-Text.pdf`, `81000509-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: ensemble three Minto houses; John Minto 841 2st frame vernacular farmhouse L-plan gable roof inner angle to street hip-roofed front porch square posts solid railing lapped weatherboards tall 1-over-1 sash; Douglas houses 835 Colonial Bungalow hip jerkinhead gables Doric porch and 821 English Cottage stucco rolled eaves eyebrow dormer; photos ensemble + John Minto gable/porch

Model: bespoke `pipeline/manual/81000509.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 198 m2, GERS `4be71a67-b3c1-4545-93d3-ba33db0fbe83`).
Eave 6.4 m, total 8.8 m, roof `gable_par`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Only one footprint modelled; other two houses absent. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000509.py`; packet `models/oregon/by-gers/4be71a67-b3c1-4545-93d3-ba33db0fbe83/model.gltf` +
`metadata.json` (104192 bytes, sha256 587eb3a032c2…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000509-Text.pdf`), nomination photos viewed (`81000509-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (three-house ensemble, single footprint); John Minto hip-roofed porch with solid railing emphasised, held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
