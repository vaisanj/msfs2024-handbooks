# Facts: b737max

item | value | source | quote or place

Flap limits 1,2,5/10/15/25/30/40 | 250/210/200/190/175/166 kt | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | lines 112877-112885 speedLimit
VMO / MMO | 340 kt / Mach 0.82 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | line 112392
Gear limit, one value in file | 320 kt | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | line 112394 vleCas
Gear extend/retract/extended | 270/235/320 kt | b737.org.uk/limitations.htm, sources/boeing/web/737lim.html | Landing Gear limits
Maximum altitude | 41,000 ft | b737.org.uk/limitations.htm, sources/boeing/web/737lim.html | "NG & MAX 41,000ft"
Autopilot after take-off | 400 ft | b737.org.uk/limitations.htm, sources/boeing/web/737lim.html | "Do not engage the autopilot for takeoff below 400ft AGL"
Maximum take-off weight | 181,700 lb | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | line 112211
V1/VR/V2 flaps 1; flaps 5 at 176,400 lb | 155/157/166; 149/150/158 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
V1/VR/V2 flaps 1; flaps 5 at 165,375 lb | 150/151/161; 143/145/154 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
V1/VR/V2 flaps 1; flaps 5 at 154,350 lb | 144/145/157; 137/139/150 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
V1/VR/V2 flaps 1; flaps 5 at 143,325 lb | 138/139/152; 132/133/145 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
V1/VR/V2 flaps 1; flaps 5 at 132,300 lb | 131/132/147; 125/127/140 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
V1/VR/V2 flaps 1; flaps 5 at 121,275 lb | 124/125/141; 118/120/135 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
V1/VR/V2 flaps 1; flaps 5 at 110,250 lb | 116/118/135; 111/113/129 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData, line 111308
VREF table 40/30 (at 14,000 ft) 154,350; 143,325; 132,300; 121,275; 110,250 lb | 144/147; 140/142; 134/137; 128/130; 121/124 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MVSpeedData; line 112335 subtracts 3 kt at sea level
Manoeuvre speeds VREF40 + 70/50/30/20 | up/1/2,5,10/15,25 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MSpeedData, line 112315
Take-off flaps accepted | 1, 5, 10, 15, 25 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MTakeoffRefPage, line 116333
TO-1 / TO-2 | 10% / 20% derate | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MN1LimitPage, line 114733
Landing flaps on APPROACH REF | 15, 30, 40 | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b737-max-8/.../WTB737_MAX_8/CDU/CDU.js | class B38MApproachRefPage, line 113402
Start: APU, packs off, isolation open, GRD, 25% N2, IDLE, order 2 then 1 | steps | Fly Away Simulation, "start 737 MAX cold and dark MSFS 2024", sources/boeing/web/start-737-max-cold-dark-msfs-2024.txt | numbered list
Flying order, CMD, TO/GA, RTO, LNAV/VNAV | steps | Fly Away Simulation, "fly Boeing 737 MAX MSFS 2024", sources/boeing/web/fly-boeing-737-max-msfs-2024.txt | numbered list
CDU page order, GPS position to SET IRS POS, route, LEGS, DISCONTINUITY with DEL | steps | Official MSFS 747-8i/8F Tutorial Flight manual, sources/boeing/b748.pdf (flightsimulator.azureedge.net/.../B747-8i-8f-Tutorial-Flight-Instructions-and-Reference.pdf) | tutorial CDU chapters
ZFW key twice; RESERVES in thousands; cost index 50 example | as shown | Official MSFS 747-8i/8F Tutorial Flight manual, sources/boeing/b748.pdf (flightsimulator.azureedge.net/.../B747-8i-8f-Tutorial-Flight-Instructions-and-Reference.pdf) | PERF INIT chapter; "13.8", cost index 50
CG key twice shows trim; V1/VR/V2 keys copy speeds | as shown | Official MSFS 747-8i/8F Tutorial Flight manual, sources/boeing/b748.pdf (flightsimulator.azureedge.net/.../B747-8i-8f-Tutorial-Flight-Instructions-and-Reference.pdf) | TAKEOFF REF chapter
Direct-to: LEGS point to scratchpad, top left key, EXEC | steps | Official MSFS 747-8i/8F Tutorial Flight manual, sources/boeing/b748.pdf (flightsimulator.azureedge.net/.../B747-8i-8f-Tutorial-Flight-Instructions-and-Reference.pdf) | LEGS chapter
THR REF, HOLD at 80 kt, TO/GA before 50 kt | 80 kt / 50 kt | Official MSFS B787-10 Tutorial Flight v1, sources/boeing/b787.pdf (flightsimulator.azureedge.net/.../B787-10-Tutorial-Flight-v1.pdf) | lines 640-660
Lower MCP altitude about 10 NM before T/D | 10 NM | Official MSFS 747-8i/8F Tutorial Flight manual, sources/boeing/b748.pdf (flightsimulator.azureedge.net/.../B747-8i-8f-Tutorial-Flight-Instructions-and-Reference.pdf) | descent chapter
LAND 3 check, ROLLOUT and FLARE armed | below 1,500 ft | Official MSFS B787-10 Tutorial Flight v1, sources/boeing/b787.pdf (flightsimulator.azureedge.net/.../B787-10-Tutorial-Flight-v1.pdf) | "Passing 1,500' AGL the FMS will check for auto land"
LAND 2, LAND 3, HOLD, IDLE, RETARD, SPD, THR words on PFD | names | Packages of Microsoft Flight Simulator 2024 (installed, read only): workingtitle-instruments-b747-8i/.../WTB747_8i/CDU/CDU.js | PFD.js of the same package
250 kt below 10,000 ft | general rule | own addition, listed in the book | no source
