---
nrhp_ref: '98001037'
name: Moran Bay Patrol Cabin
state: wyoming
county: Teton
city: Moose
address: N bank of Moran Bay on Jackson Lake
gers_id: null
status: pending-judge
held_reason: 'demolished - destroyed in a forest fire in 2000; supplied candidate is Death Canyon Barn at a copied/wrong location; no model'
footprint_problem: demolished
footprint_evidence: 'only candidate 2f9e4c4b-9b4b-4a49-a218-12f1d02ae440 v1 named Death Canyon Barn (112.3 m, 69.7 m2) is the separately listed Death Canyon Barn (98001024); NRHP point (-110.829857, 43.664545) and nomination UTM 12/513780/4834422 are identical to Death Canyon Barn and about 22 km SW of the true Moran Bay site (43.867242, -110.740314); cabin destroyed by forest fire in 2000, so no extant footprint exists to model'
lon: -110.7403139
lat: 43.8672417
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001037
quality:
  verdict: PENDING-JUDGE
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: demolished - destroyed in a forest fire in 2000; no model
  review_status: pending-judge
  note: truly impossible (demolished) per SKILL.md step 10; nothing to ship
anchor: null
publishable: false
---

# 98001037 - Moran Bay Patrol Cabin - NO MODEL (demolished)

Status: **PENDING-JUDGE - demolished, nothing to ship.** No `sculpt.py`, no `candidate.gltf`, no rounds, no render. Index/county README/JUDGE are the coordinator's; not touched. Publishable false.

## Evidence (nomination Section 7 + continuation read; photos viewed)

Text+Photos fetched cache-first sequentially (paced, no 429) to the shared Wyoming NPS cache 2026-12-31; Section 7 and continuation read, photos viewed (interiors, south porch view W, east/west elevations). Ca.1932 CCC/USFS one-story rectangular log patrol cabin (#46) on a stone-pier foundation near the mouth of North Moran Creek on the north bank of Jackson Lake's Moran Bay, ventral saddle-notch corners with slightly flared log ends, cement daubing with wood stops, wood-shingle gable roof with exposed log purlins and metal stovepipe in the east slope; roof extended south over a partially enclosed porch with exposed log truss on three log columns, log-enclosed lower porch sides, split-log floor and 1995 log stairway; entry offset west of center in the south wall, six-light fixed window east of it, six-light fixed window east elevation, 6x6 sliding window west elevation, blank north elevation, bear barriers on all windows. The cabin was reconstructed in 1995 and **destroyed in a forest fire in 2000** (Pritchard & Longfield, *The Northern Backcountry Patrol Cabins of Grand Teton National Park*, via the cabin's published history checked 2026-12-31).

## Match decision / footprintProblem evidence

**The supplied candidate is a different, separately listed building, and the record's location is copied from it.** `wyoming-matches.json` records[98001037] has a single candidate, `2f9e4c4b-9b4b-4a49-a218-12f1d02ae440` v1 named **"Death Canyon Barn"** (69.7 m2, 112.3 m from the NRHP point) — that is Death Canyon Barn, NRHP 98001024. The NRHP point (-110.829857, 43.664545) is byte-identical to 98001024's point, and the Moran Bay nomination's UTM (Zone 12, 513780 E, 4834422 N) is identical to the Death Canyon Barn nomination's UTM, in Death Canyon about 22 km southwest of Moran Bay. The cabin's true site on the north bank of Moran Bay is about 43.867242, -110.740314. Sculpting the patrol cabin onto the Death Canyon Barn footprint would be a wrong-identity model, and because the cabin burned in 2000 there is no extant footprint at the true site to reassign to. footprintProblem: `demolished` (single value). Truly impossible per SKILL.md step 10 — no anchor, no GERS claimed; coordinator should not assign `2f9e4c4b` to this ref (it belongs to 98001024).

## Gaps

Entire cabin unmodelled because it no longer exists. A historic-state reconstruction would need a verified site footprint/identity decision from the coordinator/judge, not assumed here.
