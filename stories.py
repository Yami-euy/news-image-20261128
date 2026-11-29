# stories.py — THE SATURDAY GLOBE (news-image-20261128)
# Data ONLY from ~/workspace/makefun/news28-research.md (52 verified stories + extras).
# 50 items: 3 illustrated leads + 10 illustrated cards + 37 IN BRIEF.
# Region counts: EUROPE 9, MIDDLE EAST 8, AFRICA 8, ASIA 12, AMERICAS 9, GLOBAL 4 = 50.
# Caveats honoured: markets = Friday 27 Nov close; 1,246 drones = Russian CLAIM;
# Kunar 10 killed / 110 injured (official); no Spain winner; Qatar GP pole only, no race winner.

TITLE = "THE SATURDAY GLOBE"
DATE_LINE = "SATURDAY 28 NOVEMBER 2026"
REGION_COUNTS = [
    ("EUROPE", 9), ("MIDDLE EAST", 8), ("AFRICA", 8),
    ("ASIA", 12), ("AMERICAS", 9), ("GLOBAL", 4),
]

# Stat strip: (big number, label) — all figures from the research file.
STATS = [
    ("$95.44", "BRENT, FRIDAY SETTLE"),
    ("1,246", "DRONES RUSSIA CLAIMS DOWNED"),
    ("9", "DPP SEATS, TAIWAN VOTE"),
    ("\u20ac45B", "UKRAINE LOAN BLOCKED"),
    ("123", "MACKENZIE MANSLAUGHTERS"),
    ("77,000", "UK NET MIGRATION"),
]

LEADS = [
    {
        "num": 1, "badge": "REPORTED", "kicker": "WAR AT SEA \u2022 THE GULF",
        "title": "US fires on tanker in the Gulf; Houthi missile aimed at Riyadh shot down",
        "scene": "gulf",
        "body": [
            "US forces fired on and disabled the Palau-flagged tanker Pacific Archer in the Gulf of Oman, after the US said it tried to breach the blockade on Iran.",
            "Hours later, Saudi defences intercepted a Houthi cruise missile aimed at Riyadh \u2014 the coalition says the third weapon type fired at the kingdom in 72 hours.",
            "Strikes on Sanaa early Saturday wounded at least 15; a fire broke out at a power plant in Mokha. Brent settled Friday at $95.44.",
        ],
        "source": "US CENTCOM / Saudi-led coalition / AP",
    },
    {
        "num": 2, "badge": "CLAIM", "kicker": "RECORD DRONE WAR \u2022 EUROPE",
        "title": "Russia claims 1,246 drones downed; Ukraine hits the Crimean Bridge",
        "scene": "drones",
        "body": [
            "Russia's Defence Ministry claims air defences shot down 1,246 Ukrainian drones overnight, incl. 400+ headed for Moscow \u2014 a record claim, not independently verified.",
            "Ukraine struck the Crimean Bridge with Neptune missiles and drones (reported 09:51 UTC): part of the road deck and an arch collapsed; a rail section was hit.",
            "\u201cOperation Bear Trap\u201d retook ~200 sq km in Kharkiv, reported; EU left Brussels with no \u20ac45B loan agreed.",
        ],
        "source": "Russian Defence Ministry / Ukrainian sources",
    },
    {
        "num": 3, "badge": "REPORTED", "kicker": "TAIWAN VOTES \u2022 ASIA",
        "title": "Taiwan votes under China's shadow: DPP wins at least 9 of 22 races",
        "scene": "taiwan",
        "body": [
            "The ruling DPP won at least 9 of 22 mayoral and county races \u2014 its best local result in a decade, up from 5 in 2022 \u2014 and flipped Taichung, ending 8 years of KMT rule.",
            "A referendum on restarting nuclear power passed. The KMT kept Taipei and New Taipei.",
            "China sent 33 warplanes and 8 warships around the island during the vote, Taiwan's defence ministry said.",
        ],
        "source": "Taiwan election results / Taiwan defence ministry",
    },
]

# 10 illustrated small cards: (num, region, title, body, scene)
CARDS = [
    (4, "EUROPE", "Germany passes record \u20ac556B budget",
     "Bundestag approves the 2027 budget 317\u2013260, with \u20ac210.4B new borrowing \u2014 the second-highest since WWII.", "budget"),
    (5, "EUROPE", "UK net migration falls to 77,000",
     "Net migration to the UK drops sharply to 77,000.", "migration"),
    (6, "AFRICA", "Doomsday cult leader guilty of 123 manslaughters",
     "A Mombasa court finds Paul Mackenzie guilty over the Shakahola fast-to-death cult.", "court"),
    (7, "AFRICA", "South Sudan extends voter registration to 5 Dec",
     "The elections commission announces a 7-day extension, 29 Nov\u20135 Dec; polls still set for 11 Feb 2027.", "voter"),
    (8, "ASIA", "Kunar school blast kills 10 students",
     "An explosion at a depot beside a school in Asadabad kills 10 and injures 110, the Taliban Interior Ministry says.", "school"),
    (9, "ASIA", "Myanmar airstrike hits a wedding, ~21 killed",
     "A military strike on a wedding venue in Moe Bye kills ~20\u201321 people, incl. 5 children, witnesses say.", "wedding"),
    (10, "ASIA", "Victoria: conservatives end 12 years of Labor",
     "The Coalition wins a landslide in the Victoria state election; Jess Wilson is set to become premier.", "election"),
    (11, "ASIA", "M6.7 quake strikes deep off Kamchatka",
     "A magnitude 6.7 earthquake hits 188 km deep, 62 km from Yelizovo, at 13:15 UTC (USGS Green alert).", "quake"),
    (12, "AMERICAS", "\u226530 hostages taken in Cartagena supermarket",
     "Armed men take at least 30 hostages after a failed armoured cash-truck robbery in Colombia.", "hostage"),
    (13, "GLOBAL", "Markets: best week in over a year (Friday close)",
     "S&P 500 7,297.49 (+1.60%), Nasdaq 24,129.50, Dow 50,774.94 in a half-day Black Friday session.", "markets"),
]

# 37 IN BRIEF items: (num, region, one-line text) — terse, <=42 chars, one line each.
BRIEF = [
    (14, "EUROPE", "S&P cuts France's outlook to negative."),
    (15, "EUROPE", "UK energy bills to rise 26% in January."),
    (16, "EUROPE", "Spain votes Sunday; PP ahead in polls."),
    (17, "EUROPE", "Zelenskyy signs tribunal law."),
    (18, "EUROPE", "14 migrants die off the Canary Islands."),
    (19, "EUROPE", "Alav\u00e9s stun Real; United 0\u20134 Brentford."),
    (20, "MIDDLE EAST", "MSF: two staff killed in a Gaza strike."),
    (21, "MIDDLE EAST", "Gaza: 1 killed, 5 wounded on Saturday."),
    (22, "MIDDLE EAST", "Ship seized, then abandoned, off Yemen."),
    (23, "MIDDLE EAST", "Netanyahu offers Eisenkot premiership."),
    (24, "MIDDLE EAST", "Bethlehem's Christmas season begins."),
    (25, "MIDDLE EAST", "West Bank attacks on electrical workers."),
    (26, "MIDDLE EAST", "UN peacekeepers to leave south Lebanon."),
    (27, "AFRICA", "Uganda starts first mRNA Ebola trial."),
    (28, "AFRICA", "Burundi bars Rwasa from the 2027 race."),
    (29, "AFRICA", "Sudan: 19 killed in Blue Nile strikes."),
    (30, "AFRICA", "S. Africa: plot conviction; ex-VP dies."),
    (31, "AFRICA", "Nigeria heatwave hits schoolchildren."),
    (32, "AFRICA", "ECOWAS launches an $850M rice programme."),
    (33, "ASIA", "Thailand bans mining-chemical exports."),
    (34, "ASIA", "Indonesia weighs first fuel hike in 5 yrs."),
    (35, "ASIA", "S. Korea: politics ban unconstitutional."),
    (36, "ASIA", "Pakistan plans to end child marriages."),
    (37, "ASIA", "India rescues 164 trafficking victims."),
    (38, "ASIA", "China's 33-year basketball run ends."),
    (39, "ASIA", "Zhuhai air show: J-35A stealth jet on show."),
    (40, "AMERICAS", "Argentina loses Falklands drilling bid."),
    (41, "AMERICAS", "UN rapporteur freed after 2 nights held."),
    (42, "AMERICAS", "Grizzly kills mother and daughter in BC."),
    (43, "AMERICAS", "Bolsonaro flees Brazil for the US."),
    (44, "AMERICAS", "Mexico charges ex-prosecutor with treason."),
    (45, "AMERICAS", "Venezuelan shot by ICE agent in Austin."),
    (46, "AMERICAS", "Peru helicopter crash kills 8."),
    (47, "AMERICAS", "Palmeiras win 4th Libertadores."),
    (48, "GLOBAL", "Hackers breach USAF Cloud One platform."),
    (49, "GLOBAL", "College Board hack exposes user data."),
    (50, "GLOBAL", "OpenAI countersues Apple over secrets."),
]

# UTC timeline: (time label, short text) — only times present in the research file.
TIMELINE = [
    ("01:39", "EU leaders leave Brussels with no budget deal"),
    ("09:51", "Crimean Bridge struck, reported"),
    ("13:15", "M6.7 quake off Kamchatka (USGS)"),
    ("17:30", "Ipswich 2\u20132 Aston Villa"),
    ("23:11", "Zelenskyy signs tribunal law"),
]

# World-map pins: (story num, lon, lat) — equirectangular over the map box.
PINS = [
    (1, 57, 25),    # Gulf of Oman — tanker fired on
    (2, 34, 45),    # Crimean Bridge
    (2, 4, 51),     # Brussels — EU summit
    (1, 47, 25),    # Riyadh — missile intercepted
    (1, 44, 15),    # Sanaa — strikes
    (20, 34, 31),   # Gaza City
    (6, 40, -3),    # Shakahola, Kenya
    (7, 32, 5),     # Juba
    (8, 71, 35),    # Kunar, Afghanistan
    (9, 97, 20),    # Moe Bye, Myanmar
    (11, 158, 53),  # Kamchatka
    (3, 121, 25),   # Taipei
    (12, -75, 10),  # Cartagena
]

DATE_CHECK = (
    "DATE CHECK \u2014 Deliberately left out: anything dated 27 Nov or earlier "
    "(France's technical recession, Norse Atlantic bankruptcy, Canada's Quebec secularism ruling, "
    "Mexico's DEA-hotline complaint, Brazil 92\u201388 USA, Argentina's money-printing ban); "
    "the 22 Nov COP31 collapse; Spain's election winner (polls Sunday 29 Nov); "
    "the Qatar GP winner (race Sunday 29 Nov \u2014 Russell took pole only); "
    "Guinea-Bissau's election delay (unverified date); OCHA Flash Update #53 (stale 2023 material). "
    "All market figures are Friday 27 Nov's close \u2014 markets were shut on Saturday."
)

HOW_SURE = (
    "HOW SURE: OFFICIAL = government / court / exchange data \u2022 "
    "CONFIRMED = two or more independent sources \u2022 "
    "REPORTED = single-source or witness accounts \u2022 "
    "CLAIM = one party's assertion, not independently verified"
)

SOURCES = (
    "Sources: Reuters \u2022 AP \u2022 BBC \u2022 Al Jazeera \u2022 Bloomberg \u2022 CNBC \u2022 "
    "One Turn 28-Nov day page \u2022 Le Monde / INSEE \u2022 NEC South Sudan (official notice) \u2022 "
    "USGS \u2022 UKMTO \u2022 ITLOS"
)
