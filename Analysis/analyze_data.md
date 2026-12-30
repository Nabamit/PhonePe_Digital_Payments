# Data Analysis

This page explains what was analysed, which tests were used and what they showed. All code and charts are in the notebook [phonepe_data_analysis.ipynb](phonepe_data_analysis.ipynb).

- **Data used:** the three files in [Clean_Data](../Clean_Data/clean_data.md)
- **Tools:** Python, pandas, matplotlib and SciPy
- **Period:** 2018 Quarter 1 to 2026 Quarter 2. Yearly growth uses full years only (2018 to 2025)

## Questions

1. How fast did payments grow?
2. How did the mix of payment types change?
3. Which states and districts lead, and which grow fastest?
4. How does the average transaction value differ by state, and how does it change?
5. Where are there many users but few merchants?
6. What happened during COVID-19, and is there a season in the data?

## Measures used

1 lakh crore = 1 trillion rupees (1,000,000,000,000).

| Measure | Formula | Why it is used |
|---|---|---|
| ATV (average transaction value) | amount / number of transactions | Shows if payments are large or small |
| Growth | (this year / last year - 1) × 100 | Compares states of different sizes |
| CAGR | (last year / first year)^(1/7) - 1 | Average growth for each year, 2018 to 2025 |
| Users per merchant | registered users / registered merchants | A high number means that shops are missing |
| Merchant gap | users / India average - merchants | How many more merchants a state needs to reach the India average |
| Seasonal index | quarter / average of the quarters around it × 100 | Shows a season after removing growth. 100 is normal |

## Types of analysis

| Type | What was done | Main result |
|---|---|---|
| **Univariate** (one column) | Mean, median, spread, outliers, histograms, box plots and bar charts | Value is very uneven. The middle state has ₹1.2 lakh crore, but the mean is ₹4.3 lakh crore |
| **Bivariate** (two columns) | Spearman correlation, scatter plots and box plots by region | States with more users have more value (0.97). Size and growth are only weakly linked (-0.28) |
| **Multivariate** (three or more columns) | Heatmap of region, year and ATV, and a correlation chart | The average payment was lower in 2025 than in 2021 in every region |

## Hypothesis tests

**How to read this table**
- **H0** is the idea that there is no difference or no link. "Rejected" means the data does not support it.
- **Effect size** shows how big the difference or link is.

Each state is one observation, so the groups are small. Tests that do not need a normal distribution were used.

| No. | Question | H0 | Test | p-value | Adjusted p-value | Effect size | Result |
|---|---|---|---|---|---|---|---|
| 1 | Do North-East states grow faster? | Same growth in both groups | Mann-Whitney U | 1.2e-05 | 5e-05 | Rank-biserial = 0.90 | Rejected |
| 2 | Is there a season after removing growth? | Same in all four quarters | Kruskal-Wallis | 0.18 | 0.25 | epsilon² = 0.26 | Not rejected |
| 3 | Is the average payment linked to users per merchant? | There is no link | Spearman correlation | 0.13 | 0.25 | rho = 0.26 | Not rejected |
| 4 | Did the Retail share change from 2018 to 2025? | Same in both years | Wilcoxon signed-rank | 0.0046 | 0.014 | Rank-biserial = 0.53 | Rejected |
| 5 | Is the growth trend real? | Value does not change with time | Regression on the log of the value | 3.4e-18 | 1.7e-17 | R² = 0.91 | Rejected |

### Why each test was used, and what it means

1. **Mann-Whitney U** compares two separate small groups: 8 North-East states and 28 other states. The North-East grew much faster in 2025. The middle state grew 29.2%, against 18.7% in the rest.
2. **Kruskal-Wallis** compares four groups with 5 years in each. Quarter 4 has 28.6% of the year and looks special (p = 0.001). But after removing growth, there is no clear season. A small season could still be hidden, because 5 years is a short time.
3. **Spearman correlation** checks if two numbers go up together. It uses ranks, so Ladakh does not control the result. The link is weak and can be chance.
4. **Wilcoxon signed-rank** compares the same 36 states at two times. The Retail share went up in 26 states, with a middle change of 7.9 points. It went down in all 8 North-East states, Ladakh, and Andaman and Nicobar.
5. **Regression on the log** fits a line with the same growth every year. It gives 84.5% a year, close to the CAGR of 91.8%. Growth is now much slower than this line, so it should not be used to predict the future. The quarters are also linked to each other, so the real p-value is larger.

**Holm adjustment:** five tests were done, so the p-values were adjusted to lower the chance of a false result.

## Answers

| Question | Answer |
|---|---|
| 1. How fast did payments grow? | From ₹1.6 lakh crore (2018) to ₹155.4 lakh crore (2025), or 91.8% each year. Growth is slowing: it was 19.8% in 2025 |
| 2. How did the mix change? | Retail went from 49.3% to 61.9% of transactions. P2P fell from 47.3% to 32.0%. Utility was highest in 2021 (14.9%) |
| 3. Who leads, and who grows fastest? | Maharashtra (11.7%) and Karnataka (11.6%) lead. Bengaluru Urban is the largest district (₹7.9 lakh crore). Meghalaya grew fastest (42.8%) |
| 4. How does the average payment differ? | It fell from ₹1,827 (2020) to ₹1,209 (2025). Manipur is highest (₹1,719). Dadra and Nagar Haveli and Daman and Diu is lowest (₹808) |
| 5. Where are shops missing? | Ladakh has 94 users for each merchant. India has 14. Tamil Nadu needs the most new merchants (510,000) to reach the India average |
| 6. What did COVID-19 do, and is there a season? | Value fell 1.9% in the first lockdown, then jumped 47.5%. No clear season was found after removing growth |

## Recommendations

1. **Add shops in two ways.** Use small, local programmes in Ladakh, Lakshadweep, Sikkim and Meghalaya. Use large programmes in Tamil Nadu, Karnataka, Gujarat and Andhra Pradesh.
2. **Invest in the North-East**, with local languages and QR codes for small shops.
3. **Protect the strong markets.** Bengaluru, Pune and the Hyderabad area bring a large part of the value.
4. **Build for small payments.** Payments are getting smaller, so low cost and speed matter.
5. **Plan for steady growth.** Do not plan only for Quarter 4.

## Different from the first project notes

The first version of this repository had some notes. Two results are different here:

- The notes said merchant data starts late in 3 states. The data shows **18**: three start in 2019, and 15 start later in 2018.
- The notes said Quarter 4 is a season. The share of 28.6% is correct, but it comes mostly from growth.

## Limits

- The data shows only PhonePe, not all UPI payments in India.
- Registered users are not the same as active users.
- There is no rupee value for each payment type.
- There is no population data, so payments per person are not compared.
- 2026 has only two quarters.
- The tests show links. They do not prove the cause.
