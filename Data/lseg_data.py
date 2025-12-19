import lseg.data as ld
from datetime import date
from series_names import lseg_rate_list as rate_list



ld.open_session()
equities_and_bonds = ld.get_history(
    universe=[".dMIWD00000PEU",".dMIWO00000PEU",".FTWGBIEURT"],
    interval="monthly",
    fields=["OPEN_PRC"],
    start="1998-12-01",
    end=date.today().isoformat()
)

# Rename columns and make lowercase
equities_and_bonds.columns = [col.replace(".dMIWD00000PEU", "acwi").replace(".dMIWO00000PEU", "msci_world").replace(".FTWGBIEURT", "wgbi") for col in equities_and_bonds.columns]

rics = [f"{rate}1MD=" for rate in rate_list]
rates_1m = ld.get_history(
    universe=rics,
    interval="monthly",
    fields=["MID_PRICE"],
    start="1990-01-01",
    end=date.today().isoformat()
)

# Rename columns and make lowercase
rates_1m.columns = [col.replace("1MD=", "") for col in rates_1m.columns]
rates_1m.columns = [col.lower() for col in rates_1m.columns]

missing_rates = ld.get_history(
    universe=["SHICNY1MD=","KIKRW1MD=","BRLPRE1MZ=R","MXTIIE1M=RR","CLPGOV1MZ=R","PEGOV1MZ=R","PHGOVP1M=R"],
    interval="monthly",
    fields=["ZERO_YLD1","FIXING_1"],
    start="1990-01-01",
    end=date.today().isoformat()
)

rates_1m['cny'] = missing_rates['SHICNY1MD=']
rates_1m['krw'] = missing_rates['KIKRW1MD=']
rates_1m['brl'] = missing_rates['BRLPRE1MZ=R']
rates_1m['mxn'] = missing_rates['MXTIIE1M=RR']
rates_1m['clp'] = missing_rates['CLPGOV1MZ=R']
rates_1m['pen'] = missing_rates['PEGOV1MZ=R']
rates_1m['php'] = missing_rates['PHGOVP1M=R']

rics = [f"{rate}3MD=" for rate in rate_list]
rates_3m = ld.get_history(
    universe=rics,
    interval="monthly",
    fields=["MID_PRICE"],
    start="1990-01-01",
    end=date.today().isoformat()
)
ld.close_session() 

# Rename columns and make lowercase
rates_3m.columns = [col.replace("3MD=", "") for col in rates_3m.columns]
rates_3m.columns = [col.lower() for col in rates_3m.columns]

# Save as CSV
equities_and_bonds.to_csv("Data/equities_and_bonds_raw.csv")
rates_1m.to_csv("Data/lseg_ir_1m_data_raw.csv")
rates_3m.to_csv("Data/lseg_ir_3m_data_raw.csv")
