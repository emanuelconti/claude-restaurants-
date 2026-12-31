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
| New York, Times Square | 1496442226666-8d4d0e62e6e9, 1602940659805-770d1b3b9911, 1534270804882-6b5048b1c1fc | sp-ballwait, 31 December |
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
| Madrid; Barcelona, Casa Batlló | 1539037116277-4db20889f2d4, 1543783207-ec64e4d95325; 1579282240050-352db0a14c21 | free |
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
| Dubai, the Burj Khalifa | 1533395427226-788cee25cc7b, 1582672060674-bc2bd808a8b5, 1512453979798-5ea266f8880c | sin-windtower, 31 December; sp-twosunsets, 1 January |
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
