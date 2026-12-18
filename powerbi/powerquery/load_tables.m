// ============================================================================
// Power Query M Scripts for Grocery Retention Intelligence
// ============================================================================
// HOW TO USE:
// 1. In Power BI Desktop: Home -> Transform data -> Manage Parameters -> New Parameter
//    Name: FolderPath | Type: Text | Current Value: your local path to data\output_aggregated
// 2. For each query below: New Source -> Blank Query -> Advanced Editor -> paste the query block.
// ============================================================================

// --- PARAMETER: FolderPath ---
"C:\path\to\grocery-retention-intelligence\data\output_aggregated" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]

// --- 1. kpi_overall ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\kpi_overall.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"total_sales", Number.Type},
        {"baskets", Int64.Type},
        {"households", Int64.Type},
        {"avg_basket_value", Number.Type},
        {"total_discount", Number.Type}
    })
in
    ChangedTypes

// --- 2. kpi_period ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\kpi_period.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"period", Int64.Type},
        {"days_in_period", Int64.Type},
        {"sales", Number.Type},
        {"baskets", Int64.Type},
        {"active_households", Int64.Type},
        {"avg_basket_value", Number.Type}
    })
in
    ChangedTypes

// --- 3. kpi_category ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\kpi_category.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"department", Text.Type},
        {"commodity_desc", Text.Type},
        {"sales", Number.Type},
        {"baskets", Int64.Type},
        {"discount", Number.Type}
    })
in
    ChangedTypes

// --- 4. kpi_store ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\kpi_store.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"store_id", Int64.Type},
        {"sales", Number.Type},
        {"baskets", Int64.Type}
    })
in
    ChangedTypes

// --- 5. segment_summary ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\segment_summary.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"segment", Text.Type},
        {"households", Int64.Type},
        {"avg_recency_days", Number.Type},
        {"avg_baskets", Number.Type},
        {"total_sales", Number.Type},
        {"household_pct", Number.Type},
        {"sales_pct", Number.Type}
    })
in
    ChangedTypes

// --- 6. cohort_retention ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\cohort_retention.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"cohort", Int64.Type},
        {"periods_later", Int64.Type},
        {"cohort_size", Int64.Type},
        {"active", Int64.Type},
        {"retention_pct", Number.Type}
    })
in
    ChangedTypes

// --- 7. campaign_results ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\campaign_results.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"campaign", Int64.Type},
        {"description", Text.Type},
        {"customer_group", Text.Type},
        {"households", Int64.Type},
        {"avg_daily_spend_before", Number.Type},
        {"avg_daily_spend_during", Number.Type}
    })
in
    ChangedTypes

// --- 8. coupon_redemption ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\coupon_redemption.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"campaign", Int64.Type},
        {"targeted_households", Int64.Type},
        {"redeeming_households", Int64.Type},
        {"redemption_rate_pct", Number.Type}
    })
in
    ChangedTypes

// --- 9. churn_model_results ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\churn_model_results.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"method", Text.Type},
        {"roc_auc", Number.Type},
        {"average_precision", Number.Type},
        {"precision_top_10pct", Number.Type},
        {"capture_top_10pct", Number.Type},
        {"lift_vs_random", Number.Type}
    })
in
    ChangedTypes

// --- 10. calibration_check ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\calibration_check.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"risk_band", Text.Type},
        {"rows", Int64.Type},
        {"mean_predicted_pct", Number.Type},
        {"actual_no_purchase_pct", Number.Type},
        {"brier_score", Number.Type}
    })
in
    ChangedTypes

// --- 11. recommendation_results ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\recommendation_results.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"method", Text.Type},
        {"hit_rate_at_5", Number.Type}
    })
in
    ChangedTypes

// --- 12. recommendation_rules ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\recommendation_rules.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"item_a", Text.Type},
        {"item_b", Text.Type},
        {"together", Int64.Type},
        {"support", Number.Type},
        {"confidence", Number.Type},
        {"lift", Number.Type}
    })
in
    ChangedTypes

// --- 13. buy_again_results ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\buy_again_results.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"method", Text.Type},
        {"precision_at_5_pct", Number.Type}
    })
in
    ChangedTypes

// --- 14. discount_by_segment ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\discount_by_segment.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"segment", Text.Type},
        {"discount_pct", Number.Type}
    })
in
    ChangedTypes

// --- 15. ab_test_plan (value column mixes text and numbers, so it intentionally loads as Text.Type and is parsed with VALUE(SELECTEDVALUE(...)) in DAX) ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\ab_test_plan.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"item", Text.Type},
        {"value", Text.Type}
    })
in
    ChangedTypes

// --- 16. key_metrics ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\key_metrics.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"metric", Text.Type},
        {"value", Number.Type}
    })
in
    ChangedTypes

// --- 17. risk_summary ---
let
    Source = Csv.Document(File.Contents(FolderPath & "\risk_summary.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"risk_level", Text.Type},
        {"segment", Text.Type},
        {"action", Text.Type},
        {"households", Int64.Type}
    })
in
    ChangedTypes
