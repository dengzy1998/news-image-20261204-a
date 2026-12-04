# stories.py — ledger for news-image-20261204, route A (broadsheet).
# Every entry is a NAMED DICT. Labels: OFFICIAL / REPORTED / CLAIM.
# All facts verified 2026-12-04 (web search) or coordinator-verified in the brief.
# M8 evening refresh (5 Dec 05:00 CST): UoM Dec prelim FILLED (55.7, 15:00 UTC);
# Nvidia 10-Q delay, BTC $50,001 low, US mid-session moves added.
# Rework round 2 (5 Dec, after S3 duels: M4 FAIL — 3 losses in 5 top-5 pairs,
# judge misread small text at 512px, "due" vs actual jobs confusion):
# hero rebuilt as two big lines (30pt headline + 16pt bold figures, no "~",
# no 13pt detail line); card 15 + ticker 31 + timeline 21:00 + footer now carry
# the FINAL US close (S&P +0.06% 7,405.98, Nasdaq +0.34% 24,773.02,
# Dow -0.20% 51,156.87, 7-day win streak ended — Zacks / B-Empire / TipRanks,
# cross-checked 5 Dec); Nikkei corrected -2.9% -> -2.7% (verified Dec 4 close
# 59,944.73, Morningstar/Data Talk). Tokyo open Dec 5 NOT included: no
# verifiable open print exists yet (TSE opens 09:00 JST = 08:00 CST Dec 5;
# Finnhub: no Dec 5 history; all sources still show Dec 4 data).

STORIES = [
    # --- HERO: US jobs (OFFICIAL, BLS, released 13:30 UTC Fri 4 Dec) ---
    {
        "id": 1, "slot": "hero", "region": "United States",
        "headline": "NOV JOBS MISS: PAYROLLS -6,000",
        "subline": "13:30 UTC FRI 4 DEC \u2022 EXPECTED +90,000 \u2022 JOBLESS 4.0% \u2022 WAGES $38.10 \u2022 S&P +0.06% AT CLOSE",
        "body": "Released 13:30 UTC Fri 4 Dec; expected +90,000. Jobless rate 4.0% (was 4.1%). "
                "Wages +0.2% m/m to $38.10 (+3.0% y/y). Oct revised to +144K, Sep to +3K; "
                "combined revisions -78K. Participation 61.8%; 6.9M unemployed. "
                "Leisure & hospitality -31,000. Wall St shrugged it off: S&P +0.06% at the close. "
                "Last jobs report before the Dec 8-9 FOMC.",
        "label": "OFFICIAL", "source": "BLS, 4 Dec 2026",
        "why": "A negative print a week before the Fed decides on rates — and stocks still closed up.",
    },
    # --- BIG PANELS (6 illustrated) ---
    {
        "id": 2, "slot": "panel", "panel": 1, "region": "Markets / Crypto",
        "headline": "BITCOIN SINKS TO $50,000",
        "body": "Low $50,001 — lowest since Aug 2024 — then back to $52,000. "
                "Record $4B realized losses Thu. Spot ETFs lost $715.6M Dec 3. "
                "BTC -4.7%; ETH +1.6%.",
        "label": "REPORTED", "source": "Coinbase / Glassnode / The Block, 4 Dec",
        "why": "Crypto's worst day in two years, on the same day as the jobs shock.",
        "scene": "btc",
    },
    {
        "id": 3, "slot": "panel", "panel": 2, "region": "Ukraine / Russia",
        "headline": "UKRAINE HITS EXPLOSIVES PLANT",
        "body": "Zelensky confirms overnight strikes on the Sverdlov explosives plant "
                "in Dzerzhinsk and the Temryuk oil depot supplying Crimea.",
        "label": "REPORTED", "source": "Reuters; Zelensky statement, 4 Dec",
        "why": "Deep strikes on the war's munitions supply chain, days before the Fed week.",
        "scene": "strike",
    },
    {
        "id": 4, "slot": "panel", "panel": 3, "region": "United States / Tech",
        "headline": "GATES WARNS CONGRESS ON AI",
        "body": "Bill Gates' open letter to Congress: limit AI power concentration "
                "(Musk, OpenAI, Anthropic) with 7 domestic governance steps.",
        "label": "REPORTED", "source": "Open letter, 4 Dec",
        "why": "The world's richest tech voice asks lawmakers to rein in AI giants.",
        "scene": "letter",
    },
    {
        "id": 5, "slot": "panel", "panel": 4, "region": "Tech / Markets",
        "headline": "OPENAI REVENUE STALLS AT $50B",
        "body": "WSJ: OpenAI's Nov annualised revenue $50B, flat vs two months ago "
                "and about 20% below its Q4 target. Nasdaq futures fall; AI stocks slide.",
        "label": "REPORTED", "source": "WSJ, 4 Dec",
        "why": "The AI boom's profit question hit markets the same day as the jobs miss.",
        "scene": "chip",
    },
    {
        "id": 6, "slot": "panel", "panel": 5, "region": "Asia",
        "headline": "ASIA ROUT: KOSPI -5.2%",
        "body": "AI-profit fears hammer Asia. KOSPI -5.2%, Nikkei -2.7%, Taiwan -2.6%. "
                "India's RBI surprises with a +50bp hike to 6.00% as Oct CPI hit 6.09%.",
        "label": "REPORTED", "source": "Market data; RBI, 4 Dec",
        "why": "The sell-off started in Asia and set the tone for the whole day.",
        "scene": "market",
    },
    {
        "id": 7, "slot": "panel", "panel": 6, "region": "Russia",
        "headline": "BLAST AT NUCLEAR CENTRE",
        "body": "Russia says 5 staff were killed in a fire at the VNIIEF nuclear-weapons "
                "centre in Sarov. Cause unclear; Rosatom says no threat to the public.",
        "label": "REPORTED", "source": "Russia / Rosatom via Reuters, 4 Dec",
        "why": "A rare deadly incident at Russia's main nuclear-weapons lab.",
        "scene": "sarov",
    },
    # --- MEDIUM CARDS (8) ---
    {
        "id": 8, "slot": "card", "region": "Canada",
        "headline": "CANADA ADDS 23,900 JOBS",
        "body": "Nov jobs beat the 20K forecast after October's -4,700. Last big data "
                "before the Bank of Canada's Dec 9 decision.",
        "label": "REPORTED", "source": "Statistics Canada, 4 Dec",
    },
    {
        "id": 9, "slot": "card", "region": "Eurozone",
        "headline": "EUROZONE SHOPPERS RETURN",
        "body": "Oct retail sales +0.4% m/m, matching forecasts, after September's -0.7%. "
                "Year-on-year only +0.1%.",
        "label": "OFFICIAL", "source": "Eurostat, 4 Dec",
    },
    {
        "id": 10, "slot": "card", "region": "France",
        "headline": "FRANCE FACTORIES REBOUND",
        "body": "Oct industrial output +1.7% m/m, beating the +0.6% forecast, after -0.5% "
                "in September.",
        "label": "OFFICIAL", "source": "INSEE, 4 Dec",
    },
    {
        "id": 11, "slot": "card", "region": "Sweden",
        "headline": "SWEDEN'S NEW GOVT IN OFFICE",
        "body": "PM Kristersson: long-term growth is the top priority after years of "
                "weakness. A commission will study adopting the euro.",
        "label": "REPORTED", "source": "Reuters, 4 Dec",
    },
    {
        "id": 12, "slot": "card", "region": "South America",
        "headline": "MERCOSUR SUMMIT TURNS TENSE",
        "body": "Brazil warns it may go it alone on a Canada deal if partners keep "
                "cutting outside deals. Milei takes the presidency.",
        "label": "REPORTED", "source": "Reuters, 4 Dec",
    },
    {
        "id": 13, "slot": "card", "region": "Germany / Ukraine",
        "headline": "GERMANY SENDS AIR DEFENCE",
        "body": "Berlin sends more air-defence missiles after a strike on its Kyiv "
                "embassy. Dnipro loses power in Russian strikes.",
        "label": "REPORTED", "source": "Reuters, 4 Dec",
    },
    {
        "id": 14, "slot": "card", "region": "United States / Tech",
        "headline": "NVIDIA 10-Q DELAY EXPECTED",
        "body": "Semafor: Nvidia set to miss its Dec 4 SEC 10-Q deadline; shares -7% "
                "in early trading. Nvidia has not confirmed it.",
        "label": "REPORTED", "source": "Semafor / Reuters, 4 Dec",
    },
    {
        "id": 15, "slot": "card", "region": "United States",
        "headline": "S&P +0.06% \u2022 NASDAQ +0.34%",
        "body": "Levels: S&P 7,405.98; Nasdaq 24,773.02. Dow -0.20% to 51,156.87, "
                "ending a 7-day win streak.",
        "label": "REPORTED", "source": "Market data, 4 Dec close (21:00 UTC)",
    },
    # --- NUMBERS STRIP (6 tiles; 2 are standalone stories) ---
    {
        "id": 16, "slot": "number", "region": "United States",
        "headline": "181,000 JOBLESS CLAIMS",
        "body": "Weekly claims fell to 181K, the lowest since 1969.",
        "label": "OFFICIAL", "source": "US Labor Dept, 3 Dec (reported 4 Dec)",
    },
    {
        "id": 17, "slot": "number", "region": "India",
        "headline": "RBI HIKES +50bp TO 6.00%",
        "body": "Bigger than expected; 2nd straight hike. Oct CPI 6.09%, above the 6% ceiling.",
        "label": "OFFICIAL", "source": "RBI, 4 Dec",
    },
    {
        "id": 38, "slot": "number", "region": "United States",
        "headline": "UoM SENTIMENT 55.7 — 10-MONTH HIGH",
        "body": "Dec prelim 55.7 vs 51.5 in Nov (consensus 53.0), +8.2% m/m. "
                "Expectations +11.2% to near a 2-yr high; current conditions +2.8%. "
                "1-yr inflation view 3.5% (was 3.7%); 5-yr 3.2% (was 3.3%). "
                "Survey Nov 17–Dec 1.",
        "label": "OFFICIAL", "source": "Univ. of Michigan, 4 Dec 15:00 UTC",
    },
    # --- TICKER (14 one-liners) ---
    {"id": 18, "slot": "ticker", "region": "Markets",
     "headline": "Gold -2.2% to $3,653",
     "label": "REPORTED", "source": "Market data, 4 Dec"},
    {"id": 19, "slot": "ticker", "region": "Markets",
     "headline": "Dollar at 20-month high",
     "label": "REPORTED", "source": "Market data, 4 Dec"},
    {"id": 20, "slot": "ticker", "region": "Japan",
     "headline": "USD/JPY 161; BOJ hike eyed Dec 18",
     "label": "REPORTED", "source": "Market data, 4 Dec"},
    {"id": 21, "slot": "ticker", "region": "United States",
     "headline": "ADP jobs +76,000",
     "label": "REPORTED", "source": "ADP, 4 Dec"},
    {"id": 22, "slot": "ticker", "region": "Tech",
     "headline": "Anthropic run rate near $90B",
     "label": "REPORTED", "source": "WSJ, 4 Dec"},
    {"id": 23, "slot": "ticker", "region": "Tech",
     "headline": "Gemini 4 Neon lands; GPT-6.2 panned",
     "label": "REPORTED", "source": "FXStreet, 4 Dec"},
    {"id": 24, "slot": "ticker", "region": "China",
     "headline": "MiniMax rises on new AI model",
     "label": "REPORTED", "source": "Market data, 4 Dec"},
    {"id": 25, "slot": "ticker", "region": "India",
     "headline": "India Oct CPI 6.09%",
     "label": "OFFICIAL", "source": "RBI / govt data, 4 Dec"},
    {"id": 26, "slot": "ticker", "region": "Asia",
     "headline": "Philippines CPI 7.4%; Thai 3.1%",
     "label": "OFFICIAL", "source": "National statistics, 4 Dec"},
    {"id": 27, "slot": "ticker", "region": "Markets",
     "headline": "10-yr 5.10%; 2-yr 4.88%",
     "label": "REPORTED", "source": "Market data, 4 Dec"},
    {"id": 28, "slot": "ticker", "region": "Tech",
     "headline": "Nvidia -7% as 10-Q slips",
     "label": "REPORTED", "source": "Semafor / Reuters, 4 Dec"},
    {"id": 29, "slot": "ticker", "region": "Asia",
     "headline": "MSCI Asia-Pacific -2.1%",
     "label": "REPORTED", "source": "Market data, 4 Dec"},
    {"id": 30, "slot": "ticker", "region": "Markets",
     "headline": "Russia oil & gas +45%",
     "label": "REPORTED", "source": "Russian finance data, 4 Dec"},
    {"id": 31, "slot": "ticker", "region": "United States",
     "headline": "US close: S&P +0.06%, Nasdaq +0.34%, Dow -0.20%",
     "label": "REPORTED", "source": "Market data, 4 Dec close"},
    # --- MORE TODAY sidebar (6) ---
    {"id": 32, "slot": "more", "region": "Middle East",
     "headline": "ECO summit closes in Tehran",
     "label": "REPORTED", "source": "Summit schedule, 4 Dec"},
    {"id": 33, "slot": "more", "region": "United States",
     "headline": "US Section 232 polysilicon tariffs take effect",
     "label": "OFFICIAL", "source": "US govt, 4 Dec"},
    {"id": 34, "slot": "more", "region": "Ukraine",
     "headline": "Dnipro loses power after Russian strikes on substations",
     "label": "REPORTED", "source": "Ukrainian officials, 4 Dec"},
    {"id": 35, "slot": "more", "region": "Ukraine",
     "headline": "Russian strike hits Kropyvnytskyi; no casualties reported",
     "label": "REPORTED", "source": "Local officials, 4 Dec"},
    {"id": 36, "slot": "more", "region": "Russia",
     "headline": "Russia says it shot down 332 Ukrainian drones overnight",
     "label": "REPORTED", "source": "Russian Defence Ministry, 4 Dec"},
    {"id": 37, "slot": "more", "region": "United Kingdom",
     "headline": "UK construction PMI for Nov released",
     "label": "REPORTED", "source": "S&P Global, 4 Dec"},
    # --- DATE CHECK: deliberately EXCLUDED (not 4 Dec news) ---
    {
        "id": 39, "slot": "datecheck", "region": "—",
        "headline": "NOT TODAY: Kane died 1 Dec — not 4 Dec news",
        "label": "DATE CHECK", "source": "Reported 1 Dec 2026",
    },
    {
        "id": 40, "slot": "datecheck", "region": "—",
        "headline": "NOT TODAY: Buffett & Michael Caine died 1 Dec",
        "label": "DATE CHECK", "source": "Reported 1 Dec 2026",
    },
]

# Map pins: pin number -> (x_frac, y_frac on map area, story id, label)
# Pin numbers are 1..7 and match the legend text exactly.
MAP_PINS = [
    {"pin": 1, "x": 0.20, "y": 0.42, "story_id": 1, "place": "Washington — US jobs -6,000"},
    {"pin": 2, "x": 0.235, "y": 0.30, "story_id": 8, "place": "Ottawa — Canada +23,900 jobs"},
    {"pin": 3, "x": 0.485, "y": 0.28, "story_id": 9, "place": "Brussels — EZ retail +0.4%"},
    {"pin": 4, "x": 0.52, "y": 0.18, "story_id": 11, "place": "Stockholm — new govt"},
    {"pin": 5, "x": 0.585, "y": 0.30, "story_id": 3, "place": "Dzerzhinsk / Temryuk — Ukraine strikes"},
    {"pin": 6, "x": 0.72, "y": 0.52, "story_id": 17, "place": "Mumbai — RBI +50bp to 6.00%"},
    {"pin": 7, "x": 0.855, "y": 0.38, "story_id": 6, "place": "Seoul — KOSPI -5.2%"},
]

# UTC timeline (all times UTC, 4 Dec 2026)
TIMELINE = [
    {"time": "04:30", "text": "RBI +50bp to 6.00%"},
    {"time": "07:45", "text": "France IP +1.7%"},
    {"time": "10:00", "text": "EZ retail +0.4%"},
    {"time": "13:30", "text": "US jobs -6,000"},
    {"time": "15:00", "text": "UoM sentiment 55.7"},
    {"time": "21:00", "text": "Close: S&P +0.06%"},
    {"time": "day", "text": "Mercosur summit"},
]

NUMBERS = [
    {"big": "-6,000", "small": "US payrolls, Nov"},
    {"big": "4.0%", "small": "US jobless rate"},
    {"big": "$50K", "small": "Bitcoin low $50,001"},
    {"big": "-5.2%", "small": "KOSPI, Seoul"},
    {"big": "+50bp", "small": "RBI rate to 6.00%"},
    {"big": "55.7", "small": "UoM sentiment, 10-mo high"},
]

TOTAL_STORIES = 40
REGIONS = ["North America", "South America", "United Kingdom", "Eurozone",
           "France", "Sweden", "Germany", "Ukraine", "Russia", "Middle East",
           "India", "East Asia", "South-East Asia", "Markets & Crypto"]
