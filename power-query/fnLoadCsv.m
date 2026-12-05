// Create a blank query named fnLoadCsv; disable load for this function.
(fileName as text, columnTypes as list) as table =>
let
    Source = Csv.Document(
        Web.Contents("https://raw.githubusercontent.com",
            [RelativePath = "vmtl/ghost-warehouse-bi/main/data/public/v1/" & fileName]),
        [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Expected = List.Transform(columnTypes, each _{0}),
    Checked = if Table.ColumnNames(Headers) = Expected then Headers
        else error "Unexpected CSV schema: " & fileName,
    Nulls = Table.ReplaceValue(Checked, "", null, Replacer.ReplaceValue, Expected),
    Typed = Table.TransformColumnTypes(Nulls, columnTypes, "en-US")
in
    Typed
