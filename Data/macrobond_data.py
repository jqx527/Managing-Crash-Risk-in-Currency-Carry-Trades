import kawk_functions as kf
from functools import reduce
import series_names

###### FX DATA ######
fx_data_list = []
for cross, ccy in series_names.cross_to_ccy.items():
    try:
        data = kf.MB_get_series([cross])

        # Name the column after the CCY
        data.columns = [ccy]

        fx_data_list.append(data)

    except Exception as e:
        print(f"Error fetching CPI data for {ccy} ({cross}): {e}")

# Merge all dataframes on the index (date)
fx_data_merged = reduce(lambda left, right: left.join(right, how='outer'), fx_data_list)
# Save as csv
fx_data_merged.to_csv('Data/fx_data_raw.csv')

###### CPI DATA ######
cpi_data_list = []
for cpi_code, ccy in series_names.macrobond_cpi_codes.items():
    try:
        data = kf.MB_get_series([cpi_code])

        # Name the column after the CCY
        data.columns = [ccy]

        cpi_data_list.append(data)

    except Exception as e:
        print(f"Error fetching CPI data for {ccy} ({cpi_code}): {e}")
cpi_data_merged = reduce(lambda left, right: left.join(right, how='outer'), cpi_data_list)

# save as csv
cpi_data_merged.to_csv('Data/cpi_data_raw.csv')

###### vix DATA ######

data = kf.MB_get_series(['vix'])
data.to_csv('Data/vix_data_raw.csv')


