
# Grocery Customer Retention: Sales, Marketing and Product Analysis

## Aim
Find households that may not purchase in the next 30 days and decide what to do about it.

## Objectives
1. Show which customers and categories drive sales.
2. Rank households by risk, so marketing knows whom to contact first.
3. Test which product suggestions work better.

## Key findings and outcomes
- **Sales:** Champions are 31.0% of households and bring 60.2% of sales.
- **Sales:** Top 20% of households bring 53.0% of sales.
- **Sales:** Discounts are 15.1% of sales before discount.
- **Marketing:** The model is used for risk ranking. Precision in top 10%: model 47.4%, simple rule 42.8%.
- **Marketing:** Coupon redemption is 12.3%.
- **Product:** New-category hit rate@5: rules 52.5%, popularity 55.0%.
- **Product:** Buy again precision@5: 79.5% against 75.8% for popular categories.

## Conclusion
The analysis shows who matters, who to contact first and which suggestions to try.
It does not prove that any action increases sales. A control-group test is needed for that.

## Next steps
1. Review the 3-page Python dashboard PNG/PDF reports and weekly Gmail summary.
2. Run the A/B test plan (smallest detectable difference: 10.1 percentage points).
3. Maintain automated CI checks on synthetic sample data with GitHub Actions.

## Limitations
Frequent-shopper households only; public US frequent-shopper data, not real company data; day numbers are not dates; no randomised experiment.
