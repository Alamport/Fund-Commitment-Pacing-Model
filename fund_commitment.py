"""
Adin Lamport
Fund Commitment Pacing Model
"""

import numpy as np
import pandas as pd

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
        
    })

    return df

# rC = None   # rate of contribution
# cc = None   # capital commitment
# l = None    # life of fund (years)
# b = None    # factors describing changes in the rate of dist. over time
# g = None    # annual growth rate (%)
# y = None    # yield (%)

# c = None    # capital contributions
# d = None    # distributions
# nav = None  # net asset value

# """ EQUATIONS """
# # capital contributions
# pic = []
# pic_sum = sum(pic)  # pic = paid in capital
# c = rC * (cc - pic_sum)

# # distributions
# t = None    # time
# distribution_rate = max(y, Math.power((t/l), b))
# d = distribution_rate * (nav * (1+g))   

# # net asset value
# nav =  (nav_prior * (1 + g)) + c - d


""" Opens up a file and parses the information """

""" Runs the algorithm """