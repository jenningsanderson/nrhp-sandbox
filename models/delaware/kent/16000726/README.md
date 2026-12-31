---
nrhp_ref: '16000726'
name: St. Paul A.M.E. Church
state: delaware
county: kent
city: Harrington
address: 103 W. Mispillion St.
gers_id: 93220153-37dd-4df7-b199-66736aede81d
overture_version: 4
status: held
lon: -75.58309124
lat: 38.92203856
eave_height_m: 3.9
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000726
anchor:
  lon: -75.58309124
  lat: 38.92203856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095aafe5250e552c097361c9606764340d0b9dbf552e552c020be02870676434094fd4eee52e552c069beef84037643405aee714b50e552c0e03609940376434095aafe5250e552c097361c9606764340
  bbox:
  - -75.5831885
  - 38.9219824
  - -75.5830258
  - 38.922076
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2e1bea4b-3f0f-43ef-8757-472be3629216
  judge_agent: 645464d1-6c04-4f44-99cc-0a3729d12ab8
  fix_agent: e593d711-3acc-4b4b-897d-28d3f84573d2
  rejudge_agent: 15662a14-0e33-4f7f-a157-e9aa592fdb4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000726 — St. Paul A.M.E. Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

St. Paul A.M.E. Church (103 W. Mispillion St., Harrington), 1895 vernacular Gothic Revival. Evidence: NPS Text Sec.7 + embedded Photos 1-13 viewed (exterior 1,2,5). One-story frame church, white vinyl over clapboard, steep gable roof, two-story offset corner bell tower with pyramidal bell-cast cap, pent-eave, elongated louvers and double-door entrance with transom, three pointed-arch multi-coloured stained-glass windows on facade and side, enlarged rear chancel/apse with single lancet, one-story lean-to addition. MATCH: top candidate point-in-footprint score 90, area 141.4 m2. Footprint long axis is E-W (14.1 x 10.3 m) and photos show gable facade at the west end with tower at its north corner; nomination compass labels (north facade/east lean-to/south apse) are rotated relative to footprint/photo orientation, so the model follows footprint+photos and flags the discrepancy. Parsonage noncontributing, excluded. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident on identity (point-in-footprint, size fits nave+apse+lean-to+tower) but compass orientation in nomination text conflicts with footprint/photos. Chosen GERS 93220153-37dd-4df7-b199-66736aede81d v4,
score 90.0, dist 0.0 m, area 141.4 m2,
Overture height 3.619931697845459, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.58303699999993, 38.92201600000004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.58309124, 38.92203856), unverified.
No Mapillary used.

## Model / stages / heights

White vernacular Gothic Revival church: steep gable nave, enlarged rear chancel/apse, lean-to addition, two-story offset corner bell tower with pyramidal bell-cast cap, pent-eave, louvers, pointed-arch stained-glass lancets.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard (white vinyl over clapboard)), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 3.9 m, total 9.35 m (see sculpt.py height note).
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Nomination compass labels (north facade, east lean-to, south apse, NE tower) are rotated vs the E-W footprint and photo views; model follows footprint+photos (west gable facade, NW tower, north lean-to, east apse) — judge should verify orientation against the map; parsonage excluded.

Stage 5 (fix, judge HELD 3.2): rotated model ~90° to nomination orientation —
north facade on W. Mispillion St., NE tower, east lean-to, south apse, west
elevation three lancets — centred on anchor. Nomination compass labels are
internally consistent (street side, lean-to/apse dimensions, parsonage west)
and Photos 1-2 (NW view) confirm; the E-W ML rectangle is merged/swapped, so
the rotated church overhangs it N-S and does not fill it E-W (footprint fit
stays poor, map identity now correct). Lean-to windows 3→2 at south end per
Sec.7; tower louvers N/E/S per Sec.7. Render check: N-S nave ridge, NE tower
with pyramidal cap, east lean-to with two windows, south apse lancet all read.

## Judge reviews

# Judge — 16000726 St. Paul A.M.E. Church (independent, did not sculpt)

Final scores: 3.0/3.5/3.5/4.0/2.0 = 3.2
Verdict: HELD
Largest discrepancy: Model is rotated about 90 degrees from the nomination/photo orientation — north facade, NE tower, east lean-to and south apse become west facade, NW tower, north lean-to and east apse to fit the E-W rectangle.
footprintProblem: merged

Justification: Massing/roof 3.0 — steep gable nave, enlarged rear chancel/apse, one-story lean-to and offset two-story corner tower are the right forms, but assembled on the wrong axis. Openings/bays 3.5 — three pointed-arch lancets on facade and side, apse lancet, tower double door and elongated louvers match Sec.7/photos; lean-to gets three windows versus two described. Features 3.5 — pyramidal bell-cast tower cap, pent-eave between tower levels and door pent roof present; apex finial/louver is speculative. Materials/color 4.0 — white vinyl/clapboard walls, dark composite roof and blue stained-glass accent match photos. Footprint fit 2.0 — the 14.1x10.3 m E-W rectangle does not match the documented N-S church (north facade on W. Mispillion St., south apse, east lean-to) and likely merges/absorbs adjacent mass; fitting the model to it rotates the building. Regression/detail: lancets regular and tower silhouette correct in isolation, but orientation error defeats map identity.
Identity: Building identity confident (point-in-footprint, form/tower/lancets match Photos 10-11, parsonage excluded), but footprint/orientation identity fails — the matched rectangle cannot be trusted as this church's outline in this orientation.

## Re-judge stage-5 (R6, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Rotated-to-nomination church overhangs the merged/swapped E-W ML rectangle N-S and does not fill it E-W.
footprintProblem: merged
Justification: Stage-5 fix verified in render (candidate=stage-5) and sculpt: model now on nomination axis (north facade, NE tower with pyramidal bell-cast cap/pent-eave/louvers, east lean-to with two windows per Sec.7, south apse lancet, west three lancets), correcting prior ~90-degree rotation with no regression in lancet regularity, tower silhouette or white/dark/blue materials; massing/openings/features rise to 3.5. But footprint fit only 2.5 — map identity/orientation now correct yet the matched 14.1x10.3 m rectangle cannot contain the N-S church — so pass gate (mean>=3.5, none<3, footprint>=3) fails. Identity: building confident (point-in-footprint, form matches photos), footprint/orientation of rectangle untrusted.
