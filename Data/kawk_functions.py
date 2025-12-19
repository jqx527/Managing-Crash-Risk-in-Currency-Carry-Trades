import matplotlib.pyplot as plt
import pandas as pd
import macrobond_data_api as mda
from matplotlib import font_manager as fm
import math
import numpy as np
import matplotlib as mpl
import matplotlib.colors as mcolors
from matplotlib.patches import Rectangle
from typing import Optional, Dict, Sequence, Any

def MB_get_series(name):
    """
    Get a single series from Macrobond Data API.
    :param name: series name (string)
    :return: pandas DataFrame with data
    """
    series = mda.get_series(name)
    df = pd.DataFrame(series[0].values, index=series[0].dates, columns=[name])
    return df

# Funktion til at hente sektor data fra Macrobond API
def MB_get_data(currency = ""):
    """
    Get data from Macrobond Data API.
    :param currency: "" -> Local currency (default), "eur" -> Euro, "dkk" -> DKK, "u" -> US Dollar  (USD does not work)
    :return: pandas DataFrame with data
    """
    if currency not in ["", "eur", "u", "dkk"]:
        raise ValueError("currency must be '' (default), 'eur', 'dkk' or 'u'")
    benchmark_code = ['msci_990100g' + currency]
    print(benchmark_code)
    benchmark = mda.get_series(benchmark_code)
    codes = [f"msci_{i}g" for i in range(106796, 106806)]
    codes = [c + currency for c in codes]
    entities = mda.get_series(codes)
    df = pd.json_normalize([x.to_dict() for x in entities])

    df["Name"] = (
        df["metadata.FullDescription"]          # the column with the long string
        .str.replace('"', '', regex=False)    # drop the double-quotes if present
        .str.split(',')                       # split on commas → list
        .str[4]                               # take the 5-th chunk (0-based)
        .str.strip()                          # trim any spaces
    )
    data = (
        pd.DataFrame(df["Values"].to_list(),      # shape (n_series, n_dates)
                    index=df["Name"])            # rows = series
        .T                                      # → shape (n_dates, n_series)
    )
    data["date"] = df.iloc[0]["Dates"]
    data = data.set_index("date")
    data = data.sort_index()
    
    # Create benchmark DataFrame
    benchmark_df = pd.DataFrame(
        benchmark[0].values,
        index=benchmark[0].dates,
        columns=['Benchmark']
    )

    return data, benchmark_df

# Nykredit tema for matplotlib
# Dette tema bruger Nykredit Sans skrifttype og farver, der er i overensstemmelse med Nykredits visuelle identitet.

#font_path = "C:/WINDOWS/FONTS/NYKREDITSANS-LIGHT.TTF"
font_path = "C:/WINDOWS/FONTS/NYKREDITSANS-REGULAR.TTF"
#font_path = "C:/WINDOWS/FONTS/NYKREDITSANS-MEDIUM.TTF"
#font_path = "C:/WINDOWS/FONTS/NYKREDITSANS-BOLD.TTF"

nykredit_font = fm.FontProperties(fname=font_path)

base_style = {
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "black",
    "axes.labelcolor": "black",
    "xtick.color": "black",
    "ytick.color": "black",
    "grid.color": "gray",
    "text.color": "black",
    "font.family": nykredit_font.get_name(),
    "font.size": 12,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "legend.fontsize": 11,
    "grid.linestyle": "-",
    "grid.alpha": 0.5,
    "grid.linewidth": 0.5,
}

# themes.py continued
# Farver
hav = "#07094a"
horisont = "#0f1e82"
valmue = "#fb264e"
himmel = "#68d2df"
lys_gul ="#ffd568"
orange = "#fead63"
grøn = "#49bca3"
lilla = "#875ba3"
lys_blå = "#4192dc"
sand = "#ede8e6"
sten = "#ccc3b9"
havbund = "#948d86"
primær_50 = "#e1e3ef"
primær_100 = "#c3c7e0"
primær_200 = "#a5abd0"
primær_300 = "#878fc1"
primær_400 = "#6972b1"
primær_500 = "#4b56a1"
primær_600 = "#2d3a92"
primær_700 = "#0f1e82"
primær_800 = "#0b1466"
primær_900 = "#07094a"


tema_1_farver = [horisont,hav,himmel,valmue]
tema_2_farver = [hav, horisont,himmel,lys_blå,sand,sten,havbund]
tema_3_farver = [primær_900,primær_700,primær_500,primær_300,primær_100]
tema_4_farver = [hav,horisont,himmel,lys_blå,grøn,lys_gul,sand,sten,havbund]
tema_5_farver = [primær_900,primær_800,primær_700,primær_600,primær_500,primær_400,primær_300,primær_200,primær_100, primær_50]
tema_6_farver = [hav,himmel,valmue, orange, grøn, lilla, lys_blå, lys_gul, sten, havbund]
tema_7_farver = [horisont,valmue]

def build_theme(color_list):
    return {
        **base_style,
        "axes.prop_cycle": plt.cycler(color=color_list)
    }

tema_1 = build_theme(tema_1_farver)
tema_2 = build_theme(tema_2_farver)
tema_3 = build_theme(tema_3_farver)
tema_4 = build_theme(tema_4_farver)
tema_5 = build_theme(tema_5_farver)
tema_6 = build_theme(tema_6_farver)
tema_7 = build_theme(tema_7_farver)
temaer = {
    "tema_1": tema_1,
    "tema_2": tema_2,
    "tema_3": tema_3,
    "tema_4": tema_4,
    "tema_5": tema_5,
    "tema_6": tema_6,
    "tema_7": tema_7
}


# Samling af alle farver (navn -> hex)
nykredit_colors: Dict[str, str] = {
    "hav": hav,
    "horisont": horisont,
    "valmue": valmue,
    "himmel": himmel,
    "lys_gul": lys_gul,
    "orange": orange,
    "grøn": grøn,
    "lilla": lilla,
    "lys_blå": lys_blå,
    "sand": sand,
    "sten": sten,
    "havbund": havbund,
    "primær_50": primær_50,
    "primær_100": primær_100,
    "primær_200": primær_200,
    "primær_300": primær_300,
    "primær_400": primær_400,
    "primær_500": primær_500,
    "primær_600": primær_600,
    "primær_700": primær_700,
    "primær_800": primær_800,
    "primær_900": primær_900,
}

def show_all_colors(colors: Optional[Dict[str, str]] = None,
                    ncols: int = 5,
                    show_hex: bool = True,
                    title: str = "Nykredit farver",
                    figsize: tuple = (12, 7)):
    """
    Vis alle farver som farveprøver med navn (og evt. hex).
    colors: dict navn -> hex (default: nykredit_colors)
    ncols: antal kolonner i gitteret
    """
    import math, colorsys

    colors = colors or nykredit_colors

    def _hsv_key(item):
        rgb = mcolors.to_rgb(item[1])
        h, s, v = colorsys.rgb_to_hsv(*rgb)
        return (round(h, 3), round(s, 3), round(v, 3))

    items = sorted(colors.items(), key=_hsv_key)
    total = len(items)
    ncols = max(1, ncols)
    nrows = math.ceil(total / ncols)

    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
    axes = np.atleast_2d(axes)
    for ax in axes.ravel():
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_frame_on(False)

    for idx, (name, hexcode) in enumerate(items):
        r, c = divmod(idx, ncols)
        ax = axes[r, c]
        ax.add_patch(Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor=hexcode))
        label = f"{name}\n{hexcode.upper()}" if show_hex else name
        ax.text(0.5, -0.08, label, ha="center", va="top", fontsize=11, transform=ax.transAxes)

    for j in range(total, nrows * ncols):
        r, c = divmod(j, ncols)
        axes[r, c].axis("off")

    fig.suptitle(title, y=1.02, fontproperties=nykredit_font, fontsize=14)
    plt.tight_layout()
    return fig


def create_custom_theme(color_list):
    farver = []
    for i in color_list:
        if i not in nykredit_colors:
            raise ValueError(f"Color '{i}' is not a valid Nykredit color. Available colors: {list(nykredit_colors.keys())}")
        
        farver.append(nykredit_colors[i])

    tema = build_theme(farver)
    return tema