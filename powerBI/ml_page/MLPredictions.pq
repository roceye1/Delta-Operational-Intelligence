// Create a blank query named MLDataFolder containing the quoted folder path.
// Example: "C:\Data\local_powerbi_data"
// Create another blank query named MLPredictions and paste this query.
let
    Source = Csv.Document(
        File.Contents(MLDataFolder & "/test_predictions_2025.csv"),
        [Delimiter=",", Columns=21, Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {
        {"flight_date", type date}, {"flight_number", type text},
        {"operating_carrier", type text}, {"origin", type text},
        {"destination", type text}, {"route", type text},
        {"scheduled_departure", type text}, {"scheduled_arrival", type text},
        {"scheduled_departure_hour", Int64.Type},
        {"scheduled_elapsed_time", type number}, {"distance_miles", type number},
        {"raw_delay_probability", type number}, {"delay_probability", type number},
        {"predicted_delay", Int64.Type}, {"actual_delay", Int64.Type},
        {"risk_level", type text}, {"correct_prediction", Int64.Type},
        {"true_positive", Int64.Type}, {"false_positive", Int64.Type},
        {"false_negative", Int64.Type}, {"true_negative", Int64.Type}
    }, "en-US"),
    RiskOrder = Table.AddColumn(Typed, "risk_sort", each
        if [risk_level] = "Low" then 1
        else if [risk_level] = "Medium" then 2
        else if [risk_level] = "High" then 3
        else if [risk_level] = "Critical" then 4
        else error "Unknown risk level", Int64.Type),
    Month = Table.AddColumn(RiskOrder, "month_start", each Date.StartOfMonth([flight_date]), type date)
in
    Month
