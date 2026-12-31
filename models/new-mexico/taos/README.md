# Taos County, New-Mexico — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `new-mexico-taos-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 40 · sculpt scripts: 20 · packages built: 20 · package failures: 0 · census refs without sculpt: 20
- Index counts: `{"entries": 40, "finished": 1, "held": 19, "queued": 0, "unmatched": 20, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05001096](05001096/README.md) | Couse, Eanger Irving, House and Studio--Sharp, Joseph Henry, Studios | Taos | `2a5a1cac-87ac-4d75-a77f-aa531f328bd7` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.5/3.5/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [66000495](66000495/README.md) | Blumenschein, Ernest L., House | Taos | `d4003556-ed1a-4124-bd85-90cfef53ceb2` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.5/3.5/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}] |
| [66000948](66000948/README.md) | Carson, Kit, House | Taos | `1230c3a9-af67-4c49-8a7e-6b5e2669b190` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/2.5 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [70000415](70000415/README.md) | San Jose de Gracia Church | Las Trampas | `4f95a41f-32a1-4348-8420-59b4faab77af` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.5/3.5/3.5 = 3.3'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3.5 = 3.40'}] |
| [70000416](70000416/README.md) | San Francisco de Assisi Mission Church | Ranchos de Taos | `33a73759-fef8-4cda-b4d8-b695362f92b0` | held | HELD | [{'label': 'Final', 'scores': '3.5/2.5/3.5/3.0/3.0 = 3.1'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/4/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/3 = 3.40'}] |
| [73001153](73001153/README.md) | Martinez, Severino, House | Taos | `6cbf5d52-78de-448e-a7ab-f6ddc7b1626e` | held | HELD | [{'label': 'Final', 'scores': '4.0/2.5/2.5/3.5/3.5 = 3.2'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [75001174](75001174/README.md) | Chapel of Santa Cruz | Ojo Caliente | `53bd32d5-ee76-4b58-adb7-40161a7ea761` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/3.0/3.5/2.0 = 2.7'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2 = 2.80'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.30'}] |
| [76001200](76001200/README.md) | Harwood Foundation | Taos | `ced50e1c-808c-46b4-8413-cb9364aea367` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.5/3.5/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3.5/2.5 = 3.00'}] |
| [76001201](76001201/README.md) | La Morada de Nuestra Senora de Guadalupe | Taos | `3c3d5c33-6720-414c-b4a8-a4600ccf6fc9` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.0/3.0/3.5/3.0 = 2.9'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/3 = 3.30'}, {'label': 'Re-Judge', 'scores': '3/3/3/3.5/2.5 = 3.00'}] |
| [78001831](78001831/README.md) | Bent, Gov. Charles, House | Taos | `3c24825a-1d63-4fcd-89ad-e7a62d962fe1` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/3.0/3.5/2.5 = 2.7'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/2.5/3/3.5/2.5 = 3.00'}] |
| [78001832](78001832/README.md) | Luhan, Mabel Dodge, House | Taos | `a935a2a3-ab5e-455d-a4c9-0088c648f40f` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.5/3.5/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/3.5/2.5 = 3.20'}] |
| [79001559](79001559/README.md) | Gaspard, Leon, House | Taos | `369991bf-d08c-4308-b0c5-4a05eec850f5` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/3.5/3.0 = 3.0'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/3 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3/3.5/2.5 = 3.10'}] |
| [82003341](82003341/README.md) | Taos Inn | Taos | `87cfc51b-889e-4a11-af2d-142496a0c941` | held | HELD | [{'label': 'Final', 'scores': '2.0/2.0/2.5/3.5/2.5 = 2.5'}, {'label': 'Re-Judge', 'scores': '2.5/2.5/3/3.5/2.5 = 2.80'}, {'label': 'Re-Judge', 'scores': '3/2.5/3.5/3.5/2.5 = 3.00'}] |
| [84003055](84003055/README.md) | Mallette, Orin, Cabin | Red River | `8f0d3440-5dbc-4855-b005-753ac1f53646` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.0/2.5/2.5 = 2.4'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/4/2.5 = 3.00'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/2.5 = 3.30'}] |
| [84003056](84003056/README.md) | Mallette, Sylvester M., Cabin | Red River | `4a2baff7-0081-4200-864e-4d13d8db204c` | finished | PASS | [{'label': 'Final', 'scores': '3.0/2.5/2.5/2.5/3.0 = 2.7'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/4/3 = 3.50'}] |
| [84003057](84003057/README.md) | Melson-Oldham Cabin | Red River | `bcd418ee-b320-4ab3-a041-5e10cbde27a8` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.0/2.5/2.5/3.0 = 2.6'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/4/3 = 3.10'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3/3.5/3 = 3.30'}] |
| [84003058](84003058/README.md) | Pierce-Fuller House | Red River | `a7a8034c-3533-4683-8064-c96a3d189578` | held | HELD | [{'label': 'Final', 'scores': '3.0/2.5/3.0/2.5/2.5 = 2.7'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/4/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3/3.5/4/2.5 = 3.30'}] |
| [84003059](84003059/README.md) | Red River Schoolhouse | Red River | `e68cb485-dcf1-4e7d-bba8-1e84423d11d0` | held | HELD | [{'label': 'Final', 'scores': '3.5/3.0/3.5/3.0/2.5 = 3.1'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3/2.5 = 3.20'}, {'label': 'Re-Judge', 'scores': '3.5/3.5/3.5/3.5/2.5 = 3.30'}] |
| [84003063](84003063/README.md) | Young, Brigham J., House | Red River | `f52fca82-495a-4b0e-9f61-2359eda362ca` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.5/2.5/3.0/2.0 = 2.5'}, {'label': 'Re-Judge', 'scores': '3/3/3/4/2 = 3.00'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/4/2.5 = 3.00'}] |
| [85003496](85003496/README.md) | Ojo Caliente Mineral Springs | Ojo Caliente | `9fd74c87-2404-4b0a-a527-716e42778edc` | held | HELD | [{'label': 'Final', 'scores': '2.5/2.0/2.5/3.5/2.5 = 2.6'}, {'label': 'Re-Judge', 'scores': '3/2.5/3/3.5/2.5 = 2.90'}, {'label': 'Re-Judge', 'scores': '3/3/3.5/3.5/2.5 = 3.10'}] |

## Census refs without a sculpt script yet

- 00000875 Black Copper Mine and Stamp Mill — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 03000996 Ojo Caliente Hot Springs Round Barn — status unmatched, held: queued rematch: 66ft dome no Overture footprint
- 03001410 Lawrence, D.H., Ranch Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06000156 Beimer, Bernard J., House — status unmatched, held: queued rematch: no footprint near point
- 100004918 Molino de los Duranes — status unmatched, held: queued rematch: nomination not digitized queued
- 66000496 Taos Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 67000007 Las Trampas Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001211 Picuris Pueblo — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74001212 Laureano Cordova Mill — status unmatched, held: queued rematch: nearest32m score8 identity uncertain
- 78001830 Ranchos de Taos Plaza — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001833 Turley Mill and Distillery Site — status unmatched, held: site: tier S, never forced into a building footprint
- 79001558 Fechin, Nicholai, House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79001560 Tres Piedras Railroad Water Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 82003339 La Loma Plaza Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82003340 Taos Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 84003060 San Ysidro Oratorio — status unmatched, held: queued rematch: no convergent footprint
- 86000233 Carson School — status unmatched, held: queued rematch: no convergent footprint
- 90001028 Hennings, E. Martin, House and Studio Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000341 Tres Piedras Administrative Site, Old — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 97000733 Rio Grande Gorge Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
