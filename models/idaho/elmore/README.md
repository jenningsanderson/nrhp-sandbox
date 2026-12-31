# Elmore County, Idaho — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `idaho-elmore-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 12 · packages built: 12 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 23, "finished": 8, "held": 4, "queued": 0, "unmatched": 11, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100004709](100004709/README.md) | Featherville School | Featherville | `893cbcd9-394b-43a5-8825-f89aece2f45e` | finished | PASS | 3.8 |
| [77000460](77000460/README.md) | St. James Episcopal Church | Mountain Home | `e46d9159-7ce3-47b7-ba4d-feebf2172e8a` | finished | PASS | 3.6 |
| [78001061](78001061/README.md) | Mountain Home Carnegie Library | Mountain Home | `b57c55d7-6b78-4472-89dd-a70167e3e74f` | finished | PASS | 3.6 |
| [82000337](82000337/README.md) | Ake, F. P., Building | Mountain Home | `577bb865-bbce-443f-957b-3f1619a1fe0b` | held | HELD | [{'label': 'Final', 'scores': '4/4/4/4/2 = 3.60'}] |
| [82000339](82000339/README.md) | Gorby Opera Theater | Glenns Ferry | `81e815ad-8fbf-4ad5-aebf-005718480bc6` | finished | PASS | [{'label': 'Final', 'scores': '4/4/3/4/3 = 3.60'}] |
| [82000340](82000340/README.md) | McGinnis, J. S., Building | Glenns Ferry | `61a4a3d7-0ce7-4016-bf75-2fd0b843c705` | finished | PASS | 3.6 |
| [82000342](82000342/README.md) | O'Neill Brothers Building | Glenns Ferry | `0013aa0a-5ca7-46d8-91ff-d57e7bf522fb` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/4/3 = 3.20'}] |
| [82000343](82000343/README.md) | Our Lady of Limerick Catholic Church | Glenns Ferry | `0efeeff5-720f-4f69-b6f3-8e7f3b6b5d84` | finished | PASS | 3.8 |
| [82000385](82000385/README.md) | Mountain Home Hotel | Mountain Home | `5982284b-43c1-409f-bfe8-835c665160b4` | held | HELD | [{'label': 'Final', 'scores': '4/3/4/4/2 = 3.40'}] |
| [82002511](82002511/README.md) | Amustutz Apartments | Glenns Ferry | `1f334a70-51a8-4011-9970-870ad482d013` | finished | PASS | 3.6 |
| [84001122](84001122/README.md) | Glenns Ferry School | Glenns Ferry | `e4d0c702-7e9b-4ca6-9b3f-0c3761de7a6d` | finished | PASS | 4.0 |
| [91000988](91000988/README.md) | Mountain Home High School | Mountain Home | `58e68296-d0bb-4bd1-8f4d-6e99082d4e49` | held | HELD | [{'label': 'Final', 'scores': '3/4/3/4/3 = 3.40'}] |

## Census refs without a sculpt script yet

- 02001726 Atlanta Ranger Station Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 10000502 KwikCurb Diner — status unmatched, held: no defensible footprint: nearest candidate 22.8m score 17.2
- 100010906 Hammett School — status unmatched, held: no candidate footprint within 300m of NRHP point
- 75000629 South Boise Historic Mining District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000459 Atlanta Dam and Power Plant — status unmatched, held: structure: tier S, never forced into a building footprint
- 78001059 Atlanta Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001060 Anchustegui, Pedro, Pelota Court — status unmatched, held: structure: tier S, never forced into a building footprint
- 82000338 Father Lobell House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 82000341 Mountain Home Baptist Church — status unmatched, held: no candidate footprint within 300m of NRHP point
- 84001124 Turner Hotel — status unmatched, held: no defensible footprint: nearest candidate 343.4m score 15.4
- 87001584 Elmore County Courthouse — status unmatched, held: no candidate footprint within 300m of NRHP point
