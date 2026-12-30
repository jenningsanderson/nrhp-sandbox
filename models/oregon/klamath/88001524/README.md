---
nrhp_ref: '88001524'
nrhp_refs_all:
- '88001524'
name: Valley Hospital
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 405 Pine St.
gers_id: 757ca535-1eab-4e03-a41d-ad25665554a2
status: held
publishable: false
held_reason: Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley Convalescent
  Hotel explicitly excluded in Sec7, needs rematch
lon: -121.7849154
lat: 42.2242765
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001524
quality:
  verdict: held
  held_reason: Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley
    Convalescent Hotel explicitly excluded in Sec7, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/88001524.py
model_file: models/oregon/klamath/models-by-gers/757ca535-1eab-4e03-a41d-ad25665554a2.gltf
index: models/oregon/klamath/index.yaml
---

# 88001524 — Valley Hospital

405 Pine St., Klamath Falls, Klamath County, Oregon.

Status **held** — held: Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley Convalescent Hotel explicitly excluded in Sec7, needs rematch. GERS `757ca535-1eab-4e03-a41d-ad25665554a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001524.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001524 — Valley Hospital (Klamath Falls)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Valley Hospital 3st red brick buff trim, two 3st units +1st arcade connector, quoins corbelled cornice pediment entries fanlights; photo brick arcade front

Model: bespoke `pipeline/manual/88001524.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 1352 m2, GERS `757ca535-1eab-4e03-a41d-ad25665554a2`).
Eave 10.2 m, total 11.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,3.4,3.75,'trim',0.15); band2(b,6.8,7.15,'trim',0.15)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88001524.py`; packet `models/oregon/by-gers/757ca535-1eab-4e03-a41d-ad25665554a2/model.gltf` +
`metadata.json` (1168985 bytes, sha256 b9460849292a…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: DEMOTED by reviewer; arcade arches added to 1-story connector front, cornice emphasised, azimuth to Pine St front. Regenerated bespoke script; render3: render3. Verdict: HELD (demoted by reviewer, footprint contradicts nomination).
