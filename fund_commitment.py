"""
Adin Lamport
Fund Commitment Pacing Model
"""

import numpy as np
import pandas as pd
import xlsxwriter

""" Strategy Header Types """
BUYOUT = None
VENTURE_CAPITAL = None
GROWTH_EQUITY = None

def run_takahashi_alexander_model(
    cap_commitment : float,
    life : int,
    rate_of_commitment: np.ndarray,
    growth : float,
    bow : float,
    yield_rate : float
) -> pd.DataFrame:
    # allocate 1D NumPy arrays
    periods = life + 1
    calls = np.zeros(periods)
    distributions = np.zeros(periods)
    nav = np.zeros(periods)
    pic = np.zeros(periods) # paid in capital

    # Step through time using [t] and [t - 1]
    for t in range(1, periods):
        # unfunded capital
        calls[t] =  rate_of_commitment[t] * (cap_commitment - pic[t - 1])
        pic[t] = pic[t - 1] + calls[t]

        # distribution rate
        rd = max(yield_rate, (t / life) ** bow)

        # distributions & nav equations
        distributions[t] = rd * (nav[t - 1] * (1 + growth))
        nav[t] = (nav[t - 1] * (1 + growth)) + calls[t] - distributions[t]

    # convert to a pandas DataFram for analysis
    df = pd.DataFrame({
        "period": np.arange(periods),
        "capital_calls": calls,
        "distributions": distributions,
        "net_cash_flow": distributions - calls,
        "paid_in_capital": pic,
        "unfunded_commitment": cap_commitment - pic,
        "nav": nav,
    })

    return df

def display(df: pd.DataFrame):
    with pd.ExcelWriter("fund_commitment_pacing_model.xlsx", engine="xlsxwriter") as writer:
        df.to_excel(writer, sheet_name="Cash_Flows", index=False)

        workbook = writer.book
        worksheet = writer.sheets["Cash_Flows"]

        currency_fmt = workbook.add_format({"num_format": "$#,##0"})
        header_fmt = workbook.add_format({"bold": True, "bottom": 1})

        # Apply header styling and freeze top row
        for col_num, value in enumerate(df.columns.values):
            worksheet.write(0, col_num, value, header_fmt)
        worksheet.freeze_panes(1, 0)

        # Format dollar columns (columns B through G -> index 1 to 6) and set widths
        worksheet.set_column("A:A", 10)
        worksheet.set_column("B:G", 18, currency_fmt)

""" parse through the june 2026 washington state investment board to collect information regarding private equity performances """
def data_collection():
    df = pd.read_excel("Fund Analysis.xlsx")

    cc = 1
    life = 12   # hard
    rC 


def main():
    # test using baseline parameters
    cap_commitment = 10000000
    life = 10
    rate_of_commitment = np.array([0.0, .25, .33, .50, .50, .50, .50, .50, .50, .50, .50])
    growth = .13
    bow = 1.8
    yield_rate = .01
    df = run_takahashi_alexander_model(cap_commitment, life, rate_of_commitment,growth, bow, yield_rate)

    data_collection()
    return

    # to display the df nicely
    print(df)
    display(df)

main()

# rC = None   # rate of contribution
# cc = None   # capital commitment
# l = None    # life of fund (years)
# b = None    # factors describing changes in the rate of dist. over time
# g = None    # annual growth rate (%)
# y = None    # yield (%)

# c = None    # capital contributions
# d = None    # distributions
# nav = None  # net asset value
