# Tooele County, Utah — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `utah-tooele-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 29 · sculpt scripts: 22 · packages built: 22 · package failures: 0 · census refs without sculpt: 7
- Index counts: `{"entries": 29, "finished": 1, "held": 21, "queued": 0, "unmatched": 7, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001626](05001626/README.md) | Erickson, Hilda, House | Grantsville | `ebf5e381-4d91-408d-b6d1-dca38824c212` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [05001627](05001627/README.md) | Anderson--Clark Farmstead | Grantsville | `5b4919ef-1d45-47e6-bb3d-dd03d5b323a3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/4 = 3.20'}] |
| [05001628](05001628/README.md) | Johnson Hall--Deseret Mercantile Building | Grantsville | `7e2faafe-c392-4623-aad1-03b4f64bc112` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [05001629](05001629/README.md) | Wrathall, James and Penninah, House | Grantsville | `0397b2aa-705f-471d-9514-804cf1855d6f` | finished | PASS | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '4/3/4/3/4 = 3.60'}] |
| [07001172](07001172/README.md) | Davis, David E. House | Rush Valley | `18f6debb-fc5c-4d03-8df5-f07236d97e54` | held | HELD | [{'label': 'Final', 'scores': '3/3/2/2/2 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [100003269](100003269/README.md) | Stockton School | Stockton | `3df5b9ad-041b-4654-aaaf-f18f5b9461e9` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [100004483](100004483/README.md) | Clegg, Peter, House | Tooele | `9cb97030-e4e7-4a96-a3d5-4a5ee0c43f07` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [100004880](100004880/README.md) | Kirk Hotel, The | Tooele | `40ef22c4-9929-43f6-9251-5d9b8b21ac48` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/4 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/3/2/3/4 = 3.00'}] |
| [100012012](100012012/README.md) | Clover Ward LDS Meetinghouse | Rush Valley | `dbcd2082-4510-481f-8912-3b8ecc021181` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/2/4 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/4 = 3.40'}] |
| [13000842](13000842/README.md) | Lawrence Brothers and Company Store | Ophir | `ad0b3de7-0637-4b5a-a0fe-1a09f145ce41` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/2/2 = 2.00'}, {'label': 'Re-Judge', 'scores': '2/2/2/2/2 = 2.00'}] |
| [16000680](16000680/README.md) | Reddick Hotel-Ophir LDS Meetinghouse | Ophir | `79a2593c-67e9-472c-93dc-30bd96ab7ef3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/3 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [72001260](72001260/README.md) | Benson Mill | Mills Junction | `20be2d9b-cd55-4eb2-bd43-6e00a50ec40f` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |
| [75001827](75001827/README.md) | Wendover Air Force Base | Wendover | `003b2f42-a278-4770-a24e-8d28f0046fee` | held | HELD | [{'label': 'Final', 'scores': '2/2/2/3/3 = 2.40'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [82004165](82004165/README.md) | Grantsville First Ward Meetinghouse | Grantsville | `0fecf31f-2d43-4a0c-ba24-6b2abae327b3` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [83003193](83003193/README.md) | Ophir Town Hall | Ophir | `cbc57654-13cb-4502-a3e1-8ee815900961` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/2 = 2.20'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/2 = 2.40'}] |
| [83003194](83003194/README.md) | Tooele County Courthouse and City Hall | Tooele | `9dd6e1f6-5e5c-4f8d-b43a-c137de6ff250` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/2 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/3/3/3/2 = 2.80'}] |
| [84000420](84000420/README.md) | Tooele Carnegie Library | Tooele | `f8949ba0-d8c9-4206-ba4f-e5a19cd10612` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [84002423](84002423/README.md) | Rich, John T., House | Grantsville | `748b5763-38cd-47af-837a-4f1c7372f7bc` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/3/3 = 2.60'}, {'label': 'Re-Judge', 'scores': '2/2/2/2/2 = 2.00'}] |
| [84002424](84002424/README.md) | Sharp, John C., House | Vernon | `6bc9de25-7a4e-47ba-a30b-6b294ebb9d20` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/2/3/4 = 2.80'}] |
| [84002426](84002426/README.md) | Tooele Valley Railroad Complex | Tooele | `4a602a74-89cc-4e24-b030-b5d4fffa851d` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/2/4 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/2 = 2.60'}] |
| [95001432](95001432/README.md) | Grantsville School and Meetinghouse | Grantsville | `1e808dd4-d8ae-4b2d-b8fe-78bb23e3b114` | held | HELD | [{'label': 'Final', 'scores': '4/3/3/3/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '4/3/3/3/2 = 3.00'}] |
| [95001433](95001433/README.md) | Johnson, Alex and Mary Alice, House | Grantsville | `b46717c9-c564-40f4-a498-7485f7ff87aa` | held | HELD | [{'label': 'Final', 'scores': '3/2/2/2/4 = 2.60'}, {'label': 'Re-Judge', 'scores': '3/2/3/3/4 = 3.00'}] |

## Census refs without a sculpt script yet

- 100006332 Black Rock Site — status unmatched, held: site: tier S, never forced into a building footprint
- 100009199 Tooele City Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 71000856 Iosepa Settlement Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 75001825 Lincoln Highway Bridge — status unmatched, held: site: tier S, never forced into a building footprint
- 75001826 Bonneville Salt Flats Race Track — status unmatched, held: site: tier S, never forced into a building footprint
- 80003972 GAPA Launch Site and Blockhouse — status unmatched, held: site: tier S, never forced into a building footprint
- 85000965 Stockton Jail — status unmatched, held: Stockton Jail: 12x14x8ft concrete jail (15.6m2); nearest candidates 45-46m are 69-168m2 buildings far larger, no size/address convergence. No defensible footprint.
