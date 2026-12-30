---
nrhp_ref: '82003736'
nrhp_refs_all:
- '82003736'
name: Queen of Angels Priory
state: oregon
county: Marion
county_slug: marion
city: Mount Angel
address: 840 S. Main St.
gers_id: 19541ce6-e8e1-4d81-bc35-2325aa3ef37f
status: finished
publishable: true
held_reason: null
lon: -122.8006405
lat: 45.06264013265306
eave_height_m: 13.2
total_height_m: 21.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003736
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 2311m2/58x107m spans whole priory complex
    beyond 37x120ft main block + U wings; modelled on footprint, needs rematch | Verdict: HELD after independent
    review. independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent
    review'
sculpt: sculpt.py
source_script: pipeline/manual/82003736.py
model_file: models/oregon/marion/models-by-gers/19541ce6-e8e1-4d81-bc35-2325aa3ef37f.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.8006405
  lat: 45.06264013265306
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000031000000d86e714342b35ec00bfb2c85f6874640378eb34442b35ec01df68c8ef5874640c1ea234b41b35ec0f376df8cf5874640ea69d14c41b35ec0dc685b28f487464056ad968540b35ec0b3e9ad26f48746402c2ee98340b35ec0c4c43071f587464065451ed239b35ec04d4c1762f5874640b32781cd39b35ec02708686cf9874640a5f4f1753eb35ec0b6c24f77f987464010351b753eb35ec086240e34fa8746402ede34223db35ec0c7e58931fa874640b1602c1d3db35ec0a730009efe874640100aa58a3db35ec03cf0d69efe874640876bb5873db35ec0d0ebf4280188464005aadac93bb35ec0e82dc32401884640c4d155ba3bb35ec0644cb0ee0e8846401ec4ce143ab35ec07b8e7eea0e8846408904f8133ab35ec0dad836d60f884640130544d238b35ec087dadbd20f88464066039fd538b35ec065c8b1f50c88464073e5a21037b35ec011ca56f20c8846403729160937b35ec0ae8f98ea13884640ad53403539b35ec02b0da1ef138846404213173639b35ec05bd9f456138846404d5f741e3ab35ec08558a2581388464083ff081e3ab35ec0c6a354c2138846406511d43a3bb35ec085e2d8c413884640fad0aa3b3bb35ec07920b248138846408e452e933cb35ec0cc1e0d4c13884640c3e5c2923cb35ec01f03c30314884640b05af4a93eb35ec008c1f40714884640981826ae3eb35ec051ad742d10884640222ddf443eb35ec0bced9d2c10884640752b3a483eb35ec0293a37120d884640c89cc2a53eb35ec0293a37120d884640451acbaa3eb35ec0136635b80888464081632a583eb35ec07fa65eb708884640d461855b3eb35ec0e51b1bcb058846404531d4bc3eb35ec07adbf1cb058846408d0e48c23eb35ec088258a350188464028edb2043eb35ec05fa6dc3301884640b18ba2073eb35ec09b2622b2fe87464091d6187442b35ec0952133bcfe874640d8b38c7942b35ec0506d7022fa874640fcd1263d42b35ec0506d7022fa874640f0b03f3f42b35ec07b96314ff8874640de87cd1143b35ec0a515df50f8874640d266e61343b35ec0347ada86f6874640d86e714342b35ec00bfb2c85f6874640
  bbox:
  - -122.8009691
  - 45.0621384
  - -122.8002341
  - 45.0631113
  index_anchor_offset_m: 3.13
---

# 82003736 — Queen of Angels Priory

840 S. Main St., Mount Angel, Marion County, Oregon.

Status **finished**. GERS `19541ce6-e8e1-4d81-bc35-2325aa3ef37f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003736.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Main/wings massing simplified; footprint-fit borderline 2.5

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch | Verdict: HELD after independent review. independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003736 — Queen of Angels Priory (Mount Angel)**

Verdict: HELD — Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 4st brick convent 37x120ft high stuccoed basement, Mansard attic dormers, west front symmetrical 5 bays each side central hip pavilion, segmental 2nd/round-arch 3rd sash, porch deck, square louvered belfry spire cross, 1902/1913 U wings; photos historic west front + north/west

Model: bespoke `pipeline/manual/82003736.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 2311 m2, GERS `19541ce6-e8e1-4d81-bc35-2325aa3ef37f`).
Eave 13.5 m, total 16.5 m, roof `flat`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.
Footprint mismatch: footprint-merged-complex — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/82003736.py`; packet `models/oregon/by-gers/19541ce6-e8e1-4d81-bc35-2325aa3ef37f/model.gltf` +
`metadata.json` (1473262 bytes, sha256 2f1ac372e6906143…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 2311m2/58x107m spans whole priory complex beyond 37x120ft main block + U wings; modelled on footprint, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Section 7/photo: Mansard attic with dormers and a louvered belfry spire, not a flat roof; roof rebuilt as footprint hip (Mansard read) and belfry spire shortened from 24.5 m. Still held (complex footprint).

Regenerated from bespoke `pipeline/manual/82003736.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
