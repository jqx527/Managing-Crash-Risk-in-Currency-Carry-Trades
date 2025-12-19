import pandas as pd
import numpy as np
from linearmodels.panel import PanelOLS
from Data.series_names import currency_classification


########## CONSTRUCTED VARIABLES ##########
def momentum(d_e: pd.DataFrame, k: int=6, shift: int = 1) -> pd.DataFrame:
    """
    k-month cumulative return momentum built from monthly returns (d_e)
    """
    return d_e.rolling(window=k, min_periods=k).sum().shift(shift)

def RER(fx_df: pd.DataFrame, cpi_df: pd.DataFrame,cpi_eur) -> pd.DataFrame:
    """
    q_it = e_it + (p^*_t - p_it)
    """
    # Subtract the euro CPI from to get CPI differentials
    cpi_df_adjusted = cpi_df.subtract(cpi_eur, axis=0)
    # Add fx_df and the adjusted cpi_df to get RER
    RER_df = fx_df + cpi_df_adjusted
    return RER_df

def RER_deviation(RER_df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate the deviation of RER from its mean for each currency.
    """
    # Calculate the mean RER for each currency
    mean_RER = RER_df.mean(axis=0)
    # Subtract the mean RER from each value in the DataFrame
    RER_deviation_df = RER_df - mean_RER
    return RER_deviation_df

############# DATA CLEANING FUNCTIONS #############
def clean_fx_data(start_date, end_date,momentum_lag=9, monthly=True):
    #Read data
    fx_df = pd.read_csv('Data/fx_data_raw.csv')
    # Resample to monthly or quarterly frequency
    fx_df['Date'] = pd.to_datetime(fx_df['Unnamed: 0'])
    fx_df = fx_df.drop('Unnamed: 0', axis=1)
    fx_df.set_index('Date', inplace=True)
    if monthly:
        fx_df = fx_df.resample('ME').last()
    else:
        fx_df = fx_df.resample('QE').last()
    # Convert EUR/USD to USD/EUR as its inverted compared to the rest of the data
    fx_df['usd'] = 1/fx_df['usd']
    # Invert FX rates to get domestic currency per EUR and take logs
    fx_df = 1 / fx_df
    fx_df = np.log(fx_df)
    # Calculate exchange rate changes and lagged changes
    d_e = fx_df.diff()
    d_e_lagged = d_e.shift(1)
    #calculate fx momentum
    mom_df = momentum(d_e, k=momentum_lag)
    return (
    fx_df.loc[start_date:end_date].copy(),
    d_e.loc[start_date:end_date].copy(),
    mom_df.loc[start_date:end_date].copy(),
    d_e_lagged.loc[start_date:end_date].copy(),
    )

def clean_ir_data(start_date, end_date, monthly=True): 
    #Read data
    if monthly:
        ir_df = pd.read_csv('Data/lseg_ir_1m_data_raw.csv')
        ir_df['Date'] = pd.to_datetime(ir_df['Date'])
        ir_df.set_index('Date', inplace=True)
    # compute the simple interest rate and convert to decimal
        ir_df = ir_df / 1200  # from annual percentage to monthly decimal
    else: # Not used in the paper 
        ir_df = pd.read_csv('Data/lseg_ir_3m_data_raw.csv')
        ir_df['Date'] = pd.to_datetime(ir_df['Date'])
        ir_df.set_index('Date', inplace=True)
        ir_df = ir_df.resample('QE').last()
        ir_df = ir_df / 400 
    # Compute interest rate differentials wrt EUR
    ir_diff = ir_df.subtract(ir_df['eur'], axis=0) 
    ir_diff = ir_diff.drop('eur', axis=1)
    # Filter data to desired date range and return
    return ir_df.loc[start_date:end_date].copy(), ir_diff.loc[start_date:end_date].copy()

def clean_cpi_data(start_date, end_date, monthly=True):
    #Read data
    cpi_df = pd.read_csv('Data/cpi_data_raw.csv')
    cpi_df['Date'] = pd.to_datetime(cpi_df['Unnamed: 0'])
    cpi_df = cpi_df.drop('Unnamed: 0', axis=1)
    cpi_df.set_index('Date', inplace=True)
    # If missing value use previous non-missing value
    cpi_df = cpi_df.ffill()
    if not monthly: # Not used in the paper
        cpi_df = cpi_df.resample('QE').last()
    # Take logs
    cpi_df = np.log(cpi_df)
    # Calculate yearly cpi changes
    if monthly:
        pi_df = cpi_df - cpi_df.shift(12)
    else:
        pi_df = cpi_df - cpi_df.shift(4)
    # Calculate inflation differentials wrt EUR
    pi_diff = pi_df.subtract(pi_df['eur'], axis=0)
    # Allign index with other data: BOM -> EOM
    cpi_df.index = cpi_df.index + pd.offsets.MonthEnd(0)
    pi_df.index = pi_df.index + pd.offsets.MonthEnd(0)
    pi_diff.index = pi_df.index 
    # Filter data to desired date range and return
    return cpi_df.loc[start_date:end_date].copy(), pi_df.loc[start_date:end_date].copy(), pi_diff.loc[start_date:end_date].copy()

def clean_vix_data(start_date, end_date):
    #Read data
    vix_df = pd.read_csv('Data/vix_data_raw.csv')
    vix_df['Date'] = pd.to_datetime(vix_df['Unnamed: 0'])
    vix_df = vix_df.drop('Unnamed: 0', axis=1)
    vix_df.set_index('Date', inplace=True)
    vix_df = vix_df.resample('ME').last()
    return vix_df.loc[start_date:end_date].copy()

# Master function to clean and process all data
def clean_and_process_data(start_date, end_date, currencies = None, momentum_lag=6, only_return_complete_data = False):
    # Clean and load individual datasets
    fx_df,d_e,mom_df,d_e_lagged = clean_fx_data(start_date, end_date,momentum_lag=momentum_lag)
    ir_df, ir_diff = clean_ir_data(start_date, end_date)
    cpi_df, pi_df,pi_diff = clean_cpi_data(start_date, end_date)
    # Save cpi_eur
    cpi_eur = cpi_df['eur'].copy()

    # Subset to specified currencies if provided
    if currencies is not None:
        fx_df = fx_df[currencies]
        d_e = d_e[currencies]
        ir_diff = ir_diff[currencies]
        cpi_df = cpi_df[currencies]
        pi_df = pi_df[currencies]
        ir_df = ir_df[currencies]
        pi_diff = pi_diff[currencies]
        mom_df = mom_df[currencies]
        d_e_lagged = d_e_lagged[currencies]

    # Get common columns between d_e and ir_diff
    common_list = [currency for currency in d_e.columns if currency in ir_diff.columns]

    # Align all dataframes to the same column order
    d_e            = d_e[common_list]
    ir_diff        = ir_diff[common_list]
    cpi_df         = cpi_df[common_list]
    pi_df          = pi_df[common_list]
    fx_df          = fx_df[common_list]
    ir_df          = ir_df[common_list]
    pi_diff        = pi_diff[common_list]
    d_e_lagged     = d_e_lagged[common_list]

    # Find columns with NO missing values across *all* dataframes
    if only_return_complete_data: # Not used in the paper
        all_dfs = [d_e, ir_diff, cpi_df, pi_df, fx_df, ir_df]
        valid_columns = d_e.columns[
            ~pd.concat([df.isna().any() for df in all_dfs], axis=1).any(axis=1)
        ]
        # Step : Subset each dataframe to valid columns only
        d_e            = d_e[valid_columns]
        ir_diff        = ir_diff[valid_columns]
        cpi_df         = cpi_df[valid_columns]
        pi_df          = pi_df[valid_columns]
        fx_df          = fx_df[valid_columns]
        ir_df          = ir_df[valid_columns]
        pi_diff        = pi_diff[valid_columns]

    # Safety check
    all_cols = [d_e, ir_diff, cpi_df, pi_df, fx_df, ir_df,pi_diff]
    first_cols = all_cols[0].columns.tolist()
    for df in all_cols[1:]:
        assert df.columns.tolist() == first_cols, f"Columns do not match in {df}"

    # Calculate RER and RER deviations
    RER_df = RER(fx_df, cpi_df,cpi_eur=cpi_eur)
    RER_deviation_df = RER_deviation(RER_df)

    # Drop missing countries cop and ars as well as dkk in all dataframes
    missing_countries = ['cop', 'ars', 'dkk']
    d_e, ir_diff, pi_df, RER_deviation_df, fx_df, ir_df, cpi_df, RER_df, pi_diff, mom_df,d_e_lagged = [
        df.drop(columns=missing_countries, errors='ignore').copy()
        for df in [d_e, ir_diff, pi_df, RER_deviation_df, fx_df, ir_df, cpi_df, RER_df, pi_diff, mom_df,d_e_lagged]
]
    # Compute realized returns
    carry = ir_diff.shift(1).reindex(index=d_e.index)
    realized_returns = carry + d_e
    return [d_e, ir_diff,pi_df,RER_deviation_df, fx_df, ir_df, cpi_df, RER_df,pi_diff,mom_df,realized_returns, d_e_lagged]

############ PANEL DATA CONSTRUCTION ############
def panel(
    start_date,
    end_date,
    *,
    currencies = None,
    momentum_lag: int = 6,
    lag: int = 1
) -> pd.DataFrame:
    
    # Get cleaned and processed data
    (
        d_e,               # d_e
        ir_diff,           # rate differential vs EUR
        pi_df,             # inflation level
        RER_deviation_df,  # q deviation
        fx_df,             # e level
        ir_df,             # rate level
        cpi_df,            # CPI level
        RER_df,            # q level
        pi_diff,           # inflation diff 
        mom_df,            # momentum
        realized_returns,
        d_e_lagged
    ) = clean_and_process_data(
        start_date, end_date,currencies=currencies,
        momentum_lag=momentum_lag,
        only_return_complete_data=False
    )
    def _stack_named(name: str, df: pd.DataFrame) -> pd.Series:
        s = df.stack()
        s.name = name
        return s

    stacked = [
        _stack_named("d_e", d_e),
        _stack_named("ir_level", ir_df),
        _stack_named("ir_diff", ir_diff),
        _stack_named("pi", pi_df),
        _stack_named("pi_diff", pi_diff),
        _stack_named("cpi", cpi_df),
        _stack_named("momentum", mom_df),
        _stack_named("q", RER_df),
        _stack_named("q_diff", RER_deviation_df),
        _stack_named("e", fx_df),
        _stack_named("realized_returns", realized_returns),
        _stack_named("d_e_lag", d_e_lagged),

    ]

    panel = pd.concat(stacked, axis=1).sort_index()

    # Lag RHS within currency and keep d_e contemporaneous
    rhs_cols = [c for c in panel.columns if c not in ("d_e","d_e_lag")]
    if lag and lag > 0:
        panel[rhs_cols] = panel[rhs_cols].groupby(level=1).shift(lag)

    # Drop NA after lagging, then change index
    panel = panel.dropna().reset_index(names=["date", "ccy"])   

    # Order columns with y first, then X's after 
    y_then_x = ["date", "ccy", "d_e"] + [c for c in panel.columns if c not in ("date", "ccy", "d_e")]
    panel = panel[y_then_x]
    return panel


############  REGRESSION MODELS ###############
def model_2(panel_df, add_time_effects=False):
    """
    panel_df columns: ['date','ccy','d_e','q_diff','d_e_lag','intdiff_lag','infldiff_lag']
    """
    panel = panel_df.set_index(['ccy', 'date']).sort_index()
    X2 = panel[['momentum']]
    results = PanelOLS(
        dependent=panel['d_e'],
        exog=X2,                        
        entity_effects=True,
        time_effects=add_time_effects,  
    ).fit(cov_type='clustered', cluster_entity=True, cluster_time=True)
    return results

def model_3(panel_df, add_time_effects=False):
    """
    panel_df columns: ['date','ccy','d_e','q_diff','d_e_lag','intdiff_lag','infldiff_lag']
    """
    panel = panel_df.set_index(['ccy', 'date']).sort_index()
    X2 = panel[['q_diff']]
    results = PanelOLS(
        dependent=panel['d_e'],
        exog=X2,                        
        entity_effects=True,
        time_effects=add_time_effects,  
    ).fit(cov_type='clustered', cluster_entity=True, cluster_time=True) # clustered SEs
    return results

def model_4(panel_df, add_time_effects=False):
    """
    panel_df columns: ['date','ccy','d_e','q_diff','d_e_lag','intdiff_lag','infldiff_lag']
    """
    panel = panel_df.set_index(['ccy', 'date']).sort_index()
    X2 = panel[['q_diff','ir_diff','pi_diff','d_e_lag']]
    results = PanelOLS(
        dependent=panel['d_e'],
        exog=X2,                        
        entity_effects=True,
        time_effects=add_time_effects,  
    ).fit(cov_type='clustered', cluster_entity=True, cluster_time=True) # clustered SEs
    return results

def model_5(panel_df, add_time_effects=False):
    """
    panel_df columns: ['date','ccy','d_e','q_diff','d_e_lag','intdiff_lag','infldiff_lag']
    """
    panel = panel_df.set_index(['ccy', 'date']).sort_index()
    # determine thresholds
    theta_q =  np.abs(panel['q_diff']).median()
    theta_i =  np.abs(panel['ir_diff']).median()
    hi_q = np.abs(panel['q_diff']) > theta_q
    hi_i = np.abs(panel['ir_diff']) > theta_i
    # regime dummies
    panel['hh'] = (hi_q & hi_i).astype(int)
    panel['hl'] = (hi_q & ~hi_i).astype(int)
    panel['lh'] = (~hi_q & hi_i).astype(int)
    panel['ll'] = (~hi_q & ~hi_i).astype(int)
    # base regressors
    base_X = panel[['q_diff', 'ir_diff', 'pi_diff', 'd_e_lag']]
    # interaction terms
    X_list = []
    for r in ['hh', 'hl', 'lh', 'll']:
        Xr = base_X.mul(panel[r], axis=0)
        Xr.columns = [f'{c}_{r}' for c in Xr.columns]
        X_list.append(Xr)
    X2 = pd.concat(X_list, axis=1)
    results = PanelOLS(
        dependent=panel['d_e'],
        exog=X2,                        
        entity_effects=True,
        time_effects=add_time_effects,  
    ).fit(cov_type='clustered', cluster_entity=True, cluster_time=True) # clustered SEs
    return results

def model_6(panel_df, start_date, end_date, vix_quantile=0.9, vix_window=24, add_time_effects=False):
    """
    panel_df columns: ['date','ccy','d_e','q_diff','d_e_lag','intdiff_lag','infldiff_lag']

    Uses a rolling VIX quantile to define high-vol regimes and interacts them with
    EM / neutral / safe_haven currency groups.
    """
    from Data.series_names import currency_classification_reg # currency groups for regression

    panel = panel_df.set_index(['ccy', 'date']).sort_index()

    # VIX with rolling quantile
    vix = clean_vix_data(start_date, end_date)
    vix = vix.shift(1)  # lag VIX by 1 month to avoid look-ahead
    # Regime classification
    vix_threshold = (
        vix['vix']
        .rolling(window=vix_window, min_periods=vix_window)
        .quantile(vix_quantile)
    )
    high_vix = vix['vix'] > vix_threshold
    high_vix_dates = high_vix[high_vix].index

    panel['high_vix'] = panel.index.get_level_values('date').isin(high_vix_dates).astype(int)

    # Currency groups
    panel['em'] = panel.index.get_level_values('ccy').map(
        lambda ccy: int('em' in currency_classification_reg.get(ccy, []))
    )
    # Create interaction term only if there are any currencies in the group
    if panel['em'].sum() == 0:
        panel.drop(columns=['em'], inplace=True)
    else:
        panel['high_vix_em_intercept'] = panel['high_vix'] * panel['em']

    panel['neutral'] = panel.index.get_level_values('ccy').map(
        lambda ccy: int('neutral' in currency_classification_reg.get(ccy, []))
    )
    if panel['neutral'].sum() == 0:
        panel.drop(columns=['neutral'], inplace=True)
    else:
        panel['high_vix_neutral_intercept'] = panel['high_vix'] * panel['neutral']

    panel['safe_haven'] = panel.index.get_level_values('ccy').map(
        lambda ccy: int('safe_haven' in currency_classification_reg.get(ccy, []))
    )
    if panel['safe_haven'].sum() == 0:
        panel.drop(columns=['safe_haven'], inplace=True)
    else:
        panel['high_vix_safe_haven_intercept'] = panel['high_vix'] * panel['safe_haven']

    # Build regressor matrix
    base_X = panel[['q_diff', 'ir_diff', 'pi_diff', 'd_e_lag']]

    X_list = [base_X]
    interaction_terms = ['high_vix_safe_haven_intercept', 'high_vix_neutral_intercept', 'high_vix_em_intercept']
    interaction_terms = [term for term in interaction_terms if term in panel.columns]

    if interaction_terms:
        X_list.append(panel[interaction_terms])

    X2 = pd.concat(X_list, axis=1)

    # Drop all-NaN columns
    X2 = X2.dropna(axis=1, how='all')

    # Drop constant columns (including all-zero) to avoid rank-deficiency
    if X2.shape[1] > 0:
        nunique = X2.nunique()
        X2 = X2.loc[:, nunique > 1]

    # If nothing left, skip this window
    if X2.shape[1] == 0:
        return None

    results = PanelOLS(
        dependent=panel['d_e'],
        exog=X2,                        
        entity_effects=True,
        time_effects=add_time_effects, 
    ).fit(cov_type='clustered', cluster_entity=True, cluster_time=True) # clustered SEs

    return results

def model_7(panel_df, start_date, end_date, vix_quantile=0.9, vix_window=24, add_time_effects=False):
    """
    Like model_6 but interactions are high_vix * group * ir_diff.
    """
    from Data.series_names import currency_classification_reg

    panel = panel_df.set_index(['ccy', 'date']).sort_index()

    # VIX with rolling quantile
    vix = clean_vix_data(start_date, end_date)
    vix = vix.shift(1)  # lag VIX by 1 month to avoid look-ahead
    # Regime classification
    vix_threshold = (
        vix['vix']
        .rolling(window=vix_window, min_periods=vix_window)
        .quantile(vix_quantile)
    )
    high_vix = vix['vix'] > vix_threshold
    high_vix_dates = high_vix[high_vix].index

    # Define high VIX dummy
    panel['high_vix'] = panel.index.get_level_values('date').isin(high_vix_dates).astype(int)

    # Currency groups
    panel['em'] = panel.index.get_level_values('ccy').map(
        lambda ccy: int('em' in currency_classification_reg.get(ccy, []))
    )
    # Create interaction term only if there are any currencies in the group
    if panel['em'].sum() == 0:
        panel.drop(columns=['em'], inplace=True)
    else:
        panel['high_vix_em'] = panel['high_vix'] * panel['em'] * panel['ir_diff']

    panel['neutral'] = panel.index.get_level_values('ccy').map(
        lambda ccy: int('neutral' in currency_classification_reg.get(ccy, []))
    )
    if panel['neutral'].sum() == 0:
        panel.drop(columns=['neutral'], inplace=True)
    else:
        panel['high_vix_neutral'] = panel['high_vix'] * panel['neutral'] * panel['ir_diff']

    panel['safe_haven'] = panel.index.get_level_values('ccy').map(
        lambda ccy: int('safe_haven' in currency_classification_reg.get(ccy, []))
    )
    if panel['safe_haven'].sum() == 0:
        panel.drop(columns=['safe_haven'], inplace=True)
    else:
        panel['high_vix_safe_haven'] = panel['high_vix'] * panel['safe_haven'] * panel['ir_diff']

    # Build regressor matrix
    base_X = panel[['q_diff', 'ir_diff', 'pi_diff', 'd_e_lag']]

    X_list = [base_X]
    interaction_terms = ['high_vix_safe_haven', 'high_vix_neutral', 'high_vix_em']
    interaction_terms = [term for term in interaction_terms if term in panel.columns]

    if interaction_terms:
        X_list.append(panel[interaction_terms])

    X2 = pd.concat(X_list, axis=1)

    # Drop all-NaN columns
    X2 = X2.dropna(axis=1, how='all')

    # Drop constant columns (including all-zero) to avoid rank-deficiency
    if X2.shape[1] > 0:
        nunique = X2.nunique()
        X2 = X2.loc[:, nunique > 1]

    if X2.shape[1] == 0:
        return None

    results = PanelOLS(
        dependent=panel['d_e'],
        exog=X2,                        
        entity_effects=True,
        time_effects=add_time_effects, 
    ).fit(cov_type='clustered', cluster_entity=True, cluster_time=True) # clustered SEs

    return results

############ OUT OF SAMPLE ANALYSIS ############
def expanding_window_analysis(
    model: str,
    start_date,
    end_date,
    currencies = None,
    *,
    initial_window_size: int,
    add_time_effects: bool = False,
    momentum_lag: int = 6,
    lag: int = 1,
    vix_quantile: float = 0.9,
    vix_window: int = 24,
):
    """
    Perform expanding window analysis using specified panel regression model.
    """
    # Get cleaned and processed data
    d_e, ir_diff, _, _, _, _, _, _, _, _, _,_ = clean_and_process_data(
        start_date, end_date,currencies=currencies,
        momentum_lag=momentum_lag,
    )
    unique_dates = d_e.index.sort_values().unique()

    if initial_window_size > len(unique_dates):
        raise ValueError("initial_window_size exceeds the number of available dates in the panel data.")

    rows = []
    if model =="1": # Benchmark model: return ir_diff directly
        return ir_diff.copy()

    # Expand window by moving the end date forward
    for end_idx in range(initial_window_size - 1, len(unique_dates)):
        end_date_i = pd.Timestamp(unique_dates[end_idx])

        # Build panel for [start_date, end_date_i]
        panel_df = panel(
            start_date=start_date,
            end_date=end_date_i,
            currencies=currencies,
            momentum_lag=momentum_lag,
            lag=lag,
        )
        # Fit model
        if model == '2':
            res = model_2(panel_df, add_time_effects=add_time_effects)
        elif model == '3':
            res = model_3(panel_df, add_time_effects=add_time_effects)
        elif model == '4':
            res = model_4(panel_df, add_time_effects=add_time_effects)
        elif model == '5':
            res = model_5(panel_df, add_time_effects=add_time_effects)
        elif model == '6':
            res = model_6(panel_df, start_date, end_date_i, add_time_effects=add_time_effects,vix_quantile=vix_quantile,vix_window=vix_window)
        elif model == '7':
            res = model_7(panel_df, start_date, end_date_i, add_time_effects=add_time_effects,vix_quantile=vix_quantile,vix_window=vix_window)
        else:
            raise ValueError("Model not recognized. Use '1', '2', '3','4', 5, 6 or 7.")

        if res is None:
            continue

        # Extract fitted values 
        fv = res.fitted_values
        if isinstance(fv, pd.DataFrame):
            if 'fitted_values' in fv.columns:
                fv = fv['fitted_values']
            elif fv.shape[1] == 1:
                fv = fv.iloc[:, 0]
            else:
                raise ValueError("res.fitted_values returned multiple columns.")
        
        # Get last in-sample date
        time_level = fv.index.names[-1]
        fit_last_date = pd.Timestamp(fv.index.get_level_values(time_level).max())

        # Extract fitted values for the last date
        s = fv.xs(fit_last_date, level=time_level)

        # Wide one-row DataFrame
        wide_row = s.to_frame().T
        wide_row.index = pd.Index([fit_last_date], name='date')
        wide_row.columns.name = 'ccy'

        rows.append(wide_row)

    # Raise an error if rows are empty
    if not rows:
        raise ValueError("No valid rows were generated during the expanding window analysis.")

    # Concatenate rows and ensure column order matches d_e
    result = pd.concat(rows).sort_index()
    result = result[d_e.columns]  

    return result

########### STRATEGY RETURNS FUNCTION ##############

def returns_from_strategy(signals, realized_returns,weights=None,exposure= None):
    """
    Calculate strategy returns based on signals and realized returns.
    """
    realized_returns = realized_returns[signals.columns]
    # Apply weighting scheme to signals
    if weights is None:
        # Baseline: simple sign of the signal
        W = np.sign(signals)

    elif weights == "raw":
        # raw signals
        W = signals.copy()

    elif weights == 'rank':
        # Demeaned ranks
        W = signals.rank(axis=1)
        W = W.sub(W.mean(axis=1), axis=0)

    elif weights == 'standardized':
        row_mean = signals.mean(axis=1)
        row_std  = signals.std(axis=1).replace(0, np.nan)
        W = signals.sub(row_mean, axis=0).div(row_std, axis=0).fillna(0.0)

    elif weights == 'thresholded':
        threshold = signals.std().mean()
        W = ((signals > threshold).astype(int) -
             (signals < -threshold).astype(int))

    else:
        raise ValueError(
            "weights must be None, 'raw', 'rank', "
            "'standardized', 'thresholded'"
        )

    # EXPOSURE / LEVERAGE NORMALIZATION

    if exposure == None:
        pass  # leave W as is

    elif exposure == "gross":
        # sum_i |w_{i,t}| = 1
        gross = W.abs().sum(axis=1)
        W = W.div(gross.replace(0, np.nan), axis=0).fillna(0.0)

    elif exposure == "l2":
        # ||w_t||_2 = 1
        l2 = np.sqrt((W**2).sum(axis=1))
        W = W.div(l2.replace(0, np.nan), axis=0).fillna(0.0)

    else:
        raise ValueError("exposure must be 'none', 'gross' or 'l2'.")
        
    # normalize to target average exposure of 100 to make results comparable across methods
    avg_exposure = W.abs().sum(axis=1).mean()
    c = 100 / avg_exposure
    W = W * c
        
    # Align signals with realized returns by shifting signals by 1 row
    shifted_W = W.shift(1)
    # Calculate strategy returns using the weights
    strategy_returns = shifted_W * realized_returns

    # Drop first row (no signal available)
    strategy_returns = strategy_returns.iloc[1:]
    strategy_returns.index = realized_returns.index[1:]

    # Only consider tradable currencies (non-missing signal and return)
    tradable = shifted_W.notna() & realized_returns.notna()
    tradable_returns = strategy_returns.where(tradable)
 
    # Portfolio returns
    strategy_returns["portfolio"] = tradable_returns.mean(axis=1, skipna=True)#  Equal-weighted portfolio return to make comparable to single-currency strategies and across time as number of active currencies may vary

    return strategy_returns

########## HELPERS FOR TABLE COMPUTATIONS AND PERFORMANCE ANALYSIS ##############
def get_currencies_by_category(category: str) -> list[str]:
    return [ccy for ccy, categories in currency_classification.items() if category in categories]

def hit_rate(signals: pd.DataFrame, d_e: pd.DataFrame) -> float:
    "Calculate hit rate of signals predicting the sign of d_e"
    # Align on dates and currencies
    common_idx = signals.index.intersection(d_e.index)
    common_cols = signals.columns.intersection(d_e.columns)
    # Subset to common index and columns
    s = signals.loc[common_idx, common_cols]
    r = d_e.loc[common_idx, common_cols]

    # Use lagged signals
    s_lag = s.shift(1)

    # Valid obs only
    mask = s_lag.notna() & r.notna()
    # Calculate hit rate matrix
    hits_matrix = (np.sign(s_lag) == np.sign(r)) & mask

    hits = hits_matrix.sum().sum() # number of correct predictions
    total = mask.sum().sum() # total number of predictions

    return np.nan if total == 0 else hits / total # hit rate

def regimes(vix: pd.DataFrame, vix_window: int = 24, vix_quantile: float = 0.9) -> pd.DatetimeIndex:
    """
    Return DatetimeIndex of dates classified as high-VIX regime
    based on a rolling quantile of lagged VIX.
    """
    # Lag VIX by one month to avoid look-ahead
    vix_lag = vix['vix'].shift(1)

    # Compute rolling quantile threshold
    vix_threshold = (
        vix_lag
        .rolling(window=vix_window, min_periods=vix_window)
        .quantile(vix_quantile)
    )
    # Identify high-VIX dates
    high_vix = vix_lag > vix_threshold
    high_vix_dates = high_vix[high_vix].index

    return high_vix_dates

def performance_regime_decomposition(
    returns,
    high_vix_dates: pd.DatetimeIndex
) -> dict:
    """
    Decompose performance by VIX regime for a single strategy.
    """

    # Get a Series of portfolio returns
    if isinstance(returns, pd.Series):
        port = returns.dropna()
    elif isinstance(returns, pd.DataFrame):
        if 'portfolio' not in returns.columns:
            raise ValueError("DataFrame must contain a 'portfolio' column.")
        port = returns['portfolio'].dropna()
    else:
        raise TypeError("returns must be a pandas Series or DataFrame.")

    # Align index
    high_vix_dates = high_vix_dates.intersection(port.index)

    # Split returns by regime
    high_vix_returns = port.loc[high_vix_dates]
    low_vix_returns  = port.drop(index=high_vix_dates)

    # Performance metrics
    hi_mu = high_vix_returns.mean()
    hi_sigma = high_vix_returns.std()
    lo_mu = low_vix_returns.mean()
    lo_sigma = low_vix_returns.std()
    hi_sharpe = hi_mu / hi_sigma if hi_sigma != 0 else np.nan
    lo_sharpe = lo_mu / lo_sigma if lo_sigma != 0 else np.nan
    
    # Compile results
    performance = {
        'High VIX Mean': hi_mu,
        'High VIX Std': hi_sigma,
        'High VIX Sharpe': hi_sharpe * np.sqrt(12),  # annualized
        'Low VIX Mean': lo_mu,
        'Low VIX Std': lo_sigma,
        'Low VIX Sharpe': lo_sharpe * np.sqrt(12),  # annualized
    }
    return performance


def performance_currency_decomposition(returns: pd.DataFrame, category: str) -> dict:
    """
    Compute equal-weighted portfolio performance for a given currency category.
    """

    # Get currencies in the specified category
    selected_currencies = get_currencies_by_category(category)

    # Filter to available currencies in returns DataFrame
    selected_currencies = [c for c in selected_currencies if c in returns.columns]
    if not selected_currencies:
        return {
            f'{category} Mean': np.nan,
            f'{category} Std': np.nan,
            f'{category} Sharpe': np.nan
        }
    # Get returns for selected currencies
    selected_returns = returns[selected_currencies]

    # Equal-weighted portfolio returns
    category_portfolio = selected_returns.mean(axis=1)

    # Performance metrics  
    mu = category_portfolio.mean()
    sigma = category_portfolio.std()
    sharpe = mu / sigma if sigma != 0 else np.nan
    
    # Compile results
    return {
        f'{category} Mean': mu,
        f'{category} Std': sigma,
        f'{category} Sharpe': sharpe * np.sqrt(12)  # annualized,
    }

def regime_performance_table(
    returns_dict: dict[str, pd.Series | pd.DataFrame],
    high_vix_dates: pd.DatetimeIndex
) -> pd.DataFrame:
    """
    Build a summary table of regime performance for multiple models.
    """
    # Iterate over models and compute performance decomposition
    rows = []
    for label, ret in returns_dict.items():
        perf = performance_regime_decomposition(ret, high_vix_dates)
        perf['Model'] = label
        rows.append(perf)
    # Compile into DataFrame
    df = pd.DataFrame(rows).set_index('Model')
    return df

def currency_class_performance_table(
    returns_dict: dict[str, pd.DataFrame],
    categories: list[str]
) -> pd.DataFrame:
    """
    Build a summary table of performance by currency category for multiple models.
    """
    # Iterate over models and compute performance decomposition
    rows = []
    for label, ret_df in returns_dict.items():
        # Ensure we only use per-currency columns
        if 'portfolio' in ret_df.columns:
            per_ccy = ret_df.drop(columns='portfolio')
        else:
            per_ccy = ret_df

        row = {'Model': label}
        for cat in categories:
            stats_cat = performance_currency_decomposition(per_ccy, cat)
            row.update(stats_cat)
        rows.append(row)
    # Compile into DataFrame
    df = pd.DataFrame(rows).set_index('Model')
    return df
