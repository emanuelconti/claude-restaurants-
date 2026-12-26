# Photos already looked at, by subject

Every photo below was looked at on 25 December 2026 and was free that day for SocialPerks and Sowld. Search the subject,
then, before drawing:

```bash
python3 editor-kit/photo_desk.py used  <ids>            # free = no post of the last three weeks or of the future shows it
python3 editor-kit/photo_desk.py sheet /tmp/a.jpg <ids> # side by side, a red mark at each tenth of the width for the crop
python3 editor-kit/photo_desk.py zoom  /tmp/b.jpg <id>:0,0,0.5,0.5   # brands, names, years and faces only show here
```

- A number is a Pexels photo: `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&w=1600` (`w=2400` when
  you crop a wide one). Credit `{"by": "Pexels", "license": "Pexels licence"}`. A few exist only as `.png`: same address with `.png?...&fm=jpg`.
- Any other id is NASA: `https://images-assets.nasa.gov/image/<id>/<id>~large.jpg`. Credit the author written here, licence `NASA media`.
- Two photos of the same shoot side by side look like one: take one per post. The neighbours of a good id (one number more, one
  less) are often the same shoot.
- Found a new one, good or bad? Add its number to the right line in the same commit as your post.

## SocialPerks: going out
- **Friends laughing at a bar:** 3851467 (beers), 5529910, 5055273, 16374148, 5163407 (three men cheering), 5858087 (woman at the
  counter), 6531477 (two women, red light), 36766082 (shouting at the TV), 7149130 (round a fire), 4670632 (two with phones), 4880334 (wine on a roof)
- **Toasts:** 12955617, 6314564, 27177207, 3937549, 5791661, 5791668, 8922195, 7221223, 6762303; champagne 19696523, 12932653
- **Alone at a table:** 3951666, 3764483, 3756689 (women eating), 3926218 (elegant room), 29394570 (man at a long bar)
- **Empty tables and bars:** 5490965, 9381044 (bars), 8495947, 34429971 (elegant, dark), 16051801 (two chairs at night), 18829799, 32914568, 12835289
- **Waiters, chefs, owners:** 4921153 (taking the order), 6816413 (the bill), 3738954 (barmaid), 10934014 and 17346296 (a chef's hand on the
  plate), 12209739 (kitchen through the glass at night), 5530264 (beer tap), 36729737, 36729739, 4349834, 6205515 (owners at the counter)
- **Writing on a pavement board:** 9050676, 9050677, 9050679, 9052292 ("Weekend special")
- **"Open" signs, in English:** 12941772, 20185381, 19818223, 4473099, 7590691
- **Paying:** euro notes 3671148 (100 €), 31550977 (200 €), 3943726, 3943732, 3943745, 6684775; card or phone 6684769, 4199524, 4199526,
  30243609; empty wallet 8719570, 7927422; piggy banks 19693211; dollars, only for Sowld 5900187
- **Photographing the food:** 9789495, 3872253, 4692171, 4552987. **Menu in the hands:** 6327144 (black and white)

## SocialPerks: food and drink
- **Tapas from above:** 9271980, 40077757, 14009277, 21327964 (cut the top: a wine's name on the board); whole table 17761081; pasta 6213740
- **One dish:** tortilla 14941249, olives 4109907 and 29204446, prawns 17478675 and 8250763, paella 8969237, 19524049 and 16743523, anchovy and
  tomato toast 30036946, fish on ice 29969426 and 28916474; market stall 14227485
- **Bread:** 37593667 and 37593668 (cut the bottom: a leaflet), 29380180 (with wine), 7140293. **Drinks:** 34437244, 7320983, 12540671
- **Calçots:** on the fire 11022268, 11022269; raw 11022366, 11022367; spring onions 15220072, 4965200, 8599718, 12355715
- **Sweets and baking:** nougat 37124551, almond bars 14513406, milk and cookies 9249426 or 9249430; flour, eggs and butter 8108043, 8108105,
  13112020, 5446848, 7965896; whipping cream 19359992, 5908003, 7966397; almonds 5035250, 5254824, 4051121
- **Coffee:** 41637790, 10566233, 34062928 and 7953878 (in bed), 7993284 (mug and snow), 40542974 (blanket on a balcony), 4262634 (moka pot)
- **Dinner by candlelight:** 20154199, 6839642, 6840077

## SocialPerks: people, home, days
- **Family at the table:** 3807571, 8507684, 8507666, 5591173, 5591231, 5591207, 4262167. **Babies:** 5083230, 5083243, 5083238
- **Adult and child:** 1405833 (on his shoulders), from behind 40427098, 20887435; at night 19751367, 18652892. **Asleep:** 5801245, 6670075
- **Presents:** tying the ribbon 6074049, opening 6970008, 6210153, 5859771; giving 5847931 (card "Thank you"); opening a card 8716080; note
  "Thank you" 11341894. Our own gift is in `editorial/sources/2026-12-gifts/`: still free `es-club-rise`, `es-club-open` (padel), `es-corte-open`, `es-peluqueria-closed`, `es-cunada-closed`, `es-cunada-open`
- **Christmas:** 6691254, 6517758, 6113547 (jumpers and hats), 6305602 (child and tree), 6146617 (cards); lights 6132659, 242422, 29733161, 20877069
  (Seville), 29751763 (Madrid). **After the party:** 5716197 to 5716214 without 5716200, 5716201, 5716211 and 5716212 (some say "Happy New Year")
- **Phone:** at night 26559068, 26559074, 5609453, 6372168; at home 7283501, 36715268, 7556573; laughing on a call 7581015; charging 14799193, 1202575, 947407;
  a QR on a screen 278430
- **Waiting or bored:** 17795620, 39910810 (café), 8054847 (couple on a sofa), 4172984 (child and homework), 6799973 (ill, with headphones)
- **Sofa and TV:** 7314979 (pizza), 4009038, 6274780. **Bed and lamp:** 6940346, 6940880
- **What to wear:** 35745271, 35745273, 9788903, 6347609 (clothes on the bed); on a chair 9899496, 8408539, 60342, 5710120, 40382810, 8112950 (one shawl); coats 5490207, 7790205; baby shoes 13822967
- **Dirty dishes:** 6248900, 16955291, 6722740
- **Clocks:** 129736 (midnight), 6133072, 69357, 33002031, 552598, 210528, 280257, 552774, 859895 (pocket watches); hourglass 39618788
- **Calendars and lists:** 41550563 (June 2027), 41550564 (March 2027), 8581118 (writing on one), 1059382 (a week drawn by hand), 14807516 ("Big plans");
  handwritten lists 5717413, 5717425, 5717455
- **Old photos in the hands:** 8057338, 6218024, 40570704, 38821863 (albums), 4960133, 6565246 (boxes), 10272700, 15124800, 9885409, 6633420 (framed), 13893340, 15756565
- **Old books:** 1770645, 204570, 36134868, 36134864, 14819818, 11882036, 10476865; typewriter 101710
- **Weather:** rain on glass 9488191, 35289985, 28993172, 9248407; umbrella lost 13730882 (in a tree), 30593977 (on the water); winter walks 6012829,
  6012818, 7446739, 16309189
- **Sea:** one person on the beach 10631889, 34284347; only water, dark 40590628, 3560139, 26646658, 26634778, 34155538, 32635228
- **Animals:** dogs running 13446979, 11697753, 15734266, 24860707; dog and bowl 16239441, 790616; camels 9351229, 33707342, 28902520, 34275850, 8973086
- **Trips:** maps 7010195, 5966311, 5225254, 8869354, 5225278. **Funny:** paper bags on heads 5589908, 5589858; notes on foreheads 7793924
- **Sport:** football 16493254, 15157518; runners 2526878, 5310739

## SocialPerks: hair, beauty, gym
- **Hairdresser at work:** 7755222, 7755251, 17784004, 29555682, 20224385, 4981476, 6503329, 6503332, 2799605, 7388964, 10024235, 18503604, 1453005, 6487888, 3992879
- **The place:** empty chairs 9703068, 34865582, 9146943, 7697709, 3993293; from behind 7518736; waiting 3992877; reception 8834029; cleaning 8834022
- **Tools:** 7697712, 7518712, 3992870, 3992878. **At home, mirror and brush:** 7320796, 7321230
- **Gym:** greeting 6740299, 6740295; coach and client 39219659, 39219680; after training 3854764; empty 17211446; dance class 39205165; yoga mat 4498609, 6740754, 3823203

## Barcelona and Spain
- **Sagrada Família:** 30823574 is the newest look; 14576259, 2567935, 17697782, 4219066, 10832077, 15616255, 14365080 show it before the central towers
- **Casa Batlló:** 16041809, 34960354, 22662073, 13073618. **La Pedrera:** 11829023, 17590492, 51358, 11816175, 17697778. **Park Güell:** 27278819, 18957017, 15907217, 14527233
- **Streets and squares:** 16086910, 32422832, 5237385, 19787802, 20882594 (Bisbe bridge), 8298825 (cathedral), 10419816 (Boqueria), 16841065 (plaça d'Espanya),
  28826809 (Columbus and a taxi), 33742995 and 38411817 (from above), 25185473 (lifeguard tower, "Salvament")
- **Elsewhere:** 12313586 (Alhambra), 30359825 (Albaicín), 34946149 (Seville at night). **From space at night:** iss030e010008 (Spain and Portugal, superb), iss032e012070 (the city of Valencia), iss072e000922 (the Mediterranean, dark)

## Sowld: robots
- **Arms and hands:** 8439064 (old scientist), 8438923 (chess), 8438970 and 8438966 (a flower), 8386435 (a spoon); human and robot finger 36779651, 8386422, 8849283
- **Small white humanoid:** 8294560 (whole), 8294553, 8294559 (arm); with children 8294678, 8294681, 8294824, 8294829, 8294803, 8294788, 8295060; another robot and a child 32998845
- **Others:** desk robot 8566454, 8566456, 8566458; delivery robot 8566578, 8566572; purple robot dog 18889477 (cut the boy away); drone 336232
- **Children building one:** 7868890, 7869034, 7750751 (cut the top: "Next")
- **Robot kit on yellow:** chassis 35673068, 35673075; wires 35673080, 35673082; wheels and battery box 35673084, 35673086; breadboard and batteries 35673090; boards 35673120, 35673122 to 35673127
- **Driving something:** 11139327 (drone remote), 38042807 (its screen speaks Spanish), 11484628 (joystick), 41145603 (tractor cab)

## Sowld: workshop, electronics, office
- **At the machine:** 9242171, 9242177, 9242180 (CNC), 9242911 (screwdriver on a robot), 9242162, 9242173, 9242176, 34194561, 26050140 (3D printer), 34207358 (measuring)
- **Welding:** 34194569, 34194572. **Motors:** 34207366, 34194560, 34194564. **Parts in order:** 9666305
- **Boards and wires:** 40361404, 40582919, 6385893, 4705607 (in the hand), 9242887, 33694019 (testing), 2332885, 3616742, 19166565 (cables), plugs 24245332, 11163464, sockets 5691588, 5691589
- **Tools and screws:** 12657532, 37662324, 3855334, 8985920, 41218232 (cut the top: a name on the jacket); hex keys 5691664, 36694136, 36694109, 5691647, 5691648; screws 5853928, 38575500, 5691654
- **Warehouse:** 34207362 (automatic forklift), 34207364 (empty aisle), 34207365, 34207363 (tubes), 34908275 (pallets), 20783980, 5317153 (crates), 7464192, 6847289 (tape)
- **Screens and drawings:** 19895919, 3913017, 7504746 (CAD), 14151561, 5292194, 6282077; servers 17323801 ("Network-2"), 17489153, 5408005; empty office 5483245; lenses 3616964, 5072650
- **Warnings:** 4447140, 5104823, 16231473 (tape), 25473524 (wet floor), 34194571

## Sowld: NASA (width x height of the best file)
"large" is 1920 wide unless a size is written. "D" is a drawing or an artist's view: say so or do not use it as proof.
- **Hubble in orbit:** s125e012033 (superb), s125e012036, S109E5700, S109E5704 (the last three have a caption strip at the bottom: cut it), sts061-57-021 (tiny, beside the Moon, orig 2400x1558)
- **OSIRIS-REx capsule in the desert, 24 September 2023** (NASA/Keegan Barber): NHQ202309240002 and NHQ202309240019 (superb), NHQ202309240001, NHQ202309240004, NHQ202309240005, NHQ202309240020, NHQ202309240022; named scientists in NHQ202309240007 and NHQ202309240018
- **Spirit and Opportunity:** PIA04422 (both with little Sojourner), KSC-03pd1576 and KSC-03pd1577 (Opportunity in its airbags, 10 May 2003), PIA05043 (roll-off test, orig 1920x1080), PIA12352 (sandbox), PIA08812 (at Victoria, from orbit, 1176x942), PIA21494 and PIA15038
  (landing places from orbit, orig 2558x2014 and 2080x1393), PIA16442 and PIA15114 (themselves from above), PIA05273 and PIA16139 (the "berries", orig 2058x1092 and 1809x1856, black edges), PIA02055 (layered rocks, 1021x1024), PIA03230 D (orig 2400x1350), PIA04240 D
- **Pathfinder and Sojourner, 1997:** PIA00611 (orig 1280x960), PIA01551 (orig 1099x572); three generations of rovers PIA11436 (orig 1107x827)
- **Curiosity:** selfies PIA20316 (1799x1920), PIA22960 (1920x1786), PIA19142 (1920x983), PIA16937 (1338x1919), PIA24173 (used 22 December), PIA19808 (used 25 December); sulphur crystals PIA26307 (orig 1607x1196);
  its parachute in the wind tunnel, 2007 and 2009, PIA10208 (orig 2048x1536), PIA11995
- **Perseverance:** building it PIA23267 (the team's selfie, all in masks), PIA23268, PIA23586, PIA23519 (the hall from above), PIA22342, PIA23770; name plate PIA23766; seen while landing PIA24270 (orig 2121x1196); its broken landing gear PIA25218 (very wide); sample tubes PIA25736, PIA25738, PIA25663, PIA25340 (1200x1648);
  its twin on Earth PIA23964, PIA24526 (people in white coats)
- **Mars from orbit** (orig 2880x1800): PIA17636, PIA18832, PIA22870, PIA22349. **Phobos:** PIA10367, PIA10369 (colour). **InSight** D: PIA22571
- **Station robots:** arm and Earth iss006e43973, iss051e010470, iss035e012488 (portrait, with the Moon), iss035e012554, iss035e012572, iss035e018172, iss038e015270 (from a window), iss073e0490038 (at sunrise, dark), iss035e012143 (pink light);
   iss026e025051 (Dextre, cut the strip), iss030e075365 (Robonaut, portrait 1275x1920), iss067e382675 and iss072e593737 (Astrobee); torn solar wing s120e008251
- **RoboSimian at the DARPA challenge:** PIA19324, PIA19325, PIA19326, PIA19328, PIA18565 (orig 1500x1177). **VIPER:** GRC-2021-C-00635 (a wheel in the sand)
- **Astronaut flying free, 1984:** S84-27031, S84-27023 (above the cargo bay). **Artemis II launch, 1 April 2026:** SLS_MAF_20260401_ArtemisIILaunch_01, SLS_MAF_20260401_ArtemisIILaunch_08, SLS_MAF_20260401_ArtemisIILaunch_09 (portrait), NHQ202604010310 (the crowd)
- **Planets:** Jupiter PIA04866 (1536x1920), PIA00014 (895x848), PIA00343 (840x840); Io PIA00318 (orig 2572x1286); Saturn's hexagon PIA17652 (1024x1024); Mercury PIA19419 (four globes), PIA12051 (two, 683x1400), PIA13823 (a strip, orig 4425x1600), all in false colours; Uranus PIA18182 (orig 1720x1720); Miranda PIA18185 (571x574, too small alone);
  the Moon's south pole PIA13523 (orig 1521x1521, cut the words in the corner); a galaxy GSFC_20171208_Archive_e000117
- **Voyager:** golden record PIA21741 (orig 1760x2227), PIA14113 D (981x552); PIA04495 D, PIA17049 D and PIA21839 D (1280x720)
- **Earth and others:** iss073e0299808 (sunrise through a window), Antarctica GSFC_20171208_Archive_e000907, GSFC_20171208_Archive_e000909, GSFC_20171208_Archive_e000910; the Pleiades supercomputer ARC-2008-ACD08-0272-004 (Dominic Hart)
- **Sizes that do not exist answer 403 or 404:** no "large" for PIA00124, PIA00063, PIA00234, PIA00703, PIA09491, PIA12007, PIA14111, PIA14944, PIA17170, PIA17751, PIA17945, PIA18536, PIA18566, PIA19400, PIA20012, PIA23622, PIA23896, PIA24178, PIA26309, EARTH_DAY_2019_WEB, jsc2004e03468;
  only "large" for PIA26716. `photo_desk.py sizes <id>` says which files there are

## New on 26 December (all used on 8 January, not again before 23 January)
- **SocialPerks:** tortilla sandwich 25049048 (cut the right: words on a cup), eggs in a bowl 4110237, potato and knife 6636764, oil into a pan 4910221 and 10432636, onions 872400, phone and laptop on a terrace 7803363, Barcelona's driverless metro 13082273
- **Sowld:** multimeter 6349399 (small maker's name), soldering iron 7639432 (right half), man in safety glasses 9242279, wire cutters 6412540, caliper 36003972, phone cameras 41268579, hand on a mattress 7298235, baby with a bottle 17677950, glasses 12353761, foil blanket 6144433
- **Looked at and refused:** 10600087 (a brand on the mattress), 28231807 (a brand on the caliper), 14883747 (pitta and pomegranate, not Spanish), 5206950 (an otoscope, not a thermometer), 5098043 (Stockholm's metro)

## Never use
- **Another country or place:** the whale skeletons 16230735, 28798491, 10276022, 13384500 and 28002463 are in London; metro 8250380 is Izmir and 19167804 Ankara; 30811284 is Valencia; 19479354 looks like Hamburg; 12831606 and 12831608 are a coal plant
- **Words that give it away:** 29307537 (Turkish prices), 9809603 (Russian), 6892906 (Chinese), 14647295 (a receipt with GST 7%), 2451622 (posters with city names), 6917037 (a name and an address), 15681085 and 14250841 (shop signs), 12935076
- **A brand or a venue's name:** 34164499, 19664892, 26863813, 864939, 14805033, 8566562, 3912373, 6704941, 34552811, 3862367, 4424675, 9811854, 15047605, 13958754, 13958194, 38040016, 40062734, 40062648, 38042837
- **A film or a character:** 27119954, 36252245. **Little clothing:** 8454354, 8455167, 8454339, 8907364
- **Readable titles, signs, flags, names, years, or a licence we cannot use** (not listed one by one): 6456136, 7544437, 6669795, 29607924, 3874041, 10402987, 5894435, 6059695, 19436350, 29873486, 36692505, 31544800, 21327956, 21327968, 35072827, 35072828, 35072831, 28801919, 4497733, 29840323, 2461982, 31155820,
  19938957, 14565658, 27443989, 11288682, 4243302, 5858201, 5858214, 15723976, 11022188, 8566618, 8566528, 8566535, 8566474, 19319639, 3912948, 9424910, 4315471, 4577379, 8391346, 6555033, 34194567, 34194566, 34194558, 18471441, 17224231, 6280393, 29833970, 14018023, 5137961, 1010513, 16681089,
  37492294, 5239803, 5239818, 29320998, 19730401, 17070805, 17699592, 12919925, 14756354, 844874, 844873, 17706652, 34506359, 9036980, 15556833, 39234197, 33592298, 35147280, 36522030, 36522032, 8566622, 8566624, 19895882, 30584033, 5716201, 5716211, 17671110, 32845698, 34524983, 6612708, 15272650,
  20329562, 28982704, 39104917, 6015271, 16564254, 12507862, 30044236, 19982730, 32903550, 27857254, 18704327, 19915775, 19915780, 6408402, 1841581, 7475262, 7219367, 6517896, 9003003, 4350223, 14299948, 5900092, 19447862, 34433466, 31069062, 31069064, 33003586, 11648178, 14410382, 15628475,
  15195233, 9501467, 19250682, 30804932, 237774, 14098930, 8425210, 709134, 1555354, 2567025, 32313564, 34080429, 16842473, 19468723, 13621289, 40382716, 33427061, 13923801, 28238206, 8109563 (Pexels), 6224698, 6224708 to 6224712
- **Looked at and refused** (dull, staged, a hidden subject or a small brand): 40325296, 6531465, 5858068, 1181354, 41838876, 35280285, 11484626, 34194575, 41437777, 35397622, 5463105, 33358165, 24742605, 17705798, 6284892, 35744593, 7648508, 29737094, 38040017, 13958244, 13958668, 37578599, 30780460, 2892871, 18290904, 18290908, 18285744, 14017603, 6029135,
  15010935, 17626644, 7314970, 28451254, 36613517, 7581018, 13840941, 1084213, 37659453, 31872080, 14070726, 15881387, 37593670, 37593674, 6533979, 3874097, 41475805, 7019805, 27175516, 27175870, 36430150, 36345771, 6591658, 8626388, 27819647, 30758147, 3993468, 897273, 3992866, 3992876, 3992864, 14781974, 7518763, 33448215
- **NASA pictures with an author outside NASA or a closed licence:** PIA21985, PIA21778, PIA21973 (CC BY-NC-SA), PIA19040 and PIA18423 (ESA), PIA22913, PIA26147
- **NASA, a recognisable face:** iss063e084515, iss059e038095, iss052e046695, iss059e072286, iss073e0414437, iss066e081487, PIA15279, PIA15280, PIA04421; a child: KSC-03pd1836, KSC-03pd1837, KSC-03pd1849, PIA23761, PIA23883
- **NASA, too small:** PIA00766, PIA00614, PIA00633, PIA02900, PIA02954, PIA09665, PIA11411 (577x389), PIA16238 (504x699), PIA14945 (745x745)
- **These Pexels numbers do not answer:** 4320, 4956, 3540, 73830, 39675, 20967, 4614, 11022189, 957090, 46798, 7544377, 35673069, 35673131, 35673132, 35673134, 35673135

## Said wrong elsewhere: do not write it
- The software that sharpened Hubble's blurry photos "found breast cancer"; "robots deliver parcels at night"; "hospital robots with UV light"; the weight of the Fukushima sample (the robot is Telesco)
- The "36 seconds" of the bells of Puerta del Sol; when most accidents at work happen (OSHA); "it costs more in tourist streets"
- Jupiter's Great Red Spot is now about as wide as the Earth, not twice. Voyager 1 went silent more than once: read NASA's own page before writing a date
- KSC-03pd1576 is Opportunity (MER-1), not Spirit. PIA25329 is a drawing of NASA's DART, not of Hera. The "Lightning" robot of the Beijing half marathon ran by itself in 50:26; the one that arrived first was driven by remote control
- Never reveal who the Three Kings are: children read too
