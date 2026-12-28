"""
Adin Lamport
Fund Commitment Pacing Model
"""

rC = None   # rate of contribution
cc = None   # capital commitment
l = None    # life of fund (years)
b = None    # factors describing changes in the rate of dist. over time
g = None    # annual growth rate (%)
y = None    # yield (%)

c = None    # capital contributions
d = None    # distributions
nav = None  # net asset value

""" EQUATIONS """
pic = []
pic_sum = sum(pic)  # pic = paid in capital
c = rC * (cc - pic_sum)


""" Opens up a file and parses the information """

""" Runs the algorithm """