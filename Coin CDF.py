import scipy.stats as stats

# Calculating the probability
prob = 1 - stats.binom.cdf(6, 10, 0.5)

print(f"The probability of getting 6 heads in 10 filps :- {prob}")