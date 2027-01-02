# Great photographs of real places, by id

Free to use, no fee: the [Unsplash License](https://unsplash.com/license). In the caption write "Photos: Unsplash".
A picture is fetched by its id, without opening the site:

```bash
$P editor-kit/film/photos.py ids sheet.jpg ID ID ID      # small copies, to choose
$P editor-kit/film/photos.py get name=ID                 # whole size, into clips/name.jpg
$P editor-kit/film/photos.py sky name=nameT:.35:.06      # more empty sky above, for the words (smooth skies, haze, walls)
$P editor-kit/film/photos.py clouds name=nameT:.3        # the same for a sky with clouds (x0-x1@y = where a spire stands against it)
```

Rules that come with them (0i of `AUTOMATION_RULES.md`):

- the picture shows the very place the words speak of. A hotel of the Maldives is not "a hotel" of Dubai;
- a photograph moves: a frame that goes in or out for two or three seconds (`P(…)` in `editor-kit/film/plan.py`), never a still slide;
- the words lie on sky, water or a dark wall. If they do not, choose another part of the picture;
- no readable shop sign or poster in the middle of the frame, no face of a person who can be recognised;
- a picture used today rests at least a week on the same account.

| Place | id | Used |
|---|---|---|
| Maldives, wooden villas over the sea (Soneva Jani) | 1514282401047-d79a71a590e8 | sp-noshoes, 31 December |
| Maldives, other islands; a villa over the sea | 1573843981267-be1999ff37cd, 1540202404-a2f29016b523; 1602002418082-a4443e081dd1 | sp-islandtime, 1 January |
| Kyoto, lane and pagoda at dusk | 1493976040374-85c8e12f0c0e, 1545569341-9eb8b30979d9, 1478436127897-769e1b3f0f36 | sp-kyotodoor, 31 December |
| Singapore, Marina Bay Sands | 1525625293386-3f8f99389edd, 1496939376851-89342e90adcd, 1506351421178-63b52a2d2562 | sp-skypool, 31 December |
| Singapore, other view | 1565967511849-76a60a516170 | free |
| Santorini, white houses over the sea | 1570077188670-e3a8d69ac5ff, 1613395877344-13d4a8e0d49e, 1469796466635-455ede028aca | sp-caverooms, 31 December |
| Santorini, other views | 1507501336603-6e31db2be093, 1533105079780-92b9be482077 | free |
| Paris, the Eiffel Tower | 1502602898657-3e91760cbb34, 1511739001486-6bfe10ce785f, 1549144511-f099e773c147 | sp-towerlunch and sin-twentyyears, 31 December |
| Paris, the tower from other places | 1522093007474-d86e9bf7ba6f, 1550340499-a6c60fc8287c | sin-twentyyears, 31 December |
| Paris from above, the bridge, Montmartre | 1520939817895-060bdaf4fe1b (used), 1499856871958-5b9627545d1a, 1471623432079-b009d30b6729 | sp-towerlunch, 31 December |
| The Alps, snow and stars | 1519681393784-d120267933ba, 1530122037265-a5f1f91d3b99, 1483921020237-2ff51e8e4b22, 1565992441121-4367c2967103, 1605540436563-5bca919ae766 | sp-wintersbet, 31 December |
| The Alps, the Matterhorn, a village under snow | 1491555103944-7c647fd857e6, 1520681279154-51b3fb4ea0f7, 1548777123-e216912df7d8 | free |
| New York, the Empire State Building | 1555109307-f7d9da25c244, 1534430480872-3498386e7856, 1546436836-07a91091f160, 1518391846015-55a9cc003b25 | sp-emptystate and sin-airmast, 31 December |
| New York, Times Square | 1496442226666-8d4d0e62e6e9, 1602940659805-770d1b3b9911, 1534270804882-6b5048b1c1fc | sp-ballwait, 31 December; gms-wishrain, 31 December (the second) |
| New York, other views | 1485871981521-5b1fd3805eee, 1543716091-a840c05249ec, 1499092346589-b9b6be3e94b2, 1514565131-fce0801e5785, 1522083165195-3424ed129620, 1500916434205-0c77489c6cf7 | free |
| Las Vegas, the fountains of the Bellagio at night | 1581351721010-8cf859cb14a4 | sp-freeshow, 31 December |
| Las Vegas, the welcome sign | 1605833556294-ea5c7a74f57d | free (the sign does not fit in an upright frame) |
| Mount Fuji | 1490806843957-31f4c9a91c65, 1578637387939-43c525550085, 1528164344705-47542687000d | sp-fujiwall, 1 January |
| Mount Fuji, another view | 1570459027562-4a916cc6113f | free |
| Rome, the Trevi Fountain | 1525874684015-58379d421a52 | sp-trevicoins, 1 January |
| Rome, the Colosseum | 1552832230-c0197dd311b5, 1515542622106-78bda8ba0e5b | sp-freearena, 1 January |
| Rome, St Peter's Square | 1531572753322-ad063cecc140 | free |
| Amsterdam | 1534351590666-13e3e96b5017, 1512470876302-972faa2aa9a4, 1517736996303-4eec4a66bb17 | sp-stayaway, 1 January |
| Barcelona from above, the Sagrada Familia | 1583422409516-2895a77efded | sp-unfinished, 1 January |
| Barcelona, Park Güell | 1523531294919-4bcd7c65e216 | sp-luxhomes, 1 January |
| Madrid, the Gran Vía at sunset; by day | 1539037116277-4db20889f2d4; 1543783207-ec64e4d95325 | sp-spainsilent, 31 December (the first) |
| Barcelona, Casa Batlló | 1579282240050-352db0a14c21 | free |
| Venice | 1523906834658-6e24ef2386f9, 1514890547357-a9ee288728e0, 1520175480921-4edfa2983e0f | sp-citytickets, 1 January |
| Venice, other views | 1534113414509-0eec2bfb493f, 1498307833015-e7b400441eb8, 1533676802871-eca1ae998cd5 | free |
| London, the Great Clock | 1486299267070-83823f5448dd, 1529655683826-aba9b3e77383 | sp-oldpennies, 1 January |
| London, Tower Bridge and a red bus | 1533929736458-ca588d08c8be, 1513635269975-59663e0ac1ad, 1513026705753-bc3fffca8bf4, 1520986606214-8b456906c813 | sin-busbridge, 31 December |
| London, another view | 1505761671935-60b3a7427bad | free |
| Pisa, the Leaning Tower | 1543429776-2782fc8e1acd | sp-stilllean, 1 January |
| Amalfi coast, Positano | 1612698093158-e07ac200d44e, 1561956021-947f09ae0101 | sp-oddplates, 1 January |
| Florence, Tuscany, Manarola | 1541370976299-4d24ebbc9077, 1516108317508-6788f6a160e4, 1516483638261-f4dbaf036963 | free |
| Tokyo | 1540959733332-eab4deabeeaf, 1503899036084-c55cdd92da26, 1542051841857-5f90071e7989, 1554797589-7241bb691973, 1536098561742-ca998e48cbcc, 1513407030348-c983a97b98d8 | free |
| Japan, a red gate in a lake; a lantern | 1492571350019-22de08371fd3; 1528360983277-13d401cdc186 | free |
| Dubai, the Burj Khalifa | 1533395427226-788cee25cc7b, 1582672060674-bc2bd808a8b5, 1512453979798-5ea266f8880c | sin-windtower, 31 December; sp-kfcnight, 31 December (the second); sp-twosunsets, 1 January |
| Dubai, the Burj Al Arab | 1546412414-e1885259563a, 1518684079-3c830dcef090 | sp-lobbytour, 1 January |
| Dubai, camels; by night | 1528702748617-c64d49f918af, 1526495124232-a04e1849168c | free |
| Paris, the Louvre and its pyramid | 1565099824688-e93eb20fe622, 1541264161754-445bbdd7de52, 1587648415693-4a5362b2ce41 | sp-louvre, 1 January |
| Paris, another Louvre; Arc de Triomphe, Notre-Dame, Pont Alexandre III | 1500039436846-25ae2f11882e; 1509439581779-6298f75bf6e5, 1478391679764-b2d8b3cd1e94, 1499856871958-5b9627545d1a | free |
| San Francisco, the Golden Gate | 1501594907352-04cda38ebc29, 1449034446853-66c86144b0ad (used), 1521747116042-5a810fda9664 | sin-movingbridge, 31 December |
| Machu Picchu | 1526392060635-9d6019884377, 1587595431973-160d0d94add1 | sp-hourtickets, 1 January |
| Sydney, the Opera House | 1506973035872-a4ec16b8e8d9, 1523482580672-f109ba8cb9be | sp-firstsong, 31 December |
| Ireland, the cliffs of Moher; Porto; Rothenburg | 1530538095376-a4936b35b5f0; 1555881400-74d7acaacd8b; 1467269204594-9661b134dd2b | free |
| Sri Lanka, a train on a bridge; Thailand | 1566296314736-6eaac1ca0cb9; 1552465011-b4e21bf6e79a | free |
| Northern lights | 1531366936337-7c912a4589a7, 1483347756197-71ef80e95f73, 1579033461380-adb47c3eb938, 1488415032361-b7e238421f1b | sp-nightcall, 1 January |
| The Alps: a bed in the open, the stars | 1596394516093-501ba68a0ba6, 1519681393784-d120267933ba | sp-noroof, 1 January (nobody can say which hotel the bed belongs to: never name one) |
| Restaurants | 1517248135467-4c7edcad34c4, 1537047902294-62a40c20a6ae (used), 1559339352-11d035aa65de, 1552566626-52f8b828add9, 1555396273-367ea4eb4db5, 1550966871-3ed3cdb5ed0c, 1554118811-1e0d58224f24 | see the films |
| Bars | 1543007630-9710e4a00a20, 1572116469696-31de0f17cc34 (used), 1470337458703-46ad1756a187, 1514362545857-3bc16c4c7d1b | see the films |
| Hotels | 1566073771259-6a8506099945, 1564501049412-61c2a3083791, 1571896349842-33c89424de2d, 1542314831-068cd1dbfeeb, 1618773928121-c32242e63f39, 1582719508461-905c673771fd, 1590846406792-0adc7f938f1d (used), 1520250497591-112f2f40a3f4, 1551882547-ff40c63fe5fa, 1561501900-3701fa6a0864, 1540541338287-41700207dee6, 1590490360182-c33d57733427, 1591088398332-8a7791972843 | see the films |
| Gyms, salons, baths | 1534438327276-14e5300c3a48; 1521590832167-7bcbfaa6381f, 1633681926022-84c23e8cb2d6; 1507652313519-d4e9174996dd, 1576013551627-0cc20b96c2a7; 1576678927484-cc907957088c, 1593079831268-3381b0db4a77; 1540555700478-4be289fbecef, 1515377905703-c4788e51af15 | free |
| Gyms, salons, baths, rooms already used | 1571902943202-507ec2618e8f, 1540497077202-7c8a3999166f, 1571003123894-1f0594d2b5d9, 1560066984-138dadb4c035, 1560869713-7d0a29430803, 1596178065887-1198b6148b2b, 1578474846511-04ba529f0b88, 1597075687490-8f673c6c17f6, 1560750588-73207b1ef5b8, 1559329007-40df8a9345d8, 1559339352-11d035aa65de, 1514362545857-3bc16c4c7d1b | the SocialPerks films of 1 January |
| Yachts | 1567899378494-47b22a2ae96a, 1569263979104-865ab7cd8d13 | sp-idleyacht, 1 January |
| Private jets | 1540962351504-03099e0a754b, 1474302770737-173ee21bab63 | sp-emptyjet, 1 January |
| Edinburgh, the clock of The Balmoral | 1506377585622-bedcbb027afc | sp-clockwrong, 31 December |
| Bottles of Chanel No. 5; other perfumes of the house (never shown as No. 5) | 1541643600914-78b084683601; 1592945403244-b3fbafd7f539, 1594035910387-fea47794261f | sp-notforsale, 31 December (only the first) |
| A LaFerrari | 1583121274602-3e2820c69888 | sp-invitedcar, 31 December |
| Petra | 1579606032821-4e6161c81bd3, 1501232060322-aa87215ab531, 1580834341580-8c17a3a630ca, 1548786811-dd6e453ccca7 | sp-lostcity, 31 December |
| Bali, temples and rice | 1537996194471-e657df975ab4, 1518548419970-58e3b4079ab2, 1555400038-63f5ba517a47 | sp-silentday, 31 December |
| Kyoto, the Golden Pavilion | 1503640538573-148065ba4904 | sp-goldhouse, 31 December |
| Jaipur, Hawa Mahal (faces in the street: crop them out) | 1477587458883-47145ed94245 | sin-watchpalace, 1 January |
| Giza, the pyramid with the last white stones; the others; the Sphinx | 1503177119275-0aa32b3a9368, 1539650116574-8efeb43e2750, 1553913861-c0fddf2619ee | sin-whitepyramid, 1 January |
| Vietnam, the bridge on two hands | 1559592413-7cec4d0cae2b | sin-fakehands, 1 January |
| Florence, the dome | 1476362174823-3a23f4aa6d76 | sin-brickdome, 1 January |
| The Great Wall in autumn | 1508804185872-d7badad00f7d | sin-ricewall, 1 January |
| Kuala Lumpur, the two towers and their bridge | 1596422846543-75c6fc197f07 | sin-loosebridge, 2 January |
| Agra, the Taj Mahal | 1548013146-72479768bada, 1564507592333-c60657eea523 | sin-falltowers, 2 January |
| New York, the Statue of Liberty | 1485738422979-f5c462d49f74, 1605130284535-11dd9eedc58a | sin-lightstatue, 2 January; gms-liberty, 3 January |
| Venice and Machu Picchu again, on another account | the ids above | sin-treechurch, sin-faultcity, 2 January |
| New York, the Brooklyn Bridge from far; the castle of Eltz | 1496588152823-86ff7695e68f; 1518709268805-4e9042af9f23 | free |
| Animals: a cheetah, a dog, whales, king penguins, a gentoo penguin | 1516728778615-2d590ea1855e, 1568393691622-c7ba131d63b4, 1454991727061-be514eae86f7, 1568430462989-44163eb1752f, 1551986782-d0169b3f8fa7, 1462888210965-cdf193fb74de | gms, 31 December to 3 January |
| Animals: elephants, a squirrel; a seedling, forests | 1564760055775-d63b17a55c44, 1557050543-4d5f4e07ef46, 1504006833117-8886a355efbf; 1457530378978-8bac673b8062, 1448375240586-882707db888b, 1542273917363-3b1817f69a2d | gms, 31 December and 1 January |
| Animals and friends of the hoodie films: penguins 1598439210625-5067c578f3f6; cows 1500595046743-cd271d694d30, 1545468800-85cc9bc6ecf7; bumblebee 1568526381923-caf3fd520382; hands and hearts 1516589178581-6cd7833ae3b2, 1474552226712-ac0f0961a954; dogs 1548199973-03cce0bbc87b, 1552053831-71594a27632d, 1587300003388-59208cc962cb, 1543466835-00a7907e9de1; friends 1511632765486-a01980e01a18, 1529156069898-49953e39b3ac, 1551632811-561732d1e306, 1474314881477-04c4aac40a0e; snowflake 1457269449834-928af64c684d; train 1515165562839-978bbcf18277, 1532105956626-9569c03602f6; panda 1729862564079-9bf368402110; flamingos 1497206365907-f5e630693df0, 1470619549108-b85c56fe5be8, 1494426793932-d42e434f469e; lions 1689758410652-7d7b210b7b52, 1546182990-dffeafbe841d; geese 1484704324500-528d0ae4dc7d; bowl mended with gold 1622021134395-d26aab83c221; sea 1439405326854-014607f694d7 | see beside | gms, 1 to 4 January |
| Neuschwanstein; Hallstatt | 1534313314376-a72289b6181e, 1557066911-9184d3f95959; 1770588054186-2311dfcff094, 1695360242559-3c5a1bebdf4d, 1530256379202-4077bd8ab2c6, 1612999296955-c644d3143320 | sp, 2 January |
| Burano; Shibuya and a street of Tokyo | 1518730518541-d0843268c287, 1491900177661-4e1cd2d7cce2, 1502727051360-3656ce291c5b; 1542051841857-5f90071e7989, 1540959733332-eab4deabeeaf | sp, 2 January |
| The Mona Lisa; Wheat Field with Cypresses by Van Gogh | 1423742774270-6884aac775fa; 1783676167814-13057079dd43 | sp, 2 January |
| Rolls-Royce Wraith (soften the number plate); three Lamborghini | 1631295868223-63265b40d9e4; 1618846446712-a4eda2adc05f, 1621135802920-133df287f89c, 1543854589-fdd815f176e0 | sp, 2 January |
| Golf: club and ball, a course; a courtyard in Morocco | 1593111774240-d529f12cf4bb, 1592919505780-303950717480; 1628642004970-1da51c8c7dec | sp, 2 January |
| Mount Rushmore: whole, Lincoln from close | 1551202543-28069863dfa5, 1447727214830-cbcbf097b52c | sin, 1 January |
| Easter Island: a moai at Rano Raraku, the row at sunrise | 1524536120883-854d2c00bf1f, 1773991869210-00689b414c4d | sin, 1 January |
| Chichen Itza: from the side, with a stone serpent, from its corner | 1620636607286-087f5a7b5716, 1518638150340-f706e86654de, 1503187680590-525b6e7a793f | sin, 1 January |
| A gondola by the Rialto, one at dusk | 1523906834658-6e24ef2386f9, 1511135570219-bbad9a02f103 | sin, 1 January; sp, 8 January |
| The Parthenon and the Acropolis | 1594048234320-f2caf3dac5c0, 1555993539-1732b0258235, 1503152394-c571994fd383, 1603565816030-6b389eeb23cb | sin, 1 January; sp, 2 January |
| The Colosseum: dusk, from above, from below | 1552832230-c0197dd311b5, 1555992828-ca4dbe41d294, 1515542622106-78bda8ba0e5b | sin, 1 January |
| Taipei 101: by day, at sunset | 1609147110688-83b5fd1288e8, 1470004914212-05527e49370b | sin, 2 January |
| Stonehenge | 1599833975787-5c143f373c30 | sin, 2 January; sp, 5 January |
| The Louvre pyramid: two nights, one day | 1565099824688-e93eb20fe622, 1587648415693-4a5362b2ce41, 1541264161754-445bbdd7de52 | sin, 2 January |
| Toronto and the CN Tower: from the rails, at sunrise, with the Moon | 1566438480900-0609be27a4be, 1517935706615-2717063c2225, 1610509659326-b35b9b15bf51 | sin, 2 January; sp, 3 January |
| The Kailasa temple at Ellora | 1701430662597-ff86c1cba95a | sin, 2 January |
| A Bugatti Chiron | 1544636331-e26879cd4d9b | sin, 2 January |
| Barcelona from above, the Sagrada Família from below | 1583422409516-2895a77efded, 1656597787628-62741d181641 | sin, 3 January |
| The Rain Vortex at Changi Airport | 1555912881-1ecd82307e0e | sin, 3 January |
| The Hoover Dam from its top | 1579104172475-1579fac030e8 | sin, 3 January |
| The Supertrees; the glass gardens and Marina Bay at night | 1506351421178-63b52a2d2562; 1496939376851-89342e90adcd | sin, 1 and 3 January |
| Sydney Opera House: with the bridge, at sunset, the bay, by night | 1624138784614-87fd1b6528f8, 1590716209211-ea74d5f63573, 1506973035872-a4ec16b8e8d9, 1523482580672-f109ba8cb9be | sp, 3 January |
| The Alhambra | 1620677368158-32b1293fac36, 1661083928798-a0c0d9f11e62 | sp, 3 January |
| Slot canyons in Arizona | 1444076784383-69ff7bae1b0a, 1602088693260-78f2c76287c1 | sp, 4 January |
| The Vatican: the square from above, the river, the spiral stairs of the museums, the dome at dusk | 1531572753322-ad063cecc140, 1529260830199-42c24126f198, 1507671135563-4ef600e03179, 1575540668264-4485aacd78c3 | sp, 2 January |
| Versailles: the Hall of Mirrors, a painted ceiling | 1595841044697-86e94ea53c77, 1650765931316-3033ca92409b | sp, 6 January |
| Mont Saint-Michel at sunset | 1671010496251-22eab06e3292 | sp, 7 January |
| The Taj Mahal: lilac sky, blue sky, through a gate, tall | 1524492412937-b28074a5d7da, 1564507592333-c60657eea523, 1548013146-72479768bada, 1526711657229-e7e080ed7aa1 | sp, 2 January |
| Dubai, the Burj Khalifa on New Year’s Eve, upright | 1736108911766-579091058cf5 | sp-kfcnight, 31 December |
| Confetti: on turquoise; over a crowd at night | 1513151233558-d860c5398176, 1492684223066-81342ee5ff30 | gms-wishrain, 31 December |
| Fireworks, pink and white | 1521478413868-1bbd982fa4a5 | sp-spainsilent, 31 December |
| Grapes: green on a board | 1625499940894-8796928bf9c4 | sp-spainsilent, 31 December |
| Grapes: dark ones on the vine; a dark bunch on white; dark ones in two hands | 1537640538966-79f369143f8f, 1596363505729-4190a9506133, 1423483641154-5411ec9c0ddf | free |
| Seattle, the Space Needle at dusk | 1594664233467-708a77a3299f | free |
| New York, the Atlas of Rockefeller Center from below; Manhattan Bridge from the street | 1602089266537-57cb22e5235b, 1492666673288-3c4b4576ad9a | free |
| New York, Central Park and Manhattan from above | 1568515387631-8b650bbcdb90 | free |
| Prague: Charles Bridge from above; the green domes; the river with a boat | 1519677100203-a0e668c92439, 1541849546-216549ae216d, 1592906209472-a36b1f3782ef | free |
| Berlin by night with the television tower | 1528728329032-2972f65dfb3f | free |
| Abu Dhabi, the Louvre and its dome on the water | 1672324016837-4b803c38fc95 | free |
| Ho Chi Minh City, fireworks on the tallest tower | 1579952775264-625f17561a5d | free |
| Yosemite: the valley at dawn; Half Dome with a deer, upright; the fall in the water | 1506744038136-46273834b3fb, 1472396961693-142e6e269027, 1562310503-a918c4c61e38 | free |
| Lake Braies: from above with a boat; from inside a boat | 1501785888041-af3ef285b470, 1476514525535-07fb3b4ae5f1 | free |
| China, the Great Wall in autumn; the Forbidden City | 1547981609-4b6bfe67ca0b | free |
| Bangkok, Chinatown by night; Krabi, long boats under the rock | 1508009603885-50cf7c579365 | free |
| Northern lights: over snow; green over firs; over blocks of ice | 1529963183134-61a90db47eaf | free |
| Iceland: the bay of Vestrahorn; the waterfall Seljalandsfoss; ice on the lagoon | 1504829857797-ddff29c27927, 1476610182048-b716b8518aae, 1518100865195-fb9f94849f9c | free |
| Monument Valley; Valley of Fire, the road, upright | 1509316785289-025f5b846b35, 1500530855697-b586d89ba3ee | free |
| Desert dunes with the sun; an acacia in golden mist | 1473580044384-7ba9967e16a0, 1489493887464-892be6d1daae | free |
| Lake Como, the steps of Bellagio, upright | 1583855282680-6dbdc69b0932 | free |
| Cape Town, the beach under the Twelve Apostles | 1663438369992-fd1ed8dddd75 | free |
| Chicago, the river at dusk, upright | 1519999482648-25049ddd37b1 | free |
| Kyoto and Japan: a castle; pagodas (two) | 1491884662610-dfcd28f30cfb, 1578469645742-46cae010e5d4 | seen small, not used yet |
| Cars: a yellow Porsche; a red AMG GT; an AMG GT | 1632245889029-e406faaa34cd, 1553440569-bcc63803a83d, 1618843479313-40f8afb4b4d8 | seen small, not used yet |
| Watches: an Omega; Rolex (two) | 1523170335258-f5ed11844a49, 1547996160-81dfa63595aa, 1587836374828-4dbafa94cf0e | seen small, not used yet |
| Bags (two); perfumes (two) | 1584917865442-de89df76afd3, 1548036328-c9fa89d128fa, 1588405748880-12d1d2a59f75, 1523293182086-7651a899d37f | seen small, not used yet |
| Giza, camels and a pyramid | 1539768942893-daf53e448371 | seen small, not used yet |
| Marrakech, the square; a fountain with mosaics | 1587974928442-77dc3e0dba72, 1539020140153-e479b8c22e70 | seen small, not used yet |
| Rothenburg; Porto; Manarola; Vienna; Budapest; Istanbul | 1516550893923-42d28e5677af, 1541343672885-9be56236302a, 1524231757912-21f4fe3a7200 | seen small, not used yet |
| Paris: a bridge; a street; macarons | 1558326567-98ae2405596b | seen small, not used yet |
| Barcelona from above | 1562883676-8c7feb83f09b | seen small, not used yet |
| Cape Town with Table Mountain | 1580060839134-75a5edca2e99 | seen small, not used yet |
| Niagara; Moraine Lake; a river gorge; a salt desert | 1489447068241-b3490214e879, 1503614472-8c93d56e92ce, 1491552222800-c124480c9b02, 1670593061290-bce356c349ef | seen small, not used yet |
| Libraries (two) | 1481627834876-b7833e8f5570, 1507842217343-583bb7270b66 | seen small, not used yet |
| Villas with a pool (four); a pink house with a terrace; a pool with palms | 1512917774080-9991f1c4c750, 1613490493576-7fde63acd811, 1600596542815-ffad4c1539a9, 1613977257363-707ba9348227, 1509870449717-5609536a5393, 1596436889106-be35e843f974 | seen small, not used yet |
| Rooms (three) | 1505691938895-1758d7feb511, 1522771739844-6a9f6d5f14af, 1560448204-e02f11c3d0e2 | seen small, not used yet |
| A bar with bottles; a terrace; a restaurant with plants; sushi; a steak; wine (two) | 1514933651103-005eec06c04b, 1559925393-8be0ec4767c8, 1551632436-cbf8dd35adfa, 1579871494447-9811cf80d66c, 1558030006-450675393462, 1506377247377-2a5b3b417ebb, 1474722883778-792e7990302f | seen small, not used yet |
| Massages (two) | 1544161515-4ab6ce6db874, 1600334089648-b0d9d3028eb2 | seen small, not used yet |
| Animals: a fox; a stag; a king penguin; a turtle; a clownfish; a zebra; a tiger; a pug; a bulldog with a beret | 1474511320723-9a56873867b5, 1453805622064-de9796753c22, 1517783999520-f068d7431a60, 1591025207163-942350e47db2, 1535591273668-578e31182c4f, 1501706362039-c06b2d715385, 1561731216-c3a4d99437d5, 1517849845537-4d257902454a, 1517519014922-8fc06b814a0e | seen small, not used yet |
| An old Dutch painting of flowers (never cut or altered) | 1579783902614-a3fb3927b6a5 | seen small, not used yet |
| cocktails | 1551024709-8f23befc6f87 | sp-firstsong, 31 December |
| a gift | 1549465220-1a8b9238cd48 | sp-notforsale, 31 December |
| sun beds before the mountains | 1445019980597-93fa8acb246c | sp-lostcity, 31 December |
| a cocktail | 1609951651556-5334e2706168 | sp-spainsilent, 31 December |
| rooms of an old palace | 1472228283686-42356d789f66 | sp-manykeys, 2 January |
| a cow at sunset | 1570042225831-d98fa7577f1e | gms-cowfriend, 2 January |
| a table set for dinner | 1414235077428-338989a2e8c0 | sp-crossing, 2 January |
| a hotel with palms | 1549294413-26f195200c16 | sp-badanswer, 2 January |
| a hotel room | 1611892440504-42a792e24d32 | sp-nowindows, 2 January |
| a cocktail | 1513558161293-cdaf765ed2fd | sp-askcolour, 2 January |
| a dish | 1467003909585-2f8a72700288 | sp-emptywall, 2 January |
| Lake Braies from the boathouse, a man from behind; the boathouse of Lake Braies; a studio, a person whose face is not seen | 1536323760109-ca8c07450053, 1470770841072-f978cf4d019e, 1599901860904-17e6ed7083a0 | sp-lakebooking, 3 January |
| honey falling into a jar; bees at the door of a hive | 1587049352851-8d4e89133924, 1498936178812-4b2e558d2937 | gms-beewinter, 3 January |
| the falls with a boat of visitors; the falls from the side | 1463695970743-ae65cca05743, 1533094602577-198d3beab8ea | sp-niagara, 3 January |
| glasses of red wine | 1510812431401-41d2bd2722f3 | sp-skycellar, 3 January |
| a cat that meows; a kitten; a ginger cat looking up | 1543852786-1cf6624b9987, 1591871937573-74dbba515c4c, 1573865526739-10659fec78a5 | gms-catword, 3 January |
| the same street | 1662369801019-d2d8daeb1f38 | sp-uglyname, 3 January |
| the Koutoubia, Marrakech | 1597212618440-806262de4f6b | sp-hundredkitchens, 3 January |
| a hotel room | 1582719478250-c89cae4dc85b | sp-oneword, 3 January |
| Vestrahorn at dusk; Vestrahorn and a dune; Vestrahorn and black sand | 1511300636408-a63a89df3482, 1702295933976-9e100ae64fd9, 1612142786931-0e069c20ffda | sp-mountainticket, 4 January |
| a woman from behind, her hands in her hair | 1522337360788-8b13dee7a37e | sp-savedtown, 4 January |
| sparks of a fire in the dark (not the firefall, which ended in 1968) | 1557951959-e3e30ee937e5 | sp-firefall, 4 January |
| red wine | 1553361371-9b22f78e8b1d | sp-wantedchairs, 5 January |
| the palace from its garden; a hotel around its pool | 1758648995546-fab2a8196718, 1535827841776-24afc1e255ac | sp-palacenight, 6 January |
| a spritz | 1560512823-829485b8bf24 | sp-sevenpm, 8 January |
| Hallstatt: the village on the lake, from above, in the mist | 1621328406204-01060d16bf24 | free |
| Santorini: white houses, blue domes, the sea | 1498503403619-e39e4ff390fe, 1673137175648-889d7d236ba6, 1530841377377-3ff06c0ca713, 1563789031959-4c02bcb41319 | free |
| Matera at dusk from inside a cave | 1528214096798-37891d32174c | free |
| Vernazza, Cinque Terre, at dusk; Manarola from the sea | 1499678329028-101435549a4e, 1591014979485-08d0b2946bc3 | free |
| Horseshoe Bend, Arizona, two sides | 1474044159687-1ee9f3a51722, 1625510048071-5cb88e110b76 | free |
| Trolltunga, Norway, the rock and the lake below, nobody on it | 1505312917212-9db5bde78aff | free |
| The Wanaka tree, New Zealand: gold in autumn, violet at dusk | 1562107383-999fee2d5772, 1494500764479-0c8f2919a3d8 | free |
| Saint-Tropez from the sea | 1662895450073-0cc13cfc562f | free |
| The Matterhorn: by day, mirrored in a lake at sunset, the whole range | 1787585497571-7bba10bdcc49, 1706953608349-4333b9707277, 1645836137921-b6b06342ebe1 | free |
| Chefchaouen, the blue town | 1569383746724-6f1b882b8f46 | free |
| Bruges; Zurich; Lofoten; a river town | 1515784638688-3f7e90ebb446, 1515488764276-beab7607c1e6, 1527004013197-933c4bb611b3, 1491557345352-5929e343eb89 | free |
| Barcelona: the port from above; Park Guell; the Eixample from above, its blocks with cut corners | 1622227614434-a7a26021879f | free |
| Berlin, the Brandenburg Gate; Munich | 1560969184-10fe8719e047, 1595867818082-083862f3d630 | free |
| Abu Dhabi, the Grand Mosque, two sides | 1512632578888-169bbbc64f33, 1584551246679-0daf3d275d0f | free |
| Amsterdam; Seceda in the Dolomites; a Moroccan oasis | 1502464229295-67f6289dddfc, 1489749798305-4fea3ae63d43 | free |
| Deer: a stag with great antlers from close; a deer at sunset | 1700410426386-704d39c87828, 1484406566174-9da000fda645 | free |
| Reindeer: white, from the side; in the snow of a wood; the head from close | 1738071545459-e19435ae37e0, 1707822906785-78e5d288f783, 1761432744502-4b602423aab9 | free |
| Zebras: from the side in dry grass; whole, on green grass | 1526095179574-86e545346ae6, 1598755257130-c2aaca1f061c | free |
| Cats: under a blanket; ginger on yellow; an orange kitten in the grass; a white kitten | 1541781774459-bb2af2f05b55, 1596854407944-bf87f6fdd49e, 1719310694054-6fc99b7c14ec, 1559209172-0ff8f6d49ff7 | free |
| A bonfire on the beach; a flame; sparks turned in a circle | 1508028471618-6f8e1b73eb56, 1546182208-1e70985e2bf3, 1483488792196-78bedff29c21 | free |
| Hotels: pools and fronts | 1568084680786-a84f91d1153c | free |
| Restaurants, empty and full, a kitchen | 1588416820614-f8d6ac6cea56 | free |
| Under the sea; a trumpet; an alarm clock; an aurora mirrored; a bank vault's door; a ginkgo leaf | 1511593358241-7eea1f3c84e5, 1511192336575-5a79af67a629, 1415604934674-561df9abf539, 1507272931001-fc06c17e4f43, 1582139329536-e7284fece509, 1586170045339-9dde28320a9b | free |
| cars at a crossing at dusk, another town; an ice cream in a hand; more of the wall above it; a road full of car lights in the evening, another town | 1519501025264-65ba15a82390, 1497034825429-c343d7c6a68f, 1531218150217-54595bc2b934 | gms-ninehundred, 1 January |
| a village in Greenland, not the island; a glass with ice on a bar; glaciers and sea of Greenland from space, false colours | 1573995975633-faee0123f31f, 1569529465841-dfecdab7503b, 1722080768196-8983bbbb5c0f | gms-whiskywar, 2 January |
| the balcony of Juliet’s House, Verona; a fountain pen writing a letter | 1620476963747-3a235f6fef0d, 1455390582262-044cdead277a | gms-juliet, 2 January |
| tall trees seen from below, another forest; Melbourne and its Princes Bridge; a path in a green wood; a lone tree in a field | 1513836279014-a89f7a76ae86, 1545044846-351ba102b6d5, 1564417510515-b3d20c821653, 1568654792529-d6f9f8a1c231 | gms-treemail, 2 January |
| an old telephone; more of the wall above it; Stockholm at sunset | 1534536281715-e28d76689b4d, 1509356843151-3e7d96241e11 | gms-swedishnumber, 3 January |
| a supermarket, another country; people in a queue, seen without their faces; a supermarket, another country | 1578916171728-46686eac8d58, 1743324754696-c636e1aed0b6, 1604719312566-8912e9227c6a | gms-slowtill, 3 January |
| a glass of wine; the Andromeda galaxy; King’s College, Cambridge; the party was in another college; a blackboard of formulas; a drink poured at a bar | 1585553616435-2dc0a54e271d, 1506703719100-a0f3a48c0f86, 1721405080168-12fcbc595ab0, 1635070041078-e363dbe005cb, 1566417713940-fe7c737a9ef2 | sp-timeparty, 3 January |
| two red dice; two red dice; a table laid at home; the table of a dinner | 1522069213448-443a614da9b6, 1551431009-a802eeec77b1, 1758977245928-296e47fa2155, 1511795409834-ef04bbd61622 | sp-monopoly, 3 January |
| a street of New York; three friends with a coffee | 1449824913935-59a10b8d2000, 1495474472287-4d71bcdd2085 | sp-weakties, 4 January |
| the steps to a beach, another one | 1495954484750-af469f2f9be5 | gms-fivestones, 4 January |
| a coral reef | 1583212292454-1fe6229603b7 | sp-onelunch, 4 January |
| a ball at the edge of the hole, another course; a golf course on the cliffs, another one; yoga at sunset | 1587174486073-ae5e5cff23aa, 1543105177-748ceda71741, 1544367567-0f2fcb009e0b | sp-golfclub, 4 January |
| a beach in Western Australia; a wave in the open sea | 1605184006937-53088f040b39, 1559827260-dc66d52bef19 | gms-bottle, 4 January |
| Victoria Falls, between Zimbabwe and Zambia; a bench under a tree, another country; a tree in the morning, another country | 1603201236596-eb1a63eb0ede, 1609154767012-331529e7d73b, 1528183429752-a97d0bf99b5a | gms-grandmabench, 4 January |
| a lone oak, not the one of the story | 1502082553048-f009c37129b9 | gms-oakpost, 4 January |
| Nyhavn, Copenhagen | 1513622470522-26c3c8a854bc | gms-humanlibrary, 4 January |
| a street of New Orleans, not the house; a beach at sunrise; a wall full of writing, another one | 1549965738-e1aaf1168943, 1507525428034-b723cf961d3e, 1551225183-94acb7d595b6 | gms-beforeidie, 5 January |
| a dish, another restaurant; two steaks | 1750943036999-81e666b2296c, 1603048297172-c92544798d5a | sp-needafriend, 5 January |
| the front of a shop in Tokyo | 1480796927426-f609979314bd | gms-donothing, 5 January |
| Gásadalur, Faroe Islands, under the northern lights; the church of Saksun, Faroe Islands | 1706391989349-7882ece26c0c, 1527508538269-653e0b2fd2ad | sp-closedislands, 5 January |
| a pizza cut in slices; sticky notes on a table; a pizza from above | 1565299624946-b28f40a0ae38, 1554103210-26d928978fb5, 1628840042765-356cda07504e | gms-pizzanotes, 5 January |
| a mug of beer; a kingfisher, not the bird of the story | 1608270586620-248524c67de9, 1444464666168-49d633b86797 | sp-pubbook, 8 January |
| the market of Marrakech at sunset; the Koutoubia among palms | 1579283135011-0974a412341a, 1615482475488-8f1ff9addba5 | sp-churchill, 10 January |
| the Sydney Opera House at night | 1523059623039-a9ed027e7fad | gms-tenyearslate, 2 January |
| beer from a tap; a glass of beer being poured | 1535958636474-b021ee887b13, 1566633806327-68e152aaf26d | sp-beerpipe, 3 January |
| the windows of the Hawa Mahal | 1505977003557-c907eece08e3 | sp-pinkwelcome, 3 January |
| the Petronas Towers and their bridge at dusk; the towers at night; the towers from above, in the mist | 1597148543182-830ef7bbb904, 1581792343403-f3201559d559, 1593923874587-127a467b2731 | gms-handhold, 4 January |
| the Harbour Bridge in Sydney at night | 1524562865630-b991c6c2f261 | gms-freehug, 5 January |
| its glass from close; violins in an orchestra | 1553547274-0df401ae03c9, 1465847899084-d164df4dedc6 | sin-springhall, 5 January |
| the same cat from close; trains at night in Japan; a calico cat on a floor in the sun | 1503777119540-ce54b422baff, 1603423457332-80d0d2702cc6, 1670594892745-e0658f84f89d | sp-catboss, 5 January |
| the tree of Lake Wanaka in blue water | 1535463731090-e34f4b5098c5 | gms-fencepost, 5 January |
| Hong Kong from the Peak at dusk | 1536599018102-9f803c140fc1 | gms-cityparrot, 7 January |
| the Burj Khalifa and its lake | 1580674684081-7617fbf3d745 | sin-sweattower, 8 January |
| hot chicken wings from close; a basket of wings from above; wings on a wooden plate | 1567620832903-9fc6debc209f, 1608039755401-742074f0548d, 1527477396000-e27163b481c2 | sp-latewings, 4 January |
| pancakes with syrup; a table with coffee by a window; pancakes with blueberries | 1567620905732-2d1ec7ab7445, 1445116572660-236099ec97a0, 1528207776546-365bb710ee93 | sp-hangover, 4 January |
| a drink being poured; friends with wine, from above | 1551538827-9c037cb4f32a, 1519671482749-fd09be7ccebf | sp-harrysloan, 4 January |
| an espresso on a blue saucer; a coffee from above; Naples and Vesuvius; a coffee in a black cup; a coffee with a leaf of milk | 1485808191679-5f86510681a2, 1510591509098-f4fdc6d0ff04, 1609244283184-96db6d696573, 1510707577719-ae7c14805e3a, 1572442388796-11668a67e53d | sp-hangingcoffee, 4 January |
| nachos from close; nachos on a white plate; tacos on a table | 1582169296194-e4d644c48063, 1513456852971-30c0b8199d4d, 1613514785940-daed07799d9b | sp-nachowaiter, 4 January |
| a tattoo machine in a gloved hand; a fresh tattoo on an arm; a tattoo being made, without the face; an arm with tattooed flowers, without the face | 1573138754361-3c364c82bd76, 1753283463956-57f16faf217c, 1565058379802-bbe93b2f703a, 1598371839696-5c5bb00bdc28 | sp-edisonink, 5 January |
| eggs Benedict on a white plate; an egg with hollandaise, cut open | 1477747219299-60f95c811fef, 1608039829572-78524f79c4c7 | sp-onebreakfast, 5 January |
| a modern aircraft carrier at sea; two hands with bottles at sunset; a drink with ice and lime | 1661015951889-3cab32166ff8, 1436076863939-06870fe779c2, 1581636625402-29b2a704ef13 | sp-happyship, 5 January |
| a big sandwich cut in two; a long sandwich on a board; a sandwich on white; a toasted sandwich on a plate | 1481070414801-51fd732d7184, 1509722747041-616f39b57569, 1553909489-cd47e0907980, 1528736235302-52922df5c122 | sp-samesandwich, 5 January |
| a basket of chocolate chip cookies; broken cookies with chocolate; cookies in a box; three cookies one on the other | 1558961363-fa8fdf82db35, 1499636136210-6f4ee915583e, 1583743089695-4b816a340f82, 1679943366650-3cbab5ce5ff4 | sp-cookiedollar, 5 January |
| the salad from close; the same kind of salad from the side; a pizza | 1550304943-4f24f54ddde9, 1512852939750-1305098529bf, 1574071318508-1cdbab80d002 | sp-leftsalad, 5 January |
| a hand with painted nails on white wool; a hand with dark nails and a grey sleeve; a manicure, only the hands; two hands on white fur; a hand with pink nails | 1607779097040-26e80aa78e66, 1604654894610-df63bc536371, 1632345031435-8727f6897d53, 1610992015732-2449b76344bc, 1612887390768-fb02affea7a6 | sp-nailstar, 5 January |
| waffles with butter and syrup; a palm tree in a strong wind; waffles on a white plate from above | 1647667050108-c2082398a078, 1647157825835-1e46a8238156, 1562376552-0d160a2f238d | sp-stormwaffle, 6 January |
| a French bulldog in a field | 1643644323421-7e1cfbb2f26d | sp-doggybag, 6 January |
| brownies from above; a stack of chocolate; a brownie with ice cream | 1564355808539-22fda35bed7e, 1606312619070-d48b4c652a52, 1624353365286-3f8d62daad51 | sp-hotelbrownie, 6 January |
| the yard of a prison with a watchtower; somebody running on steps, without the face | 1544322230-93ed2cd0898a, 1538805060514-97d9cc17730c | sp-prisonmill, 8 January |
| the outline of a car in the dark; a dish being finished, only the hands | 1485291571150-772bcfc10da5, 1681270543584-8e541a1bb056 | sp-tyrestars, 12 January |
| scoops of ice cream in a dish; a cone fallen on a wall | 1570197788417-0e82375c9371, 1555861496-0666c8981751 | sp-conefriend, 13 January |
| croissants under falling sugar; a croissant on a white plate; the Eiffel Tower under dark clouds | 1555507036-ab1f4038808a, 1681072368184-a5a906887cf2, 1509299349698-dd22323b5963 | sp-viennacrumbs, 6 January |
| a polar bear against black; the face and the fur of a polar bear | pexels:12194930, pexels:19160390 | sin-nowhitebear, 5 January |
| a clear cassette with its tape all over the table; the legs of two people dancing among lights; a tape and its reflection; the legs of two dancers in the dark | pexels:12341039, pexels:14699845, pexels:92083, pexels:19187057 | sp-forgottape, 5 January |
| creamy pasta on a black plate; a balcony in Piazza Navona, Rome; the tables of a café in Rome, from far; creamy pasta in a pan on a blue plate | pexels:14930727, pexels:32560046, pexels:105066, pexels:4371848 | sp-goldfork, 5 January |
| two hands with glasses at sunset | pexels:15613788 | sp-happyship, 5 January |
| a round wooden sauna that looks on a lake; the stones of a sauna by a window; steam on hot stones; the benches of a sauna | pexels:13286770, pexels:31092898, pexels:34097625, pexels:25084818 | sp-saunatwo, 5 January |
| the tracks of Tokyo station at night; trains in Tokyo from above | pexels:18220693, pexels:16456835 | sin-slimerail, 6 January |
| a white Japanese fast train in a station, black and white; two Japanese fast trains side by side | pexels:20627936, pexels:5194487 | sin-beaktrain, 6 January |
| the yellow eyes of a black cat; the lights of a car in the fog; a black cat in the dark; a dark road lit by a car; a black cat looking up | pexels:1715092, pexels:11914217, pexels:3974516, pexels:1253050, pexels:29408186 | sin-catroad, 6 January |
| cream running into a dark coffee; a ship under a storm; a tall glass of coffee with foam | pexels:22882241, pexels:18039304, pexels:15800979 | sp-stormcoffee, 6 January |
| the wings of a Morpho butterfly on a stone | pexels:32170947 | sin-noblue, 6 January |
| a wind turbine under a blue sky | pexels:603764 | sin-wrongwhale, 6 January |
| an old wooden escalator in Rotterdam; an escalator in black and white; the steps of an escalator; a glass of brandy in the dark | pexels:30478659, pexels:8407920, pexels:768562, pexels:7254905 | sp-brandystairs, 6 January |
| a wind turbine among the clouds | pexels:770562 | sin-quietowl, 6 January |
| the London Eye and a cloud | 1545853332-147d5073187e | sin-riverwheel, 6 January |
| the London Eye and the river; the London Eye with boats; the London Eye at night; a cabin of the London Eye | pexels:10283580, pexels:17329205, pexels:18112305, pexels:2934283 | sin-riverwheel, 6 January |
| a dragonfly seen from the front; the eyes of a dragonfly from very close; the head of a blue dragonfly; a dragonfly covered with dew; the head of a brown dragonfly | pexels:31064528, pexels:32341827, pexels:31064545, pexels:762941, pexels:5895025 | sin-perfecthunter, 6 January |
| the Chrysler Building under a dark sky; the Chrysler Building among the clouds; the Chrysler Building between two towers; the needle of the Chrysler Building from above; the Chrysler Building behind a cornice | pexels:15530265, pexels:13937388, pexels:24589261, pexels:2360575, pexels:34683721 | sin-secretspire, 6 January |
| a gecko on a glass | pexels:1618659 | sin-glassfoot, 6 January |
| the Sydney Harbour Bridge, black and white; a pylon of the bridge; a steam engine in a cloud of steam; the arch of the bridge against a yellow sky | pexels:39323346, pexels:5707605, pexels:2792299, pexels:15259391 | sin-trainbridge, 7 January |
| a mosquito on the skin; a mosquito seen from the front; a mosquito on a white cloth; a hand with a syringe; a drop at the end of a needle | pexels:12972049, pexels:12972048, pexels:9891863, pexels:5857415, pexels:5113243 | sin-kindneedle, 7 January |
| a dark drink poured on ice; a glass with ice and bubbles; foam on a dark drink; ice in a dark drink, from above | pexels:8879626, pexels:8880742, pexels:8879621, pexels:33469209 | sp-freeglass, 7 January |
| a drop of water on a lotus leaf; many drops on the edge of a lotus leaf; lotus leaves with a drop in the middle; two drops in the heart of a lotus leaf; a lotus leaf on dark water | pexels:31321173, pexels:589179, pexels:8299026, pexels:27451408, pexels:31320893 | sin-cleanleaf, 7 January |
| a woodpecker with a red head on a trunk; three helmets one on the other; a woodpecker in a wood; a woodpecker looking up; a small woodpecker on a dead tree | pexels:20787481, pexels:4161604, pexels:12577519, pexels:4997351, pexels:4256601 | sin-wronghelmet, 7 January |
| the Millennium Bridge and St Paul’s in the evening; the Millennium Bridge under dark clouds; the Millennium Bridge over the river at night; the floor of the bridge at sunset; St Paul’s at night | pexels:35696211, pexels:10331595, pexels:3622681, pexels:220769, pexels:28336820 | sin-wobblebridge, 7 January |
| a bowl of fortune cookies; an open fortune cookie that says Happy New Year | pexels:6692112, pexels:6692053 | sp-notchinese, 7 January |
| potatoes and potato flowers; potatoes on black earth; a heap of potatoes | pexels:5913196, pexels:5501436, pexels:17617617 | sp-guardedpotato, 7 January |
| a shark against black; the gills of a shark; a blue shark under water; an airliner with its trails; an airliner in a golden sky | pexels:8065516, pexels:5135212, pexels:4781934, pexels:11593192, pexels:1431830 | sin-sharkplane, 7 January |
| birds and an airliner in the same sky; geese flying in a V; the trail of a plane; an airliner with four trails; a line of birds on a white sky | pexels:29536693, pexels:7651244, pexels:22819806, pexels:2091321, pexels:3000260 | sin-goosejets, 7 January |
| three plastic boxes held by two hands; lunch boxes from above; boxes and jars in a kitchen | pexels:8580745, pexels:5972009, pexels:8580794 | sp-homeparty, 7 January |
| steel trolleys one inside the other; a blue trolley in a warehouse; the side of a trolley; rows of trolleys under a roof at night | pexels:264529, pexels:5498024, pexels:5498233, pexels:3129802 | sp-fakeshoppers, 7 January |
| a dog on its back in the grass | 1588943211346-0908a1fb0b01 | sin-dogvelcro, 7 January |
| a hunting dog on a path | pexels:9243125 | sin-dogvelcro, 7 January |
| the Empire State Building under dark clouds; the Empire State Building in the clouds at night; the Empire State Building by day; the needle of the Empire State Building; the Empire State Building at dusk | pexels:30442300, pexels:3354419, pexels:13937451, pexels:17119717, pexels:39449200 | sin-stormtower, 7 January |
| the face of a bee; a bee on an orange flower; bees on the comb; the computers of a data centre; a hive full of bees | pexels:12067407, pexels:13016502, pexels:7176849, pexels:1148820, pexels:971356 | sin-beeserver, 7 January |
| an octopus on the sea floor; the suckers of an octopus, black and white; an octopus on a rock; the arms of an octopus from close | pexels:3046629, pexels:27583472, pexels:9652994, pexels:36748821 | sin-armbrains, 7 January |
| a dish of scallops in the dark | pexels:8112891 | sp-tyrestars, 13 January |
| chocolates under a rain of cocoa; a waiter setting a table in a hotel room; chocolates on cocoa, from above; gloved hands placing a pillow | pexels:10167723, pexels:6466289, pexels:11178478, pexels:6466496 | sp-pillowchoc, 6 January |
| two wrestlers of marble; a torso of stone; the face of a statue; an arm doing a push-up | pexels:6708332, pexels:5018195, pexels:2167395, pexels:4162487 | sp-nakedgym, 6 January |
| two little bottles of perfume; two horses in harness; two bottles on a white block | pexels:12402360, pexels:16263659, pexels:12402368 | sp-perfumedoor, 6 January |
| vanilla ice cream in a glass; a red curtain and a microphone; a white swan; peaches in a basket; ice cream with raspberries | pexels:38500278, pexels:29858812, pexels:7313750, pexels:8673606, pexels:8104733 | sp-melbaswan, 6 January |
| a barber pole at night; a razor with a wooden handle; a barber pole lit up; scissors and a razor on black | pexels:30807437, pexels:9456810, pexels:16474397, pexels:4730937 | sp-bloodpole, 6 January |
| a copper mug with lime; glasses on a bar; ginger on a red plate; a cold mug among the lights | pexels:10779231, pexels:4667035, pexels:5202091, pexels:4762721 | sp-mixedmule, 6 January |
| the Blue Lagoon and the steam of the power plant; people bathing in the Blue Lagoon | pexels:346972, pexels:20955080 | sp-lagoonslip, 6 January |
| a glacier in the Alps; a snowy peak in Tyrol; a tattoo of a line on a wrist; a tattoo on an arm | pexels:12989967, pexels:31434927, pexels:1993189, pexels:8349189 | sp-iceink, 7 January |
| ciabatta cut open; baguettes in a basket; loaves on flour; a ciabatta just baked; a basket of bread | pexels:7568493, pexels:36096927, pexels:1387070, pexels:15388879, pexels:30666785 | sp-youngciabatta, 7 January |
| the red body of an old car; the side of a red car; a hand with red nails; two hands with red nails | pexels:24293878, pexels:17356336, pexels:17010952, pexels:3997386 | sp-paintnails, 7 January |
| soup poured from a ladle; a steaming bowl | pexels:40595795, pexels:15403396 | sp-soupword, 7 January |
| a man on the floor of a gym; a push-up in the dark; weights on the floor | pexels:209969, pexels:4162491, pexels:16513597 | sp-burpeefour, 7 January |
| barbed wire; a field in the fog; a studio with Pilates machines; a Pilates machine with its springs | pexels:583347, pexels:20562590, pexels:11036673, pexels:25599824 | sp-campilates, 7 January |
| a tea bag in a steaming cup; tea poured into a glass; a bag in a glass cup; a tea bag from close | pexels:41856000, pexels:4563760, pexels:34938953, pexels:824200 | sp-teabagslip, 7 January |
| a brown paper bag in two hands; a paper bag full of fruit; a hand in a paper bag; a bag of potatoes and garlic | pexels:29914090, pexels:9228124, pexels:1992913, pexels:31031852 | sp-handlebag, 7 January |
| the church of Santa Maria della Salute; boats on the Grand Canal; the church from the lagoon; a boat on the Grand Canal in the evening; the domes of the church at sunset | pexels:15596168, pexels:623843, pexels:18849366, pexels:11279691, pexels:2748019 | sin-milliontrees, 8 January |
| a wave breaking over the lighthouse of Felgueiras; the lighthouse at sunset; the pier and the lighthouse | pexels:2683365, pexels:17663824, pexels:2124894 | sin-punchtower, 8 January |
| the round spillway of a lake from above; the spillway of an English reservoir; Ladybower Reservoir from above | pexels:31904263, pexels:27582561, pexels:28951460 | sin-holelake, 8 January |
| a bridge of living roots over a river; the path of a bridge of roots; a bridge of roots under the trees | pexels:18464136, pexels:34182421, pexels:30123385 | sin-grownbridge, 8 January |
| the spiral of the Initiation Well from below; the stairs and the arches of the well; the light falling into the well | pexels:4514109, pexels:11822515, pexels:4330132 | sin-upsidetower, 8 January |
| the hanging train of Wuppertal; a young elephant on the grass; a train hanging over the river; an elephant under water; an elephant spraying water | pexels:31833634, pexels:16907738, pexels:31838108, pexels:7836299, pexels:5373904 | sin-jumpelephant, 8 January |
| a reed boat beside a floating island; the floating islands from the lake; a house of reeds on reeds; a round hut of reeds | pexels:7777886, pexels:19032103, pexels:6447983, pexels:7473162 | sin-grassisland, 8 January |
| 20 Fenchurch Street by day; the building at the end of a street; its curved glass front; the building and the river at sunset; the building at night | pexels:18729235, pexels:20348002, pexels:17854945, pexels:18729266, pexels:15882103 | sin-meltcar, 8 January |
| the walls of stairs of Chand Baori; the steps of the well from close; the well and its green water; the palace at the bottom of the well | pexels:16386149, pexels:19195966, pexels:38068359, pexels:38068358 | sin-waterstairs, 8 January |
| the Brooklyn Bridge in the mist; a group of elephants walking; a tower of the Brooklyn Bridge; elephants in a line; the cables of the Brooklyn Bridge; an elephant from behind | pexels:11605745, pexels:39464982, pexels:12168546, pexels:257578, pexels:1402775, pexels:30000095 | sin-elebridge, 4 January |
| a swallow in flight; a tall ship at sea; a swallow over the water; a tattooed arm; a tattooed hand | pexels:17818822, pexels:19709693, pexels:31195551, pexels:9649370, pexels:7203739 | sp-swallowmiles, 5 January |
| a hand holding a CD; the colours of a CD; many CDs; CDs from above | pexels:9002522, pexels:18100557, pexels:4734714, pexels:4734715 | sp-firstcard, 5 January |
| very long hair from behind; a hair salon with chairs that lean back; hands on an old piano; hair being washed | pexels:10224831, pexels:7195805, pexels:37303811, pexels:3993449 | sp-harpersalon, 6 January |
| a cat yawning; a tiger yawning; a hippopotamus with its mouth open; a lion yawning; a small dog yawning | pexels:1576193, pexels:30326798, pexels:3184848, pexels:28192881, pexels:8938623 | gms-trynot, 6 January |
| old keys on a dark table; a hand on a reception bell; a bell on a hotel desk; the desk of a hotel | pexels:33388008, pexels:7820697, pexels:7821339, pexels:5371683 | sp-goldkeys, 7 January |
| a red pot of fondue; wheels of cheese on shelves; cheese in a cellar; a fork over the pot | pexels:7491876, pexels:40689501, pexels:19196908, pexels:6388888 | sp-fondueads, 7 January |
| a cat on a window sill; public housing blocks, Singapore; a cat looking out of a window | pexels:30110133, pexels:3114350, pexels:1754887 | gms-illegalcat, 7 January |
| a cocktail with pineapple; an old hotel of Singapore in the evening; a glass of fruit juice; a pink cocktail; a hand with a pink drink | pexels:30794936, pexels:23354460, pexels:8228297, pexels:9882306, pexels:17942035 | sp-slingdisguise, 7 January |
| two friends on a rock at sunset; two people sitting on a cliff; two people by a lake with their arms up | pexels:28462804, pexels:27670636, pexels:16155346 | gms-hundredhours, 8 January |
| the dome of the Pantheon and its hole; the front of the Pantheon; the dome and the columns inside | pexels:20422674, pexels:34217961, pexels:17649413 | sin-roofhole, 8 January |
| a windmill of Kinderdijk at sunset; the mills in the water; a mill and a canal in winter | pexels:12694568, pexels:11822804, pexels:20267557 | sin-nevermill, 8 January |
| the lighthouse of Cape Hatteras; the stairs inside the lighthouse | pexels:1077327, pexels:1077323 | sin-walklight, 8 January |
| the Three Gorges Dam | pexels:37381166 | sin-slowearth, 9 January |
| the sails of the Sydney Opera House; the shells of the roof; the tiles of the roof from close | pexels:26834714, pexels:4253744, pexels:28074197 | sin-oneball, 9 January |
| the Dancing House at night; the towers of the Dancing House; the Dancing House on its corner | pexels:18357391, pexels:16922750, pexels:18484573 | sin-dancehouse, 9 January |
| a sheep looking at the camera; a sheep in a meadow; a sheep with a black face | pexels:15712595, pexels:13957322, pexels:18265422 | gms-sheepfaces, 9 January |
| the top of the Gateway Arch; the steel of the arch; the arch among the trees | pexels:673357, pexels:12534885, pexels:16827724 | sin-firehose, 9 January |
| the Turning Torso from below; the tower among the houses; the tower in the fog; the tower in the evening | pexels:30469067, pexels:30403025, pexels:17310201, pexels:2188870 | sin-twisttower, 9 January |
| the street at night; the red bricks of the street | 1520877403958-75405a29d620, 1547190994-0dfe4ab1bdae | sin-slowstreet, 9 January |
| Lombard Street and its flowers; Lombard Street from above; the lights of cars in a bend | pexels:12503478, pexels:6655184, pexels:4331155 | sin-slowstreet, 9 January |
| tetrapods on a coast; a breakwater of tetrapods; waves and a line of tetrapods | pexels:26939651, pexels:26806442, pexels:32471563 | sin-holdhands, 9 January |
| the Millau Viaduct over its valley; the Millau Viaduct in the mist | pexels:40103452, pexels:11750363 | sin-pushbridge, 9 January |
| Habitat 67 in Montreal; Habitat 67 among the trees | pexels:9113612, pexels:12610487 | sin-homework, 9 January |
| the Gateshead Millennium Bridge at night; the bridge over the river Tyne; the lights of the bridge in the river | pexels:12918219, pexels:2893285, pexels:164459 | sin-winkbridge, 9 January |
| the Øresund bridge going into the sea; the bridge at sunset; the two levels of the bridge; the bridge in the evening; the sun over the bridge | pexels:16576872, pexels:28287016, pexels:31059536, pexels:31130242, pexels:31055680 | sin-midsea, 9 January |
| the Gherkin above old houses; the glass of the Gherkin; the top of the Gherkin; the Gherkin at the end of a street | pexels:18188267, pexels:310480, pexels:30624886, pexels:259219 | sin-onecurve, 9 January |
| a kangaroo standing, Queensland, Australia; a red kangaroo sitting up; the face of a kangaroo, Sunshine Coast, Australia | pexels:2573494, pexels:18685045, pexels:21579891 | gms-leftkanga, 9 January |
| the train leaving the building at Liziba; the station inside the building; the train and the houses of Chongqing | pexels:29775115, pexels:31757560, pexels:32660210 | sin-trainhouse, 9 January |
| a red pagoda of five floors; the street of the pagoda in Kyoto; the floors of a pagoda from below; the pagoda of Kyoto in the evening | pexels:34924711, pexels:7526805, pexels:22856167, pexels:31638813 | sin-wobble, 9 January |
| the cube houses of Rotterdam; the cube houses from the stairs; the sky between the cubes; the yellow cubes from below | pexels:17017618, pexels:15371243, pexels:30004412, pexels:1152573 | sin-cubeforest, 9 January |
| a slice of pizza with pineapple and ham; a pineapple beside a pizza; a pizza with slices of pineapple | pexels:14334060, pexels:11710527, pexels:5175607 | gms-hawaiipizza, 10 January |
| a helicopter dropping water, Abruzzo, Italy | pexels:17413083 | gms-secretforest, 10 January |
| glow-worms in a cave, New Zealand; the silk threads of glow-worms, New Zealand | pexels:4090101, pexels:4090094 | gms-notstars, 10 January |
| an alpaca showing its teeth; another alpaca with a funny face; a donkey looking over a fence; a camel with its mouth open, Bikaner, India | pexels:1300358, pexels:9946104, pexels:12131412, pexels:8244260 | gms-laughalone, 10 January |
| rows of yellow notes; a yellow note on a wall; blank notes on a table; notes on an office wall | pexels:6991811, pexels:5310455, pexels:9052532, pexels:25228152 | sp-freenotes, 8 January |
| a cocktail with a flower; two cocktails in the evening; the lagoon of Bora Bora; a beach of Bora Bora | pexels:30987051, pexels:39994695, pexels:34095820, pexels:1174732 | sp-maitainame, 8 January |
| the Great Bath in Bath; the arches of the King’s Bath; the Roman Baths and the abbey | pexels:4577640, pexels:4577642, pexels:4577651 | sp-romancurse, 8 January |
| friends running in a park; a runner at sunrise; runners in the haze | pexels:8598318, pexels:28735804, pexels:29840331 | sp-thirteenrun, 8 January |
| a mallard walking; the lobby of an old hotel; a duck on gravel; the head of a duck | pexels:29922390, pexels:34564244, pexels:16888089, pexels:17925280 | sp-hotelducks, 8 January |
| a barber with comb and razor; a cuff for blood pressure; blood pressure being measured; the hands of a barber | pexels:16372624, pexels:5721676, pexels:8088853, pexels:4627333 | sp-barbermedics, 8 January |
| the Royal Exchange in London; the Bank of England from above; an old coffee cup; a cup of coffee in the dark; a coffee from above | pexels:18504379, pexels:27796863, pexels:28571295, pexels:35697408, pexels:28545156 | sp-stockcafe, 8 January |
| a table in the dark; a candle in a dark bar | pexels:34723813, pexels:18128539 | sp-darkdinner, 8 January |
| a Japanese room and its garden; a room with straw mats; a room of a Japanese inn; a hot spring in Japan | pexels:30999012, pexels:96418, pexels:30987884, pexels:8606805 | sp-ryokan705, 8 January |
| the stools of a bar; an empty pub; two friends with their beers; two glasses in a bar | pexels:5858038, pexels:5662826, pexels:5858172, pexels:5858194 | sp-pubquiz, 8 January |
| plates piled up in a sushi bar; sushi from close; bottles on a line in a factory; a plate of sushi; a large plate of sushi | pexels:33269326, pexels:10295770, pexels:36423801, pexels:20157987, pexels:31393439 | sp-sushibeer, 8 January |
| a brick building of New York; fire escapes in New York; lit windows at night; a hand with a tattoo machine | pexels:37278030, pexels:30384269, pexels:5417089, pexels:7005656 | sp-nyinkban, 8 January |
| a massage with warm stones | 1600334129128-685c5582fd35 | sp-spaword, 9 January |
| hands in the water of a spring; a hand under a fountain; water in two hands | pexels:68262, pexels:2837863, pexels:2570439 | sp-spaword, 9 January |
| lines in the sand; hands in the sand; the sand of a beach; bar codes on a box | pexels:11188106, pexels:9839044, pexels:16312725, pexels:7843978 | sp-sandcode, 9 January |
| a giraffe on a blue sky; a giraffe eating from a hand; a giraffe looking at us; the tongue of a giraffe | pexels:7038254, pexels:3839115, pexels:15366074, pexels:7892599 | sp-giraffemorning, 9 January |
| the nose of a cow; hair being curled; curls pinned at the back; long curls from behind; a cow looking at us | pexels:12650505, pexels:3065209, pexels:3065170, pexels:3065207, pexels:23940475 | sp-cowperm, 9 January |
| a mug of beer in the sun; pretzels, sausages and beer; a horse with a ribbon | pexels:11188309, pexels:30146115, pexels:27110989 | sp-weddingfest, 9 January |
| a basket in a dark gym; a basketball hoop at night; a hoop from below; an old net on a wall | pexels:15828942, pexels:12700811, pexels:32650632, pexels:11931734 | sp-onenilgame, 9 January |
| the face of a pig; a rooster in the dark; a pig in black and white; a sailing ship; a rooster on the grass | pexels:4892761, pexels:31859964, pexels:30554589, pexels:12685010, pexels:11359897 | sp-pigtattoo, 9 January |
| a fork and a spoon in the dark; a golden fork on a plate; gold cutlery on a plate | pexels:35386560, pexels:3434517, pexels:7335989 | sp-forkscandal, 9 January |
| blank price tags; a shirt with its tag; a tag on a pullover; a tag on a piece of cloth | pexels:8058803, pexels:12955555, pexels:11417942, pexels:8148725 | sp-pricetag, 9 January |
| a singer against the light; a microphone in red light; a microphone in pink light; a singer on a stage | pexels:14440540, pexels:15396241, pexels:8132528, pexels:39004738 | sp-karaokeclient, 9 January |
| a plate of carbonara; spaghetti with pepper and cheese; carbonara from above | pexels:29039084, pexels:546945, pexels:19062760 | sp-youngcarbonara, 9 January |
| the air intakes of the Centre Pompidou, Paris; the pipes of the Centre Pompidou; the escalator of the Centre Pompidou | pexels:1928760, pexels:15785071, pexels:258163 | sin-insideout, 10 January |
| the spiral staircase of the Vatican Museums; the same staircase from above; people on the two ramps of the staircase; the staircase of the Vatican Museums from the top | pexels:12836532, pexels:28434878, pexels:14002848, pexels:4756942 | sin-nevermeet, 10 January |
| the clock of the Elizabeth Tower at sunset, London; two dials of the Great Clock at night; the Elizabeth Tower by day | pexels:27585637, pexels:34275916, pexels:30352849 | sin-pennyclock, 10 January |
| the Leaning Tower of Pisa; the top of the tower of Pisa; the tower of Pisa from below | pexels:22924709, pexels:1540585, pexels:286749 | sin-bananatower, 10 January |
| the Chicago River from above; the Chicago River in the snow; an open bridge on the Chicago River | pexels:12641105, pexels:35036364, pexels:28575234 | sin-backriver, 10 January |
| the north gate of the Forbidden City in the snow; the marble stairs of the Forbidden City; a marble bridge of the Forbidden City; the roofs of the Forbidden City in the snow | pexels:6560967, pexels:18549556, pexels:14644621, pexels:10210659 | sin-iceroads, 10 January |
| the Arc de Triomphe at sunset, Paris; a biplane in front of the clouds; the vault of the Arc de Triomphe from below; the Arc de Triomphe and its avenues from above; the Arc de Triomphe by day | pexels:705764, pexels:1423583, pexels:20875457, pexels:8431136, pexels:32812410 | sin-archpilot, 10 January |
| the blocks of the Eixample from above, Barcelona; the Eixample from above at sunset | pexels:5282585, pexels:9255680 | sin-traincorners, 10 January |
| Tokyo Tower; Tokyo Tower at sunset; Tokyo Tower at night; Tokyo Tower from below | pexels:36901001, pexels:32276362, pexels:3779201, pexels:34081931 | sin-tanktower, 10 January |
| the colonnade of St Peter’s Square; the columns of Bernini; the colonnade and a fountain, St Peter’s Square | pexels:11496923, pexels:13655857, pexels:31741852 | sin-columnspot, 10 January |
| Mont Saint-Michel from above; the mud flats in front of Mont Saint-Michel; Mont Saint-Michel in the sand at low tide; Mont Saint-Michel and its reflection; Mont Saint-Michel at night | pexels:9022674, pexels:8910672, pexels:17355940, pexels:18511571, pexels:18002540 | sin-notisland, 10 January |
| the Space Needle from below, Seattle; the top of the Space Needle; the Space Needle against the sky | pexels:10960707, pexels:30274225, pexels:5906865 | sin-halfhorse, 10 January |
| Charles Bridge from its tower, Prague; the bridges of Prague at dawn; the castle of Prague at night; the bridges on the Vltava, Prague | pexels:126292, pexels:18895542, pexels:3046347, pexels:442583 | sin-fivethirtyone, 10 January |
| two statues of Ramesses II, Abu Simbel; the front of the great temple of Abu Simbel | pexels:30468560, pexels:4102994 | sin-thousandcut, 10 January |
| light through the dome of the Louvre Abu Dhabi; the Louvre Abu Dhabi from the sea | pexels:17861187, pexels:15127414 | sin-lightrain, 10 January |
| an empty green bench under an olive tree; an empty bench in a park; an empty bench in the morning light | pexels:41487412, pexels:34230252, pexels:269176 | gms-buddybench, 11 January |
| a koala holding a tree, Australia; a koala holding a tree, Queensland, Australia; a koala asleep against a trunk | pexels:3569266, pexels:2610309, pexels:13241981 | gms-koalahug, 11 January |
| the crowns of pine trees from below; the crowns of trees from below; the crowns of trees in spring from below | pexels:19624315, pexels:34656190, pexels:589802 | gms-shytrees, 11 January |
| a tabby cat looking at us; a black and white cat looking at us; a black cat that is not impressed | pexels:26614972, pexels:39467051, pexels:18740852 | gms-stareseconds, 12 January |
| a yellow seahorse; a seahorse in blue water; a seahorse swimming | pexels:8887695, pexels:7868382, pexels:6123083 | gms-seahorses, 12 January |
| six friends with their arms around each other; friends at sunset with their arms up; six friends at sunset | pexels:7625042, pexels:853168, pexels:1250346 | gms-fivefriends, 12 January |
| the paw of a dog in a hand; a dog giving its paw; the paw of a dog in a hand | pexels:20195994, pexels:5705624, pexels:20195978 | gms-dogheart, 12 January |
| a diver by a reef; a diver going up; two divers in the deep | pexels:35206706, pexels:38069747, pexels:4816037 | gms-seapost, 12 January |
| a massage room, nobody in it | pexels:11774389 | sp-sharkspa, 8 January |
| a small restaurant, nobody in it | pexels:33846973 | sp-bonobodoor, 9 January |
| a gift shop | pexels:29989998 | sp-thankyoutrain, 3 January |
| Blue door of a Córdoba patio; Courtyard gate in Córdoba; Córdoba street with blue pots; Flower pots up a Córdoba wall; Córdoba windows with flowers; Empty tables on a terrace in Spain | pexels:22798478, pexels:13159189, pexels:36767353, pexels:2431829, pexels:8253695, pexels:29626516 | sp-cordobadoors, 9 January |
| a white coat and a stethoscope, made black and white | pexels:20100296 | sp-fakedoctors, 10 January |
| a raven on yellow; more of the plain background above it | pexels:33812123 | sp-ravenfeast, 10 January |
| a cake being cut | pexels:8447291 | sp-chaincake, 10 January |
| Ravens, very close: black and white; looking up; two on gold | pexels:20457651, pexels:16680291, pexels:13475623 | free |

Not to be used: the "Lite dataset" of the same site. Its terms allow only the training of models inside a company and forbid publishing any part of it.

## Photographs of NASA, by id

Free to use, in the caption "Photos: NASA" (with ESA for Hubble and Webb). `$P editor-kit/film/photos.py find sheet.jpg "words"` searches the library,
`$P editor-kit/film/photos.py nasa name=ID` fetches one whole. No recognisable face, no astronaut's voice, no badge in evidence in the films of
SocialPerks and Good Message Studio. The library's own description of a picture is the first source for a fact.

| What | id | Used |
|---|---|---|
| The Moon by the crew that flew around it in April 2026: craters, the whole Moon | art002e009282, art002e042013, art002e009627 | gms-moonscars, 31 December |
| The same: the arc, the edge between light and dark, one side | art002e010399, art002e009281, art002e010032 | free |
| The Earth beside, behind and setting behind the Moon, April 2026 | art002e009286, art002e009288, art002e021278, art002e021007, art002e009289 | free |
| The Earth rising over the Moon, 24 December 1968; the launch | as08-14-2383, S68-56001, S68-56050 | gms-saved1968, 31 December |
| Two galaxies like a rose; galaxies that smile | GSFC_20171208_Archive_e001885; GSFC_20171208_Archive_e000791 | gms-galaxyrose, gms-skysmile, 31 December |
| The golden mirror of the Webb telescope, a technician with a light, the Cosmic Cliffs | GSFC_20171208_Archive_e000079, GSFC_20171208_Archive_e000162; GSFC_20171208_Archive_e000967; carina_nebula | gms-goldscar, 31 December |
| Pillars, the Mystic Mountain, the bubble, the southern ring | GSFC_20171208_Archive_e000842, GSFC_20171208_Archive_e002074, GSFC_20171208_Archive_e000383, southern_ring_nebula | the Mystic Mountain in gms-hairline |
| Giant antennas in the desert | PIA23214, PIA13277 | free |
| Pluto and its heart | PIA19702, PIA19708, PIA20007 | free |
| The Moon landing: footprint, boot, the lander coming back with the Earth behind | as11-40-5877 (used), as11-40-5878, as11-44-6642, as11-37-5445 | gms and sowld, December |
| Saturn; the Earth over the Moon, 1972 | PIA17172; as16-120-19187 | free |
| the Hubble Space Telescope over the Earth; Hubble in orbit; the Hubble Deep Field, 1995 | PIA18165, s90-34002, PIA12110 | gms-atnothing, 4 January |
| a test subject on the simulator, 1965; the simulator outdoors, 1965; the first simulator, 1964 | LRC-1965-B701_P-06577, LRC-1965-B701_P-03495, LRC-1964-B701_P-01367 | sin-moonwall, 1 January |
| the torn parachute in the sea, 28 June 2014 | PIA18424 | sin-saucer, 1 January |
| DuAxel in the Mojave Desert; the front half leaves; the front half on a slope | PIA24108, PIA24109, PIA24110 | sin-splitrobot, 3 January |
| alone above the Earth; close, more black sky above; at work in the cargo bay; above the clouds, more black sky above | S84-27018, S84-27562, S84-27021, s84-27017 | sin-spacewalker, 3 January |
| the little tank and the tyre, 27 July 1995; the Convair 990 that landed the tyres; a landing on the bare rim | EC95-43199-7, EC93-41018-11, ED95-43234-1 | sin-tyretank, 3 January |
| the AD-1 from below; the positions of its wing, painted by NASA on the photograph; the AD-1 in flight | EC81-14632, EC80-12694, EC81-15846 | sin-crookedwing, 3 January |
| Helios near the ground, Hawaii; Helios over the coast; Helios from above; Helios over the sea | ED01-0209-1, ED01-0230-1, ED01-0209-6, ED03-0152-3 | sin-bigwing, 3 January |
| the rocket of the first X-43A lights, 2001 | EC01-0182-35 | sin-tensecplane, 4 January |
| a wheel of Curiosity on Mars, made brighter; the wheel and its tracks, 2012; the letters marked by NASA; tracks in the sand, 2014 | PIA17751, PIA16112, PIA16111, PIA18590 | sin-morsewheels, 4 January |
| the robot at the wheel, 2015; the robot gets out; the robot cuts the wall; its limbs | PIA19325, PIA19324, PIA19326, PIA19328 | sin-apebot, 4 January |
| the tentacles reach the cube; the tentacles hold it; the flying robot with its catch | iss072e593737, iss072e593717, iss072e593734 | sin-tentacles, 4 January |
| the penny before the launch; the penny on Mars, September 2012; the penny on Mars, close, 2013 | PIA15285, PIA16131, PIA17365 | sin-marspenny, 4 January |
| the arm over the Earth; one of its two hands, August 2026; the arm and its hand; the arm holds on to the station; the arm over Mozambique | iss072e576480, iss075e0014476, iss071e384199, iss071e403651, iss071e361950 | sin-walkingarm, 4 January |
| IceNode under the ice of Lake Superior, 2022; the camp on the ice north of Alaska, March 2024 | PIA26421, PIA26349 | sin-iceland, 4 January |
| Hubble with new solar panels, December 1993; the galaxy M100 before and after the repair; Hubble leaves the shuttle, April 1990 | sts061-99-002, 9408670, s31-151-008 | sin-blurrytelescope, 4 January |
| the antenna of Goldstone under the stars, September 2025; the same antenna at night | PIA26716, PIA17790 | sin-whisperdish, 5 January |
| the shield is lifted, June 2018; the shield close; the shield on the probe; the launch, 12 August 2018 | KSC-20180627-PH_GEB01_0043, KSC-20180627-PH_GEB01_0102, KSC-20180627-PH_GEB01_0057, NHQ201808120017 | sin-sunshield, 5 January |
| the same block from close; a flower on aerogel above a flame; the trace of an impact in the aerogel of the Stardust probe | PIA23343, 9701880, PIA02191 | sin-thinair, 5 January |
| the balloon of Echo 1 in its hangar, 1958; the balloon being filled, 1958; engineers look into the balloon, 1958; Echo 1 crosses the sky above the antenna of Goldstone, 12 August 1960 | LRC-1958-B701_P-03600, LRC-1958-B701_P-03598, LRC-1958-B701_P-03603, PIA21114 | sin-spaceballoon, 5 January |
| Palm Jumeirah from the Space Station, April 2005; the islands of Dubai from the Space Station, January 2010; the coast of Dubai from a satellite; Dubai at night from the Space Station | iss010e22273, iss022e024940, PIA12057, iss032e023718 | sin-sprayisland, 5 January |
| a kangaroo chewing grass, from the front; the same kangaroo against the sky; a kangaroo in Western Australia | inat:289544576, inat:289544626, inat:295224866 | gms-onlyforward, 6 January |
| a sulphur-crested cockatoo on a metal tray; two cockatoos beak to beak, made lighter; a row of cockatoos on a wire | inat:235018396, inat:255713276, inat:285768739 | gms-binbirds, 6 January |
| a family of smooth-coated otters; a smooth-coated otter walking; a smooth-coated otter in the water | inat:625956159, inat:747265284, inat:54997343 | gms-otterstop, 6 January |
| a yellow-crested cockatoo in Hong Kong; another one on a dome, Hong Kong | inat:13535815, inat:478305802 | gms-cityparrot, 7 January |
| a common wombat, Tasmania; a wombat between trees; the same wombat eating | inat:591962312, inat:353285615, inat:591962321 | gms-wombathole, 7 January |
| a quokka looking at the camera; a quokka and her young | inat:607889910, inat:451811662 | gms-giantrat, 7 January |
| a rhinoceros hornbill on a branch; a rhinoceros hornbill in flight, Sabah; a rhinoceros hornbill from close | inat:771723223, inat:586604774, inat:519919643 | gms-treewife, 8 January |
| a kea from the front; a kea at sunset; a kea in flight | inat:250808549, inat:172959642, inat:166915208 | gms-keajoke, 8 January |
| a kangaroo with her young in the pouch; two quokkas; a kea from close; wombat and beaver faces | inat:301749906, inat:451811655, inat:176454211, inat:676351847 | free |
| the inflatable shield at NASA Langley, 2013; the same shield before it is filled; the launch of 10 November 2022 | LRC-2013-00359, LRC-2013-00360, KSC-20221110-PH-JND01_0002_ | sin-pooltoy, 5 January |
| a great nest of sociable weavers; another nest, from below; a sociable weaver; a nest in a leaning tree; nests in an acacia | inat:418904260, inat:53523423, inat:178606043, inat:341744618, inat:366352805 | sin-birdblock, 5 January |
| the X-29 in flight, 1991 | EC91-491-07 | sin-backwings, 5 January |
| a nest of weaver ants, two leaves sewn together; weaver ants on a leaf; a weaver ant from close; the white silk on the edge of the leaves; a whole nest in a tree | inat:762639673, inat:338356121, inat:358168816, inat:762639700, inat:4542138 | sin-babyglue, 5 January |
| the bower of a satin bowerbird with its blue things; a male satin bowerbird; a green satin bowerbird, a female or a young one; a male at a bird bath | inat:622196565, inat:73320232, inat:53260943, inat:79054742 | sin-bluegallery, 5 January |
| the mound of African termites, Namibia; a termite soldier from close; termites at work; another mound, Namibia; a termite in the soil of the mound | inat:760018142, inat:460393103, inat:15128503, inat:565716657, inat:459250116 | sin-blindtower, 5 January |
| the mud nest of a hornero; a rufous hornero; a hornero with food beside its nest; a hornero on a fence | inat:331524592, inat:470347263, inat:760553716, inat:466642999 | sin-birdoven, 5 January |
| Pluto seen by New Horizons, colours enhanced by NASA; more black sky above it | PIA19952 | gms-plutoheart, 2 January |
| a colugo and its baby, Mandai, Singapore; a colugo on a trunk, Bukit Panjang, Singapore; the same colugo from close | inat:737480633, inat:746332068, inat:746332093 | gms-flyinglemur, 3 January |
| a black swan cleaning its feathers, Australia; a black swan by the shore, Port Fairy, Australia; a family of black swans at sunset, Canberra | inat:310591138, inat:631186472, inat:217081860 | gms-blackswan, 3 January |
| a water buffalo on a beach, Hong Kong; a herd resting on the sand, Hong Kong | inat:387320158, inat:387320182 | gms-beachbuffalo, 4 January |
| a sun bear standing, Sandakan, Malaysia; a sun bear sitting on a log; a sun bear walking | inat:618612418, inat:347773701, inat:742034924 | gms-suitbear, 4 January |
| a sheep with a long fleece, lying in the shade; sheep on a hill; a round woolly sheep | inat:203078293, inat:484878061, inat:494954976 | gms-woolsheep, 4 January |
| an orangutan looking at us, Borneo; an orangutan with a hand on its mouth, Borneo; a mother orangutan with her baby, Borneo | inat:390616760, inat:651958433, inat:642933232 | gms-ahmeng, 5 January |
| a pink dolphin at the surface; the sea off Lantau with a dolphin | inat:633489179, inat:36516947 | gms-pinkdolphin, 5 January |
| a proboscis monkey on a branch, Borneo; a proboscis monkey in Sarawak, Malaysia; a proboscis monkey looking down, Borneo | inat:651315368, inat:472911056, inat:651329224 | gms-bignose, 6 January |
| a rafflesia, Ranau, Sabah; a rafflesia, Tambunan, Sabah; a rafflesia, Ranau, Sabah; another flower | inat:641771737, inat:617487885, inat:228142009 | gms-stinkflower, 7 January |
| a platypus swimming, Hamilton, Australia; a platypus in a creek, Queensland; the same platypus | inat:348644531, inat:24452347, inat:24452342 | gms-fakeanimal, 8 January |
| a white old Risso’s dolphin at the surface; a Risso’s dolphin and its group; a Risso’s dolphin looking out of the water | inat:167787223, inat:596211296, inat:528902797 | gms-shipfriend, 8 January |
| emus walking in a field, Australia; a group of emus crossing a road; the same emus from the side | inat:193459799, inat:123679825, inat:193460015 | gms-emuwar, 9 January |
| two little penguins in a nest box; the mouth of a burrow among the plants; a little penguin at night | inat:248915714, inat:371655271, inat:668815799 | gms-penguinroad, 9 January |
| a lyrebird looking for food, Dandenong Ranges, Australia; a lyrebird in the forest; the same lyrebird | inat:457182144, inat:616612220, inat:457182176 | gms-cryingbird, 10 January |
| a male satin bowerbird on a stone bath, Australia | inat:79054730 | gms-bluehouse, 10 January |
| a polar bear walking towards us; the face of a polar bear; a polar bear on its back on the ice | inat:312611132, inat:312611076, inat:308842906 | sin-nowhitebear, 5 January |
| a yellow slime mould on wood, from close; the slime mould on a trunk; its network on a log | inat:9986808, inat:506981902, inat:506981710 | sin-slimerail, 6 January |
| a kingfisher with a fish in its beak; a kingfisher on a branch; a kingfisher seen from the front | inat:4172736, inat:750395169, inat:344216131 | sin-beaktrain, 6 January |
| a blue Morpho butterfly on dry leaves; the brown side of a Morpho butterfly; a Morpho butterfly with its wings open; the brown side of a wing with a blue edge | inat:589464944, inat:110525319, inat:12593068, inat:580038951 | sin-noblue, 6 January |
| a humpback whale with a fin in the air; the head of a humpback whale with its bumps; a humpback whale jumping; a humpback whale jumping, from closer | inat:722924314, inat:447002666, inat:722924299, inat:722924325 | sin-wrongwhale, 6 January |
| the trap of a Venus flytrap from close; a Venus flytrap on the ground; many traps together; open traps in the grass | inat:67856062, inat:67856116, inat:527131867, inat:707447228 | sin-countplant, 6 January |
| a barn owl on a branch at night; the feather of a barn owl; a barn owl flying towards us; a barn owl flying over the reeds | inat:457690147, inat:54597333, inat:59908883, inat:258284805 | sin-quietowl, 6 January |
| a mantis shrimp looking out of its hole; a mantis shrimp from the side; a mantis shrimp with all its colours; the eyes of a mantis shrimp | inat:451267494, inat:724415905, inat:724396837, inat:451267482 | sin-punchshrimp, 6 January |
| the face of a jumping spider; a jumping spider on a leaf; a jumping spider seen from the side; a jumping spider looking at the camera | inat:90623943, inat:323750984, inat:160411770, inat:648814191 | sin-spiderlens, 6 January |
| a gecko climbing a glass; a gecko on a wooden ceiling; a gecko going down a wall; the eye of a gecko | inat:57225877, inat:238457414, inat:381360091, inat:238457395 | sin-glassfoot, 6 January |
| a potato plant | inat:81847797 | sp-guardedpotato, 7 January |
| the mouth of a pitcher plant; pitcher plants in the forest; a red pitcher plant; a long green pitcher plant | inat:390605576, inat:357900931, inat:22873566, inat:416842048 | sin-slipplant, 7 January |
| a yellow boxfish; a boxfish over the sand; a boxfish against the light; the blue dots of a boxfish | inat:336280180, inat:205364299, inat:77543226, inat:168474476 | sin-boxcar, 7 January |
| burrs in the shade; the heads of a burdock; the hooks of a burr | inat:233042620, inat:143187028, inat:301802738 | sin-dogvelcro, 7 January |
| the print of a boot on the Moon, 1969; the Earth seen from Apollo 11; an astronaut on the ladder of Apollo 11 | 6901250, as11-36-5355, as11-40-5868 | gms-moonmessage, 7 January |
| a tawny frogmouth, Ringwood, Australia; the face of a tawny frogmouth, Heathmont, Australia; two tawny frogmouths, Ringwood East, Australia | inat:270977433, inat:344713698, inat:351915544 | gms-grumpybird, 8 January |
| Cape Hatteras seen from Apollo 9 | as09-20-3128 | sin-walklight, 8 January |
| a tuatara, New Zealand; the same tuatara from above; a tuatara out of its burrow, New Zealand | inat:574143910, inat:574143917, inat:574141206 | gms-oldfather, 8 January |
| an orangutan with her young one, Borneo; an orangutan in a tree, Sumatra; an old orangutan resting | inat:651399938, inat:627966489, inat:771744255 | gms-newbed, 8 January |
| the Earth seen from space; the lake of the dam seen from space; the Earth between day and night | PIA18033, PIA15655, GSFC_20171208_Archive_e002131 | sin-slowearth, 9 January |
| black-faced spoonbills by the water, Taiwan; a black-faced spoonbill, Taiwan; a black-faced spoonbill looking for food, Taiwan | inat:462897148, inat:363315409, inat:669962775 | gms-spoonbill, 9 January |
| a female superb fairy-wren, Scoresby, Australia; a male superb fairy-wren, The Basin, Australia; a female superb fairy-wren, Ringwood, Australia | inat:259933335, inat:439619513, inat:677007571 | gms-eggpassword, 9 January |
| a ball of water floating over a hand, Space Station; the visor of an astronaut outside the Space Station; the edge of the Earth at night from the Space Station | iss072e069743, iss073e0008235, iss073e0920829 | gms-spacetears, 9 January |
| a kererū on a branch, Auckland, New Zealand; a kererū flying, Tiritiri Matangi, New Zealand; the same kererū, Auckland | inat:29416891, inat:465746678, inat:29416886 | gms-drunkpigeon, 9 January |
| an emu in the shallow water, Coorong, Australia; an emu with its young ones | inat:243576849, inat:123679809 | gms-emudad, 10 January |
| Wollemi pines in a garden, Scotland; the leaves of a Wollemi pine; the cone of a Wollemi pine, Utrecht | inat:162625681, inat:30403943, inat:474573178 | gms-secretforest, 10 January |
| the face of a flounder on the sand, Mexico; the two eyes of a flounder, Red Sea; a flounder on the sea bed, Hawaii | inat:622573238, inat:149912924, inat:343721190 | gms-flatface, 10 January |
| glow-worms at night, Omori, New Zealand | inat:321042371 | gms-notstars, 10 January |
| a rain tree, Buga, Colombia; the flowers of a rain tree, Dandeli, India; the leaves of a rain tree, Jamaica | inat:417124289, inat:353313492, inat:59236120 | gms-raintree, 11 January |
| a northern royal albatross flying, New Zealand; northern royal albatrosses on a rock, New Zealand; a northern royal albatross on its nest, New Zealand | inat:276577278, inat:383916210, inat:383916150 | gms-yearapart, 11 January |
| the rover Curiosity on Mars, a portrait made by itself; Curiosity next to a dune on Mars; Curiosity covered in dust, Mars | PIA16239, PIA20316, PIA22486 | gms-marsbirthday, 11 January |
| a red crab on a rock, Christmas Island, Australia; red crabs on the shore, Christmas Island; red crabs on the forest floor, Christmas Island | inat:248249776, inat:248252577, inat:416161678 | gms-crabroads, 11 January |
| the launch of Voyager 1, 5 September 1977; the golden record before the launch, 1977; two engineers fix the golden record to Voyager 1, 1977 | PIA21747, PIA21741, PIA21740 | gms-heartbeat, 11 January |
| the Sun rising over the edge of the Earth, Space Station; the space shuttle Discovery and the sunrise, 1988; a sunrise from the Space Station | iss073e1068530, s26-46-048, iss074e0784492 | gms-wakesong, 12 January |
| the rover of Apollo 17 on the Moon, December 1972; an astronaut of Apollo 17 on the Moon; the valley where Apollo 17 landed | AS17-140-21493, as17-134-20382, as17-145-22162 | gms-moonletters, 12 January |
| an Australian magpie; a young Australian magpie; two Australian magpies | inat:333650184, inat:359937895, inat:95888386 | gms-magpieface, 12 January |
| Skylab without its shield, seen by the first crew (SL2-04-248); fixing the rods to the parasol, Houston, 23 May 1973 (S73-26380) | sl2-04-248, S73-26380 | sin-skyumbrella, 2 January |
| a young bonobo at a door, not one of those of the study; a bonobo eating; two bonobos; a bonobo resting | inat:31057286, inat:31056901, inat:31057134, inat:31056644 | sp-bonobodoor, 9 January |
| a pocket gopher at its hole, California, Thomomys bottae, a close relative; the same gopher; the same gopher, out of its hole; the northern pocket gopher, the species of the experiment, Ashford, Washington; Lupinus lepidus, the plant of the experiment, Oregon; Lupinus lepidus, close | inat:127071536, inat:127071968, inat:127072014, inat:587167558, inat:552579254, inat:552579241 | gms-gophers, 5 January |
| Mars Exploration Rover 1 with its airbags folded around it, 2003; the path of the bounces; the shadow of Opportunity on the plain it bounced across | KSC-03pd1577, PIA05227, PIA05657 | sin-marsbounce, 3 January |
| the wall of horns; the whole chamber; the cover of Orion in front of the horns | jsc2022e045294, jsc2022e045295, jsc2022e045292 | sin-screamwall, 4 January |
| the rig in 1959, a man strapped in the middle | GRC-1959-C-52235 | sin-tumblecage, 5 January |
| Skylab with its one big wing open, February 1974; the jammed wing before the spacewalk, 1973; Conrad and Kerwin on the spacewalk of 7 June 1973; NASA artist’s concept of the spacewalk, June 1973; Skylab over the Amazon, July 1973; Skylab seen by its first crew as they left, June 1973 | sl4-143-4706, sl2-001-120, sl2-100-799, S73-27508, 7045828, sl2-07-651 | sin-stuckwing, 6 January |
| spotted sea star on reef; comet stage on palm in Kenya; white and red sea star; unequal arms, Cocos (Keeling) Islands; arm on sand; Linckia among rocks | inat:244234428, inat:60021402, inat:71820145, inat:416122341, inat:343720342, inat:162098920 | gms-cometarm, 6 January |
| Austruca perplexa in Australia; Austruca perplexa in Australia; Austruca perplexa in Australia; Austruca perplexa in Australia; Austruca perplexa in Australia; Austruca perplexa in Australia; Austruca perplexa in Australia | inat:363617044, inat:449313475, inat:614721877, inat:358739481, inat:614722084, inat:705187312, inat:705187420 | gms-clawdate, 6 January |
| Xanthorrhoea australis in Australia; Xanthorrhoea australis in Australia; Xanthorrhoea australis in Australia; Xanthorrhoea australis in Australia; Xanthorrhoea australis in Australia; Xanthorrhoea australis in Australia; Xanthorrhoea australis in Australia | inat:81289814, inat:713013381, inat:419198203, inat:419198174, inat:444174276, inat:588700054, inat:444174234 | gms-burntbloom, 8 January |
| the Earth, Africa at the centre, EPIC camera | GSFC_20171208_Archive_e000676 | gms-earthbelly, 5 January |
| a model capsule under the cloth wing in a Langley wind tunnel, 30 June 1961 | LRC-1961-B701_P-04369 | sin-curtainwing, 11 January |
| a greater honeyguide, Tanzania; a greater honeyguide, Mozambique | inat:443515134, inat:541592635 | sp-honeyguide, 10 January |
| Arabella, NASA S73-34206; more black above her; her web, NASA 9513727; Arabella on her web, NASA SL3-108-1307 | s73-34206, 9513727, sl3-108-1307 | gms-spacespider, 9 January |
| Crested grebes in New Zealand; Crested grebe in Australia; Great crested grebes in the Netherlands; Great crested grebes in Romania; Great crested grebe in the Netherlands | inat:28673497, inat:320748906, inat:37588706, inat:627037774, inat:106754887 | gms-twohearts, 7 January |
| Australian shingleback, tail, tongue and head (Tiliqua rugosa) | inat:492181420, inat:492181792, inat:363093130, inat:492181309, inat:492180155, inat:472665462, inat:152216011 | gms-whichend, 10 January |
