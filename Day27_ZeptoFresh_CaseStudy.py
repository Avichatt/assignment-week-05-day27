# Case Study: ZeptoFresh – 15-Minute Food & Essentials Delivery

"""
(a) Data Quality Diagnosis
Four key data quality issues are identified. 
1. delivery_time_mins = 0 is logically invalid (time >= 0 but not zero in real delivery), 
   classified as data entry error. It should be replaced with NaN and imputed using median: x_imputed = median(X). 
2. Extreme outlier order_value_Rs = 2.95 lakh distorts mean (mu), hence apply 
   winsorization: x' = min(x, P99). 
3. Negative prep_time_mins (< 0) is invalid -> replace with NaN and impute category-wise median. 
4. customer_rating has nulls and invalid zeros (expected 1-5), thus convert 0->NaN 
   and impute using conditional expectation E(X|city).

Diagram: Data -> [Validation] -> [Cleaning] -> [Modeling]

(b) Distribution Analysis
Since mean (18.4) > median (14.2), the distribution is positively skewed. 
This indicates a long right tail caused by extreme delays. 

ASCII diagram: | | # | ### | ##### |#######______ 

The skewness formula is: gamma = (mu - median)/sigma > 0. 
For modeling, apply log transformation: y = log(1 + x). 
This compresses large values and stabilizes variance, making distribution closer 
to normal (Gaussian), which improves regression assumptions. Without transformation, 
models overfit extreme cases. Hence, transformation ensures better generalization 
and reduces influence of outliers in predictive modeling.

(c) Correlation Interpretation
Correlation r = 0.74 between delivery_time_mins and refund_issued indicates strong 
linear association but not causation. The statement "delays cause refunds" is 
logically incorrect because correlation does not imply causality. 

Mathematically: r = cov(X,Y)/(sigma_x * sigma_y). 

High r means variables move together, not that X -> Y. Possible confounders 
include rain_flag (Z1) and traffic congestion (Z2), which influence both delay and refunds. 

Diagram: Z -> X and Z -> Y (confounding path). 

Establishing causation requires controlled experiments like A/B testing or 
causal inference methods (e.g., DAGs).

(d) Bimodal Pattern
A bimodal distribution indicates two underlying processes. In Tier-1 cities, 
peaks at 12-14 mins and 28-32 mins suggest dual operating regimes. Causes 
include traffic variability, order complexity, and hub congestion. 

ASCII diagram: # # ##### ### ___####_____####___ 

Ignoring bimodality violates assumption of single distribution P(X). A model 
may learn mean mu approx 20, which represents neither peak accurately. This leads 
to high prediction error. Proper approach: segment data using clustering or 
introduce features like peak_hour or city_type. This ensures model captures 
heterogeneity in operations.

(e) Precision vs Recall
Precision = TP/(TP+FP), Recall = TP/(TP+FN). 
In this case, false positives (FP) lead to unnecessary rider allocation (high cost), 
while false negatives (FN) lead to delayed delivery (customer churn). 
Given business constraint, minimizing FP is critical. Therefore, prioritize Precision. 

Diagram: 
Predicted Late     -> TP | FP 
Predicted Not Late -> FN | TN 

High precision ensures flagged orders are truly risky, optimizing resource allocation. 
Over-optimizing recall would increase FP, raising operational cost. Hence, a 
balanced threshold favoring precision aligns with business goals.

(f) Feature Engineering
Feature engineering enhances predictive power. Three features: 
1. delivery_speed = distance/time = d/t 
2. total_time = prep_time + delivery_time 
3. order_density = items_count/order_value 

These capture efficiency, total delay, and complexity respectively. 
Formula example: v = d/t reflects operational efficiency. 

Diagram: Raw Data -> Feature Transform -> Model 

These engineered features help model capture nonlinear patterns. For example, 
slow speed indicates traffic/rider inefficiency, while high total_time signals 
bottlenecks. Proper feature design improves model accuracy more than algorithm 
selection in many real-world systems.
"""

def main():
    print("ZeptoFresh Case Study Detailed Analysis File Created Successfully!")

if __name__ == "__main__":
    main()
