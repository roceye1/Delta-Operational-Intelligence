let
    Source = Csv.Document(Binary.Decompress(Web.Contents("https://raw.githubusercontent.com/roceye1/Delta-Operational-Intelligence/ea0611b644e3ff2ee754ef44d1cab8d2ce5de787/powerBI/ml_data/report_predictions_2025.csv.gz"), Compression.GZip), [Delimiter=",", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"flight_date", type date}, {"flight_number", type text}, {"operating_carrier", type text}, {"origin", type text}, {"destination", type text}, {"delay_probability", type number}, {"predicted_delay", Int64.Type}, {"actual_delay", Int64.Type}, {"risk_level", type text}}, "en-US"),
    Checked = if Table.RowCount(Typed) = 258903 then Typed else error "Reporting row count does not match the verified source",
    Route = Table.AddColumn(Checked, "route", each [origin] & "-" & [destination], type text),
    TP = Table.AddColumn(Route, "true_positive", each if [actual_delay]=1 and [predicted_delay]=1 then 1 else 0, Int64.Type),
    FP = Table.AddColumn(TP, "false_positive", each if [actual_delay]=0 and [predicted_delay]=1 then 1 else 0, Int64.Type),
    FN = Table.AddColumn(FP, "false_negative", each if [actual_delay]=1 and [predicted_delay]=0 then 1 else 0, Int64.Type),
    TN = Table.AddColumn(FN, "true_negative", each if [actual_delay]=0 and [predicted_delay]=0 then 1 else 0, Int64.Type),
    Correct = Table.AddColumn(TN, "correct_prediction", each if [actual_delay]=[predicted_delay] then 1 else 0, Int64.Type),
    RiskOrder = Table.AddColumn(Correct, "risk_sort", each if [risk_level]="Low" then 1 else if [risk_level]="Medium" then 2 else if [risk_level]="High" then 3 else if [risk_level]="Critical" then 4 else error "Unknown risk band", Int64.Type),
    Month = Table.AddColumn(RiskOrder, "month_start", each Date.StartOfMonth([flight_date]), type date),
    Rows = Table.AddIndexColumn(Month, "report_row_id", 1, 1, Int64.Type)
in
    Rows
