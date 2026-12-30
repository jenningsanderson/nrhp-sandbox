---
nrhp_ref: '93000451'
nrhp_refs_all:
- '93000451'
name: Imperial Garage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 212 SW. Fourth Ave.
gers_id: 62bea653-73f6-422c-93ee-6878e3eed7b7
status: finished
publishable: true
held_reason: null
lon: -122.67439195714284
lat: 45.5214816
eave_height_m: 17.4
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000451.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000451.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000451
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **publishable | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/93000451.py
model_file: models/oregon/multnomah/models-by-gers/62bea653-73f6-422c-93ee-6878e3eed7b7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67439195714284
  lat: 45.5214816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000041fe881524ab5ec0a7069acfb9c24640a13da8d521ab5ec0c61a892bc2c2464018eab0c22dab5ec03476d377c8c246409bf342f02eab5ec0b9669714c4c24640ed4a260230ab5ec0aa21bb1cc0c2464050b05af429ab5ec0a5fa29e9bcc2464041fe881524ab5ec0a7069acfb9c24640
  bbox:
  - -122.6748052
  - 45.5212955
  - -122.6739401
  - 45.5217428
  index_anchor_offset_m: 4.42
---

# 93000451 — Imperial Garage

212 SW. Fourth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `62bea653-73f6-422c-93ee-6878e3eed7b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000451.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000451 Imperial Garage, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/93000451-Text.pdf`, `93000451-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: SUBSTITUTE: nomination Text PDF not digitized stub; form from nomination Photos 1992 (N/E/S elevations, looking SW/NW/W/S) + queue Overture h19.9 5 floors footprint 1840m2; concrete garage block regular industrial sash bays, parapet

Model: bespoke script `pipeline/manual/93000451.py`, rooted in Overture footprint
62bea653-73f6-422c-93ee-6878e3eed7b7 (1840 m2, Overture height 19.9 m, 5 floors,
match score 55.0). Eave 17.4 m, total 18.2 m, roof
flat, front azimuth 45 deg. Features coded explicitly in the
script from the evidence above (porch/columns/bays/dormers/chimneys/bands/
parapet/crest/awning/balconies as documented). No generic generator, no photo
textures; inference labelled in gaps.

Iterations: render1 (render1) compared with nomination photos.
Largest discrepancy: front-edge selection chose the longest edge within 60 deg
of the front azimuth, putting porch/bay/crest features on a side elevation for
short-front houses, and a few height/azimuth calls (Holmes piazza front,
Honeyman warehouse height, Jantzen sawtooth tone, Imperial Garage azimuth).
Fix applied before render2: front edge = closest-azimuth edge (tie: longest),
plus those per-building corrections. Render2 (render2) re-checked
against photos; remaining differences are footprint mismatch (if held above),
fine ornament simplification, and unseen-elevation inference.

Gaps: Nomination text not digitized; stories/materials inferred from photos + Overture height/floors, labelled substitute; Unseen elevations inferred

Files: packet `models/oregon/by-gers/62bea653-73f6-422c-93ee-6878e3eed7b7/` (model.gltf, 495935 bytes,
sha256 0df5ba8d4c0c6176..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/93000451.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Text PDF is a not-digitized stub (substitute labelled); nomination Photos viewed and render2 compared; Section 7 unavailable, form from photos + Overture height/floors.
Largest discrepancy fix: substitute-photo garage openings/pilasters missing; added large vehicle openings, industrial sash panels and parapet band (nomination text stub, substitute labelled); length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
