---
nrhp_ref: '100005724'
nrhp_refs_all:
- '100005724'
name: German Baptist Old People’s Home
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 850 NE 81st Ave.
gers_id: 7005256b-5ca7-4bb6-afa4-b0967e0c15c9
status: finished
publishable: true
held_reason: null
lon: -122.5798371
lat: 45.5288566
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005724
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; substitute source viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005724.py
model_file: models/oregon/multnomah/models-by-gers/7005256b-5ca7-4bb6-afa4-b0967e0c15c9.gltf
index: models/oregon/multnomah/index.yaml
---

# 100005724 — German Baptist Old People’s Home

850 NE 81st Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7005256b-5ca7-4bb6-afa4-b0967e0c15c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005724.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE source labelled; nomination not digitized at NPS

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; substitute source viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005724 — German Baptist Old People’s Home, Portland**

Verdict: publishable
Source: SUBSTITUTE source labelled (nomination not digitized at NPS); substitute description/photo read and viewed
Evidence: SUBSTITUTE SHPO nomination PDF: 2st+daylight basement Colonial Revival red brick donut wings 1928-50 around courtyard,slate gable roofs (flat ear-clip leaves court open,pediment=central cross gable),E entry portico grouped columns,8/1 sash,photos E/courtyard
Model: eave 8.6 m, total 11.6 m; GERS 7005256b-5ca7-4bb6-afa4-b0967e0c15c9; Overture footprint area 1803 m2, queue height 12.0, floors 3, match score 79.8. Bespoke features in script: # SUBSTITUTE SHPO nomination PDF: 2st+daylight basement Colonial Revival red brick donut wings 1928-50 around courtyard,slate gable roofs (flat ear-clip leaves court open,pediment=central cross gable),E entry portico grouped columns,8/1 sash,photos E/courtyard; pediment_front(b,FRONT,EAVE,TOTAL,0.24,0.8);columns_front(b,FRONT,4,3.4,1.6,0.24);crests(b,FRONT,EAVE,6); finish(b,EAVE,TOTAL,['SUBSTITUTE SHPO nomination PDF: 2st+daylight basement Colonial Revival red brick donut wings 1928-50 around courtyard,slate gable roofs (flat ear-clip leaves court open,pediment=central cross gable),E entry portico grouped columns,8/1 sash,photos E/courtyard','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour' ,'SUBSTITUTE source labelled; nomination not digitized at NPS'],materials=[{"kind":"substituteSHPONomination","url":"https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100005724.pdf","cache":"conflation/oregon/cache/100005724-Substitute-SHPO.pdf","note":"Oregon SHPO nomination PDF; NPS PDFs not digitized"}],held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Substitute source, not nomination-photo reviewed. Separate reviewer follows.
Files: pipeline/manual/100005724.py; models/oregon/by-gers/7005256b-5ca7-4bb6-afa4-b0967e0c15c9/model.gltf; models/oregon/by-gers/7005256b-5ca7-4bb6-afa4-b0967e0c15c9/metadata.json; render1; render2; 100005724-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; substitute source viewed; render2 compared against photo/text.
Largest discrepancy fix: substitute SHPO nomination: flat slate cap replaced by gable-prism slate roofs over all four donut wings (courtyard stays open); entry pediment retained. Script pipeline/manual/100005724.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
