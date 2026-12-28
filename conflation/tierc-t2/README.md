# Montana Tier C churn tranche 2 — GALLATIN 2026-12-28

12 assigned targets. Per-target NRHP point +1 km envelopes, latest Overture
discovered via stac.overturemaps.org at run start and actually fetched:
**2026-12-16.0**. phase1.py (<=300 m candidates) + phase1b.py (ALL buildings in
envelope; Hatchery/Spanish/Upper Madison had none <=300 m) + phase1c.py
(address/place joins for all candidates) + phase1d.py (corrected-center
envelopes where queue point demonstrably wrong: Crail museum coords, Spanish
GNIS; Johnson/Hatchery UTM envelopes in phase1b). No Overpass. Claimed GERS
(809 in Montana indexes) excluded — none chosen. Nomination Text+Photos PDFs
cache-first sequential in cache/ (no 429), text read + photo sheets viewed
(pages/*-sheet.png, candidate maps pages/*-candidates.png, shapes.png).
Bespoke pipeline/manual/<ref>.py + _tierc_t2_builder.py, renders x3 incl
same-agent critical judge (depth 2/2, NOT independent). Footprint-fit <2.5 held.
Updated ONLY Gallatin index/models + scripts/reviews + this dir.
No manifest/site touched, no push.

Gallatin index: 75 -> 87 entries, finished 73 -> 80, held 2 -> 7, queued 0.

## Finished (7)
- 83001063 Bozeman National Fish Hatchery 456c7b5a assumptive (786 m, contains
  4054 Bridger Canyon Rd; bath cottage not modeled).
- 87002321 Johnson House eb99ee1f exact (contains 506 N Bozeman Ave; queue
  point 18.1 km W rejected, corrected UTM envelope).
- 81000347 Lower Bridger School ea10ed56 assumptive (7001 Bridger Canyon;
  place-inside 453 m2 fire hall 3c228c9d rejected oversize).
- 82003167 Crail Ranch Buildings b02963a9 assumptive (corrected museum
  envelope, 38x17 ft+lean-to dims; cabin not modeled).
- 81000342 Reese Creek School 97b650fc assumptive (Reese Creek Community
  Center place 26.9 m; Touch of Health nearest rejected).
- 81000360 Dry Creek School c8abf2d5 (contains 1030 Dry Creek School Rd,
  place Dry Creek School 18.5 m).
- 83001068 Upper Madison School 39ab8cd8 (contains 10975 Buffalo Jump Rd,
  place Old Madisson Valley School House 0.9 m; queue tier N).

## Held sculpted (2, footprint-fit 2/5)
- 81000356 Cottonwood School f4a42f41 518.5 m2 merged/expanded bar.
- 81000364 Trident School 9efa0320 ML split fragment (+d6d00dec).

## Held unmatched census (3, unmatched-<ref>, no model)
- 81000344 Sedan School (1901 bldg reportedly moved 1988; nearest = larger
  two-room/third school across road).
- 66000433 Three Forks of the Missouri (site/landmark, no building, tier S).
- 81000358 Spanish Creek School (only ranch cluster 773 m+ ENE; GNIS envelope
  also empty near point).
