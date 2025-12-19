# lseg rate series names
# IR country names
lseg_rate_list = [
    # G10
    "EUR","USD","GBP","CHF","JPY","AUD","NZD","CAD",
    "NOK","SEK","DKK",

    # CE3 / Eastern Europe
    "PLN","CZK","HUF","RON",

    # Nordics / ISK
    "ISK",

    # Asia ex-Japan
    "CNY","INR","MYR","IDR","SGD","THB","PHP","KRW",
    "HKD","TWD",

    # LatAm
    "BRL","MXN","CLP","ARS","COP","PEN",

    # EMEA / Others
    "TRY","ZAR","RUB","ILS","AED","SAR"
]

# macrobond series names
# FX data
eur_crosses = [
    # G10
    "eur","gbpeur","chfeur","jpyeur","audeur","nzdeur","cadeur",
    "nokeur","sekeur","dkkeur",

    # CE3 / Eastern Europe
    "plneur","czkeur","hufeur","roneur",

    # Nordics / ISK
    "eurmrsbfix",

    # Asia ex-Japan
    "cnyeur","inreur","myreur","idreur","sgdeur","thbeur","phpeur","krweur",
    "hkdeur","twdeur",

    # LatAm
    "brleur","mxneur","clpeur","arseur","copeur","peneur",

    # EMEA / Others
    "tryeur","zareur","rubeur","ilseur","aedeur","sareur"
]
# macrobond CPI names
macrobond_cpi_codes = {
    "eupric0001": "eur",  # Euro Area, HICP, All-Items
    "uspric2156": "usd",
    "gbpric00011": "gbp", # UK CPI
    "chpric0839": "chf",  # Switzerland CPI
    "jppric0301": "jpy",  # Japan CPI
    "aupric7000": "aud",  # Australia CPI
    "nzpric0007": "nzd",  # New Zealand CPI
    "capric1549": "cad",  # Canada CPI
    "nopric0001": "nok",  # Norway CPI
    "sepric0017": "sek",  # Sweden CPI
    "dkpric0361": "dkk",  # Denmark CPI
    "plpric0005": "pln",  # Poland CPI
    "czpric0027": "czk",  # Czech Republic CPI
    "hupric0141": "huf",  # Hungary CPI
    "ropric0021": "ron",  # Romania CPI
    "ispric0005": "isk",  # Iceland CPI
    "cnpric4566": "cny",  # China CPI
    "inpric0824": "inr",  # India CPI
    "mypric0001": "myr",  # Malaysia CPI
    "idpric0802": "idr",  # Indonesia CPI
    "sgpric0500": "sgd",  # Singapore CPI
    "thpric0101": "thb",  # Thailand CPI
    "phpric0198": "php",  # Philippines CPI
    "krpric0001": "krw",  # South Korea CPI
    "hkpric0001": "hkd",  # Hong Kong CPI
    "twpric0584": "twd",  # Taiwan CPI
    "brpric1011": "brl",  # Brazil CPI
    "mxpric0444": "mxn",  # Mexico CPI
    "clpric3000": "clp",  # Chile CPI
    "arpric0076": "ars",  # Argentina CPI
    "copric1001": "cop",  # Colombia CPI
    "pepric0024": "pen",  # Peru CPI
    "trpric0057": "try",  # Turkey CPI
    "zapric0001": "zar",  # South Africa CPI
    "rupric5448": "rub",  # Russia CPI
    "ilpric1120": "ils",  # Israel CPI
    "aepric0001": "aed",  # UAE CPI
    "sapric0752": "sar"   # Saudi Arabia CPI
}

# Macrobond codes for interest rates (example: 1m, 3m, 1y, 2y, 10y)
ir_tickers = {
    "eur":   {"1m": "EUR1MTD156N", "3m": "EUR3MTD156N", "1y": "IR_EUR_1Y", "2y": "IR_EUR_2Y", "10y": "IR_EUR_10Y"},
    "gbp":   {"1m": "GBP1MTD156N", "3m": "GBP3MTD156N", "1y": "IR_GBP_1Y", "2y": "IR_GBP_2Y", "10y": "IR_GBP_10Y"},
    "chf":   {"1m": "CHF1MTD156N", "3m": "CHF3MTD156N", "1y": "IR_CHF_1Y", "2y": "IR_CHF_2Y", "10y": "IR_CHF_10Y"},
    "jpy":   {"1m": "JPY1MTD156N", "3m": "JPY3MTD156N", "1y": "IR_JPY_1Y", "2y": "IR_JPY_2Y", "10y": "IR_JPY_10Y"},
    "aud":   {"1m": "AUD1MTD156N", "3m": "AUD3MTD156N", "1y": "IR_AUD_1Y", "2y": "IR_AUD_2Y", "10y": "IR_AUD_10Y"},
    "nzd":   {"1m": "NZD1MTD156N", "3m": "NZD3MTD156N", "1y": "IR_NZD_1Y", "2y": "IR_NZD_2Y", "10y": "IR_NZD_10Y"},
    "cad":   {"1m": "CAD1MTD156N", "3m": "CAD3MTD156N", "1y": "IR_CAD_1Y", "2y": "IR_CAD_2Y", "10y": "IR_CAD_10Y"},
    "nok":   {"1m": "NOK1MTD156N", "3m": "NOK3MTD156N", "1y": "IR_NOK_1Y", "2y": "IR_NOK_2Y", "10y": "IR_NOK_10Y"},
    "sek":   {"1m": "SEK1MTD156N", "3m": "SEK3MTD156N", "1y": "IR_SEK_1Y", "2y": "IR_SEK_2Y", "10y": "IR_SEK_10Y"},
    "dkk":   {"1m": "DKK1MTD156N", "3m": "DKK3MTD156N", "1y": "IR_DKK_1Y", "2y": "IR_DKK_2Y", "10y": "IR_DKK_10Y"},
    "pln":   {"1m": "POL1MTD156N", "3m": "POL3MTD156N", "1y": "IR_PLN_1Y", "2y": "IR_PLN_2Y", "10y": "IR_PLN_10Y"},
    "czk":   {"1m": "CZE1MTD156N", "3m": "CZE3MTD156N", "1y": "IR_CZK_1Y", "2y": "IR_CZK_2Y", "10y": "IR_CZK_10Y"},
    "huf":   {"1m": "HUN1MTD156N", "3m": "HUN3MTD156N", "1y": "IR_HUF_1Y", "2y": "IR_HUF_2Y", "10y": "IR_HUF_10Y"},
    "ron":   {"1m": "ROM1MTD156N", "3m": "ROM3MTD156N", "1y": "IR_RON_1Y", "2y": "IR_RON_2Y", "10y": "IR_RON_10Y"},
    "isk":   {"1m": "ISL1MTD156N", "3m": "ISL3MTD156N", "1y": "IR_ISK_1Y", "2y": "IR_ISK_2Y", "10y": "IR_ISK_10Y"},
    "cny":   {"1m": "CHN1MTD156N", "3m": "CHN3MTD156N", "1y": "IR_CNY_1Y", "2y": "IR_CNY_2Y", "10y": "IR_CNY_10Y"},
    "inr":   {"1m": "IND1MTD156N", "3m": "IND3MTD156N", "1y": "IR_INR_1Y", "2y": "IR_INR_2Y", "10y": "IR_INR_10Y"},
    "myr":   {"1m": "MYS1MTD156N", "3m": "MYS3MTD156N", "1y": "IR_MYR_1Y", "2y": "IR_MYR_2Y", "10y": "IR_MYR_10Y"},
    "idr":   {"1m": "IDN1MTD156N", "3m": "IDN3MTD156N", "1y": "IR_IDR_1Y", "2y": "IR_IDR_2Y", "10y": "IR_IDR_10Y"},
    "sgd":   {"1m": "SGP1MTD156N", "3m": "SGP3MTD156N", "1y": "IR_SGD_1Y", "2y": "IR_SGD_2Y", "10y": "IR_SGD_10Y"},
    "thb":   {"1m": "THA1MTD156N", "3m": "THA3MTD156N", "1y": "IR_THB_1Y", "2y": "IR_THB_2Y", "10y": "IR_THB_10Y"},
    "php":   {"1m": "PHL1MTD156N", "3m": "PHL3MTD156N", "1y": "IR_PHP_1Y", "2y": "IR_PHP_2Y", "10y": "IR_PHP_10Y"},
    "krw":   {"1m": "KOR1MTD156N", "3m": "KOR3MTD156N", "1y": "IR_KRW_1Y", "2y": "IR_KRW_2Y", "10y": "IR_KRW_10Y"},
    "hkd":   {"1m": "HKG1MTD156N", "3m": "HKG3MTD156N", "1y": "IR_HKD_1Y", "2y": "IR_HKD_2Y", "10y": "IR_HKD_10Y"},
    "twd":   {"1m": "TWN1MTD156N", "3m": "TWN3MTD156N", "1y": "IR_TWD_1Y", "2y": "IR_TWD_2Y", "10y": "IR_TWD_10Y"},
    "brl":   {"1m": "BRA1MTD156N", "3m": "BRA3MTD156N", "1y": "IR_BRL_1Y", "2y": "IR_BRL_2Y", "10y": "IR_BRL_10Y"},
    "mxn":   {"1m": "MEX1MTD156N", "3m": "MEX3MTD156N", "1y": "IR_MXN_1Y", "2y": "IR_MXN_2Y", "10y": "IR_MXN_10Y"},
    "clp":   {"1m": "CHL1MTD156N", "3m": "CHL3MTD156N", "1y": "IR_CLP_1Y", "2y": "IR_CLP_2Y", "10y": "IR_CLP_10Y"},
    "ars":   {"1m": "ARG1MTD156N", "3m": "ARG3MTD156N", "1y": "IR_ARS_1Y", "2y": "IR_ARS_2Y", "10y": "IR_ARS_10Y"},
    "cop":   {"1m": "COL1MTD156N", "3m": "COL3MTD156N", "1y": "IR_COP_1Y", "2y": "IR_COP_2Y", "10y": "IR_COP_10Y"},
    "pen":   {"1m": "PER1MTD156N", "3m": "PER3MTD156N", "1y": "IR_PEN_1Y", "2y": "IR_PEN_2Y", "10y": "IR_PEN_10Y"},
    "try":   {"1m": "TUR1MTD156N", "3m": "TUR3MTD156N", "1y": "IR_TRY_1Y", "2y": "IR_TRY_2Y", "10y": "IR_TRY_10Y"},
    "zar":   {"1m": "ZAF1MTD156N", "3m": "ZAF3MTD156N", "1y": "IR_ZAR_1Y", "2y": "IR_ZAR_2Y", "10y": "IR_ZAR_10Y"},
    "rub":   {"1m": "RUS1MTD156N", "3m": "RUS3MTD156N", "1y": "IR_RUB_1Y", "2y": "IR_RUB_2Y", "10y": "IR_RUB_10Y"},
    "ils":   {"1m": "ISR1MTD156N", "3m": "ISR3MTD156N", "1y": "IR_ILS_1Y", "2y": "IR_ILS_2Y", "10y": "IR_ILS_10Y"},
    "aed":   {"1m": "ARE1MTD156N", "3m": "ARE3MTD156N", "1y": "IR_AED_1Y", "2y": "IR_AED_2Y", "10y": "IR_AED_10Y"},
    "sar":   {"1m": "SAU1MTD156N", "3m": "SAU3MTD156N", "1y": "IR_SAR_1Y", "2y": "IR_SAR_2Y", "10y": "IR_SAR_10Y"}
}

# Map each cross to its country/currency code
cross_to_ccy = {
    "eur": "usd",
    "gbpeur": "gbp",
    "chfeur": "chf",
    "jpyeur": "jpy",
    "audeur": "aud",
    "nzdeur": "nzd",
    "cadeur": "cad",
    "nokeur": "nok",
    "sekeur": "sek",
    "dkkeur": "dkk",
    "plneur": "pln",
    "czkeur": "czk",
    "hufeur": "huf",
    "roneur": "ron",
    "eurmrsbfix": "isk",
    "cnyeur": "cny",
    "inreur": "inr",
    "myreur": "myr",
    "idreur": "idr",
    "sgdeur": "sgd",
    "thbeur": "thb",
    "phpeur": "php",
    "krweur": "krw",
    "hkdeur": "hkd",
    "twdeur": "twd",
    "brleur": "brl",
    "mxneur": "mxn",
    "clpeur": "clp",
    "arseur": "ars",
    "copeur": "cop",
    "peneur": "pen",
    "tryeur": "try",
    "zareur": "zar",
    "rubeur": "rub",
    "ilseur": "ils",
    "aedeur": "aed",
    "sareur": "sar"
}

ccy_list = {ccy: code for code, ccy in macrobond_cpi_codes.items()}

# Currency categories

currency_classification = {
    # Safe-Haven + G10
    "usd": ["safe_haven", "g10"],
    "chf": ["safe_haven", "g10"],
    "jpy": ["safe_haven", "g10"],
                                # EUR 
    "sgd": ["safe_haven"],  # regional safe-haven (not G10)


    "gbp": ["g10", "neutral"],
    "aud": ["g10", "neutral"],  # developed, risk-sensitive
    "nzd": ["g10", "neutral"],
    "cad": ["g10", "neutral"],
    "nok": ["g10", "neutral"],
    "sek": ["g10", "neutral"],

    # Neutral / Quasi-G10
    "dkk": ["neutral"],  # pegged to EUR
    "isk": ["neutral"],  # small developed market

    # Emerging Market (EM)
    # Central & Eastern Europe / EMEA
    "pln": ["em"],
    "czk": ["em"],
    "huf": ["em"],
    "ron": ["em"],
    "try": ["em"],
    "zar": ["em"],
    "rub": ["em"],
    "ils": ["em"],  # developed by some standards, EM in indices
    "aed": ["em"],
    "sar": ["em"],

    # Asia ex-Japan
    "cny": ["em"],
    "inr": ["em"],
    "myr": ["em"],
    "idr": ["em"],
    "thb": ["em"],
    "php": ["em"],
    "krw": ["em"],
    "hkd": ["em"],
    "twd": ["em"],

    # Latin America
    "brl": ["em"],
    "mxn": ["em"],
    "clp": ["em"],
    "pen": ["em"],
}

currency_classification_reg = {
    # Safe-Haven + G10
    "usd": ["safe_haven"],
    "chf": ["safe_haven"],
    "jpy": ["safe_haven"],
                                # EUR 
    "sgd": ["neutral"],  # regional safe-haven (not G10)


    "gbp": ["neutral"],
    "aud": ["neutral"],  # developed, risk-sensitive
    "nzd": ["neutral"],
    "cad": ["neutral"],
    "nok": ["neutral"],
    "sek": ["neutral"],

    # Neutral / Quasi-G10
    "dkk": ["neutral"],  # pegged to EUR
    "isk": ["neutral"],  # small developed market

    # Emerging Market (EM)
    # Central & Eastern Europe / EMEA
    "pln": ["em"],
    "czk": ["em"],
    "huf": ["em"],
    "ron": ["em"],
    "try": ["em"],
    "zar": ["em"],
    "rub": ["em"],
    "ils": ["em"],  # developed by some standards, EM in indices
    "aed": ["em"],
    "sar": ["em"],

    # Asia ex-Japan
    "cny": ["em"],
    "inr": ["em"],
    "myr": ["em"],
    "idr": ["em"],
    "thb": ["em"],
    "php": ["em"],
    "krw": ["em"],
    "hkd": ["em"],
    "twd": ["em"],

    # Latin America
    "brl": ["em"],
    "mxn": ["em"],
    "clp": ["em"],
    "pen": ["em"],
}