---
nrhp_ref: '74000272'
name: Strong, Jedediah II, House
state: vermont
county: Windsor
city: Hartford
address: Clubhouse and Dewey's Mills Rds.
gers_id: 4d90b15b-2198-4ac9-9a08-ad4e66448403
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix verified:
  floating roof bridge replaced by walled gable-roofed hyphen, ell lowered to 1.5 stories with distinct
  clapboard section, brick relieving arches. Still held: ell roof oversized and complex sprawls, weak
  assumptive merged footprint (score 22.8).'
lon: -72.40028107333335
lat: 43.64565604
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000272
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix verified:
    floating roof bridge replaced by walled gable-roofed hyphen, ell lowered to 1.5 stories with distinct
    clapboard section, brick relieving arches. Still held: ell roof oversized and complex sprawls, weak
    assumptive merged footprint (score 22.8).'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 1.5
footprint_problem: assumptive match (score 22.8); merged footprint modelled as house+ell sub-blocks, flagged
sculpt: sculpt.py
anchor:
  lon: -72.40028107333335
  lat: 43.64565604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f000000d931642b9e1952c0e226fe83a3d24540eb40310d9e1952c07d47e8c2a3d24540bb6070cd9d1952c059857247a4d245401a69a9bc9d1952c0c4f3ad6aa4d2454068efe76f9d1952c064a3bd0ba5d24540df50f86c9d1952c076e09c11a5d24540982e69319d1952c016629a8ea5d24540c7b205299d1952c0b759619fa5d24540b6ebefb69c1952c069a2748ea6d24540275f1ad09c1952c04656c8a6a6d24540fd2488049d1952c0e67ba1dba6d24540f131b32a9d1952c0a5e83702a7d245409e8f7c6f9d1952c051460147a7d24540ebcd03b39d1952c0d4241d8aa7d2454026a199cc9d1952c0da571ea4a7d24540503750e09d1952c0398e69b7a7d2454074b10eec9d1952c05d0828c3a7d24540bb74dda59e1952c06e2b627da8d24540c6ee4cb29f1952c0e6c3584ba6d24540796baa389f1952c0b18284cda5d2454055617d4da01952c0599f1793a3d245405447d801a11952c04143a44ba4d245400690ebf0a11952c03cbab65ca2d24540fd7d10139e1952c032a8db7e9ed245401bb1602c9d1952c09639025da0d24540851964dc9e1952c0e95f3711a2d245402ca3ec889e1952c0d608b3bfa2d2454002243f879e1952c02a070ec3a2d24540a9f2e2699e1952c030682101a3d2454056dd7e549e1952c06b52c02ca3d24540d931642b9e1952c0e226fe83a3d24540
  bbox:
  - -72.4005091
  - 43.6454619
  - -72.4001901
  - 43.6457669
publishable: false
---

# 74000272 — Strong, Jedediah II, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story brick house three bays wide/five long, 30x42ft, gable roofs corrugated metal, rubble/granite foundation (Section 7).
- 1.5-story ell 20ft wide, brick section 28ft + wood-frame section 32ft clapboard/shiplap, full cellar under brick section.
- Recessed windows with three centered brick relieving arches gable ends + front eaves wall; 16x29ft shed appendage. Photos viewed.

## Match decision

weak-assumptive defensible: nearest footprint 17.2m, 367m2 merged house+ell+shed plan. Chosen 4d90b15b-2198-4ac9-9a08-ad4e66448403 score 22.8, dist 17.2m,
area 367.8m2, Overture height 9.4, name None,
evidence ['dist 17.2m']. Anchor = footprint ring vertex-mean
(-72.40028107333335, 43.64565604), never the NRHP point [-72.40002406899998, 43.64558301500006].
Footprint problem: assumptive match (score 22.8); merged footprint modelled as house+ell sub-blocks, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.4m; Overture height 9.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.90/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 1.5).
Largest discrepancy: Ell is disconnected from the brick house, joined only by a floating flat roof bridge; 1.5-story mixed brick/wood ell modelled as full 2-story brick block, relieving arches absent, weak assumptive merged footprint.

Stage-5 changes, addressing that discrepancy first: floating roof bridge replaced by a walled, gable-roofed hyphen connecting house and ell; ell lowered to 1.5 stories with clapboard wood section distinct from brick section; brick relieving arches on gable ends and front. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
