from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_CSV = PROJECT_ROOT / "sample_data" / "raw_supplier_leads.csv"
OUTPUT_XLSX = PROJECT_ROOT / "output" / "china_linear_guide_supplier_intelligence_sample.xlsx"

HEADER_FILL = PatternFill(fill_type="solid", fgColor="1F4E78")
HEADER_FONT = Font(color="FFFFFF", bold=True)
SUBHEADER_FILL = PatternFill(fill_type="solid", fgColor="D9EAF7")
STAGE_FILL = PatternFill(fill_type="solid", fgColor="EAF3E2")
CAUTION_FILL = PatternFill(fill_type="solid", fgColor="FFF2CC")
REJECT_FILL = PatternFill(fill_type="solid", fgColor="FCE4D6")
THIN_BORDER = Border(
    left=Side(style="thin", color="D0D7DE"),
    right=Side(style="thin", color="D0D7DE"),
    top=Side(style="thin", color="D0D7DE"),
    bottom=Side(style="thin", color="D0D7DE"),
)

SHEET_ORDER = [
    "supplier_master",
    "shortlist",
    "workflow_example",
    "scoring_logic",
    "source_evidence",
    "method_notes",
]

SHEET_COLUMN_WIDTHS = {
    "supplier_master": {
        "A": 12,
        "B": 28,
        "C": 20,
        "D": 16,
        "E": 14,
        "F": 18,
        "G": 30,
        "H": 28,
        "I": 58,
        "J": 20,
        "K": 20,
        "L": 26,
        "M": 24,
        "N": 22,
        "O": 18,
        "P": 18,
        "Q": 18,
        "R": 18,
        "S": 16,
        "T": 28,
        "U": 26,
        "V": 24,
        "W": 26,
        "X": 24,
        "Y": 24,
        "Z": 28,
        "AA": 58,
        "AB": 58,
    },
    "shortlist": {
        "A": 12,
        "B": 28,
        "C": 20,
        "D": 16,
        "E": 14,
        "F": 18,
        "G": 28,
        "H": 16,
        "I": 22,
        "J": 24,
        "K": 26,
        "L": 24,
        "M": 18,
        "N": 24,
        "O": 56,
        "P": 56,
        "Q": 24,
    },
    "workflow_example": {
        "A": 20,
        "B": 12,
        "C": 28,
        "D": 28,
        "E": 44,
        "F": 52,
    },
    "scoring_logic": {"A": 26, "B": 14, "C": 58, "D": 46},
    "source_evidence": {
        "A": 12,
        "B": 28,
        "C": 18,
        "D": 30,
        "E": 28,
        "F": 56,
        "G": 24,
        "H": 24,
        "I": 24,
        "J": 24,
    },
    "method_notes": {"A": 24, "B": 88},
}


def keyword_hits(text: str, keywords: list[str]) -> int:
    normalized = text.lower()
    return sum(1 for keyword in keywords if keyword in normalized)


def bounded_score(value: int, max_points: int) -> int:
    return max(0, min(value, max_points))


def normalize_supplier_type(combined: str, source_platform: str) -> str:
    if any(token in combined for token in ["workshop", "machining", "manufacturing", "factory-style", "sample factory"]):
        return "Likely manufacturer"
    if any(token in combined for token in ["integrator", "systems integration", "assembly", "module buyers"]):
        return "Manufacturer / integrator mix"
    if "1688" in source_platform or any(
        token in combined for token in ["reselling", "trader", "sourcing office", "commerce-led", "aggregates multiple factories"]
    ):
        return "Trader risk / unclear"
    return "Needs identity confirmation"


def build_qualification_signal_summary(
    manufacturer_probability: int,
    export_maturity: int,
    engineering_depth: int,
    website_quality: int,
) -> str:
    signals: list[str] = []
    if manufacturer_probability >= 18:
        signals.append("factory-style production cues")
    elif manufacturer_probability >= 13:
        signals.append("some manufacturing indicators")
    else:
        signals.append("limited factory proof")

    if export_maturity >= 15:
        signals.append("usable export-facing communication")
    elif export_maturity >= 11:
        signals.append("partial export readiness")
    else:
        signals.append("domestic or marketplace-heavy engagement path")

    if engineering_depth >= 14:
        signals.append("good technical relevance")
    else:
        signals.append("moderate technical detail")

    if website_quality >= 8:
        signals.append("clear website review path")
    elif website_quality <= 5:
        signals.append("thin website support")

    return "; ".join(signals)


def build_export_readiness_note(source_platform: str, combined: str, export_maturity: int) -> str:
    if export_maturity >= 15:
        return "English-facing inquiry path and product framing appear workable for first outreach."
    if "1688" in source_platform:
        return "Domestic-market trail is stronger than export workflow, so buyer communication setup is still uncertain."
    if any(token in combined for token in ["template-driven", "manual", "modest"]):
        return "Basic export intent is visible, but the communication flow still looks manually maintained."
    return "Usable for research, but export responsiveness would need confirmation during outreach."


def build_website_observation(source_platform: str, website_quality: int, combined: str) -> str:
    if "direct website" in source_platform and website_quality >= 8:
        return "Direct site is organized enough for screenshot review and product-page triage."
    if any(token in combined for token in ["rough", "uneven", "template-driven", "sparse"]):
        return "Website is operational but uneven, with enough friction to slow supplier review."
    if "1688" in source_platform:
        return "Most visible evidence comes from marketplace pages rather than a durable company site."
    return "Website presence is usable, though not strong enough to remove identity questions."


def build_sourcing_concern_summary(combined: str, source_platform: str, catalog_specialization: int) -> str:
    concerns: list[str] = []
    if "1688" in source_platform:
        concerns.append("marketplace-led sourcing trail")
    if any(token in combined for token in ["trader", "reselling", "sourcing office", "commerce-led", "aggregates multiple factories"]):
        concerns.append("manufacturer identity still ambiguous")
    if any(token in combined for token in ["accessory", "aftermarket", "support hardware", "broad bearing mix"]):
        concerns.append("portfolio may be too accessory-heavy")
    if catalog_specialization <= 10:
        concerns.append("niche fit is only moderate")
    if any(token in combined for token in ["limited", "thin", "sparse", "light"]):
        concerns.append("visible proof set remains thin")
    return "; ".join(concerns) if concerns else "No major first-pass concern beyond routine verification."


def build_analyst_review_status(total_score: int, manufacturer_probability: int, website_quality: int) -> str:
    if total_score >= 66 and manufacturer_probability >= 16 and website_quality >= 6:
        return "Reviewed for shortlist"
    if total_score >= 58:
        return "Keep in active review"
    if total_score >= 54:
        return "Research backup only"
    return "Parked after first pass"


def build_shortlist_decision(total_score: int, manufacturer_probability: int, export_maturity: int, concern_summary: str) -> str:
    if total_score >= 66 and manufacturer_probability >= 16 and export_maturity >= 12:
        return "Advance to shortlist"
    if (
        total_score >= 60
        and manufacturer_probability >= 10
        and export_maturity >= 12
        and "portfolio may be too accessory-heavy" not in concern_summary
    ):
        return "Advance with caution"
    if total_score >= 56:
        return "Hold for more evidence"
    return "Do not shortlist"


def build_risk_flags(
    source_platform: str,
    combined: str,
    normalized_supplier_type: str,
    website_quality: int,
) -> str:
    risk_flags: list[str] = []
    if "1688" in source_platform:
        risk_flags.append("Marketplace-led sourcing trail")
    if normalized_supplier_type == "Trader risk / unclear":
        risk_flags.append("Trader / manufacturer ambiguity")
    if any(token in combined for token in ["accessory", "aftermarket", "support hardware"]):
        risk_flags.append("Lower specialization confidence")
    if website_quality <= 5:
        risk_flags.append("Weak website proof layer")
    risk_flags.append("Demo-only, unverified record")
    return "; ".join(risk_flags)


def build_recommendation_band(total_score: int) -> str:
    if total_score >= 66:
        return "Strong shortlist candidate"
    if total_score >= 60:
        return "Shortlist with caution"
    if total_score >= 54:
        return "Research-only candidate"
    return "Exclude from active shortlist"


def score_row(row: pd.Series) -> pd.Series:
    product_focus = str(row["product_focus"])
    evidence_notes = str(row["evidence_notes"])
    source_platform = str(row["source_platform"]).lower()
    combined = f"{product_focus} {evidence_notes}".lower()

    manufacturer_probability = 8
    manufacturer_probability += 4 * keyword_hits(
        combined,
        ["factory", "manufacturing", "machining", "workshop", "genuine manufacturer", "fabrication base"],
    )
    manufacturer_probability += 2 * keyword_hits(
        combined,
        ["oem", "custom", "customized", "processing", "production", "assembly fixtures"],
    )
    manufacturer_probability -= 3 * keyword_hits(
        combined,
        ["trader", "reselling", "sourcing office", "commerce-led", "aggregates multiple factories"],
    )
    manufacturer_probability -= 2 * keyword_hits(
        combined,
        ["integrator", "assembly sourcing", "marketplace-managed"],
    )
    manufacturer_probability = bounded_score(manufacturer_probability, 25)

    export_maturity = 5
    if "direct website" in source_platform:
        export_maturity += 7
    elif "made-in-china" in source_platform:
        export_maturity += 6
    elif "alibaba" in source_platform:
        export_maturity += 5
    elif "1688" in source_platform:
        export_maturity += 2
    export_maturity += 2 * keyword_hits(combined, ["export", "english", "rfq", "quote", "inquiry", "buyers"])
    export_maturity -= keyword_hits(combined, ["domestic-market", "uncertain", "modest", "manual"])
    export_maturity = bounded_score(export_maturity, 20)

    engineering_depth = 6
    engineering_depth += 3 * keyword_hits(
        combined,
        ["precision", "miniature", "cnc", "ball screw", "cross-roller", "stainless", "machine-tool"],
    )
    engineering_depth += 2 * keyword_hits(
        combined,
        ["spec", "technical", "processing", "customization", "fixture", "optical", "semiconductor"],
    )
    engineering_depth = bounded_score(engineering_depth, 20)

    catalog_specialization = 7
    catalog_specialization += 2 * keyword_hits(
        combined,
        ["linear guide", "guide", "guideway", "linear motion", "rail", "slider", "profile rail"],
    )
    catalog_specialization += keyword_hits(combined, ["cross-roller", "miniature", "stainless"])
    catalog_specialization -= 2 * keyword_hits(
        combined,
        ["accessory", "aftermarket", "support hardware", "broad", "bearing mix", "bundle"],
    )
    catalog_specialization = bounded_score(catalog_specialization, 15)

    website_quality = 5
    if "direct website" in source_platform:
        website_quality += 2
    website_quality += 2 * keyword_hits(combined, ["organized", "coherent", "clean", "catalog", "menus"])
    website_quality += keyword_hits(combined, ["download", "product-page", "site structure"])
    website_quality -= keyword_hits(combined, ["rough", "uneven", "template-driven", "sparse", "thin"])
    website_quality = bounded_score(website_quality, 10)

    commercial_clarity = 5
    commercial_clarity += 2 * keyword_hits(
        combined,
        ["rfq", "quote", "sample-order", "buyers", "commercially approachable", "outreach", "application"],
    )
    commercial_clarity += 2 if "made-in-china" in source_platform or "alibaba" in source_platform else 0
    commercial_clarity -= keyword_hits(combined, ["uncertain", "identity questions"])
    commercial_clarity = bounded_score(commercial_clarity, 10)

    total_score = (
        manufacturer_probability
        + export_maturity
        + engineering_depth
        + catalog_specialization
        + website_quality
        + commercial_clarity
    )

    normalized_supplier_type = normalize_supplier_type(combined, source_platform)
    qualification_signal_summary = build_qualification_signal_summary(
        manufacturer_probability, export_maturity, engineering_depth, website_quality
    )
    export_readiness_note = build_export_readiness_note(source_platform, combined, export_maturity)
    website_observation = build_website_observation(source_platform, website_quality, combined)
    sourcing_concern_summary = build_sourcing_concern_summary(combined, source_platform, catalog_specialization)
    analyst_review_status = build_analyst_review_status(total_score, manufacturer_probability, website_quality)
    shortlist_decision = build_shortlist_decision(
        total_score, manufacturer_probability, export_maturity, sourcing_concern_summary
    )
    recommendation_band = build_recommendation_band(total_score)
    risk_flags = build_risk_flags(source_platform, combined, normalized_supplier_type, website_quality)

    qualification_rationale = (
        f"{normalized_supplier_type} supplier lead with {qualification_signal_summary}; "
        f"current analyst position is {shortlist_decision.lower()}."
    )
    verification_note = (
        f"{sourcing_concern_summary} Next step would be identity cross-check, catalog review, and a first outreach test."
    )

    return pd.Series(
        {
            "normalized_supplier_type": normalized_supplier_type,
            "qualification_signal_summary": qualification_signal_summary,
            "export_readiness_note": export_readiness_note,
            "website_observation": website_observation,
            "sourcing_concern_summary": sourcing_concern_summary,
            "analyst_review_status": analyst_review_status,
            "manufacturer_probability": manufacturer_probability,
            "export_maturity": export_maturity,
            "engineering_depth": engineering_depth,
            "catalog_specialization": catalog_specialization,
            "website_quality": website_quality,
            "commercial_clarity": commercial_clarity,
            "total_score": total_score,
            "recommendation_band": recommendation_band,
            "shortlist_decision": shortlist_decision,
            "risk_flags": risk_flags,
            "qualification_rationale": qualification_rationale,
            "verification_note": verification_note,
        }
    )


def build_supplier_master(raw_df: pd.DataFrame) -> pd.DataFrame:
    scored = raw_df.apply(score_row, axis=1)
    supplier_master = pd.concat([raw_df, scored], axis=1)
    sort_columns = ["total_score", "manufacturer_probability", "export_maturity", "website_quality"]
    return supplier_master.sort_values(by=sort_columns, ascending=[False, False, False, False]).reset_index(drop=True)


def build_shortlist(supplier_master: pd.DataFrame) -> pd.DataFrame:
    shortlist = supplier_master.loc[
        supplier_master["shortlist_decision"].isin(["Advance to shortlist", "Advance with caution"]),
        [
            "supplier_id",
            "english_name",
            "chinese_name",
            "city",
            "province",
            "source_platform",
            "product_focus",
            "normalized_supplier_type",
            "qualification_signal_summary",
            "export_readiness_note",
            "website_observation",
            "sourcing_concern_summary",
            "total_score",
            "recommendation_band",
            "shortlist_decision",
            "qualification_rationale",
            "verification_note",
        ],
    ].copy()
    return shortlist.reset_index(drop=True)


def build_workflow_example(supplier_master: pd.DataFrame) -> pd.DataFrame:
    candidate = supplier_master.loc[
        supplier_master["shortlist_decision"].isin(["Advance to shortlist", "Advance with caution"])
    ].iloc[0]

    return pd.DataFrame(
        [
            {
                "workflow_stage": "Raw Lead",
                "supplier_id": candidate["supplier_id"],
                "analyst_view": candidate["english_name"],
                "key_signal": candidate["source_platform"],
                "decision_note": "Lead entered the file from a visible sourcing channel with relevant product fit.",
                "supporting_detail": candidate["evidence_notes"],
            },
            {
                "workflow_stage": "Normalized Supplier",
                "supplier_id": candidate["supplier_id"],
                "analyst_view": candidate["normalized_supplier_type"],
                "key_signal": f"{candidate['city']}, {candidate['province']}",
                "decision_note": "Name, location, and product scope are normalized so the lead can be compared against the broader longlist.",
                "supporting_detail": candidate["product_focus"],
            },
            {
                "workflow_stage": "Qualification Signals",
                "supplier_id": candidate["supplier_id"],
                "analyst_view": candidate["qualification_signal_summary"],
                "key_signal": f"Score {candidate['total_score']}/100",
                "decision_note": "First-pass commercial and technical signals are summarized before outreach effort is spent.",
                "supporting_detail": candidate["export_readiness_note"],
            },
            {
                "workflow_stage": "Risk Notes",
                "supplier_id": candidate["supplier_id"],
                "analyst_view": candidate["sourcing_concern_summary"],
                "key_signal": candidate["risk_flags"],
                "decision_note": "Ambiguity is kept visible instead of being buried inside the score.",
                "supporting_detail": candidate["website_observation"],
            },
            {
                "workflow_stage": "Shortlist Decision",
                "supplier_id": candidate["supplier_id"],
                "analyst_view": candidate["shortlist_decision"],
                "key_signal": candidate["recommendation_band"],
                "decision_note": "The handoff ends with a practical sourcing action rather than a technical audit artifact.",
                "supporting_detail": candidate["qualification_rationale"],
            },
        ]
    )


def build_scoring_logic() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "dimension": "manufacturer_probability",
                "max_points": 25,
                "logic_summary": "Rewards factory-style, machining, OEM, and production cues while penalizing trader-style ambiguity.",
                "why_it_matters": "Helps sourcing analysts separate plausible manufacturers from marketplace-only or commerce-led profiles.",
            },
            {
                "dimension": "export_maturity",
                "max_points": 20,
                "logic_summary": "Uses source-platform context plus English, quote, inquiry, and export-readiness wording.",
                "why_it_matters": "Improves first-pass judgment on whether outreach is likely to be workable for an international buyer.",
            },
            {
                "dimension": "engineering_depth",
                "max_points": 20,
                "logic_summary": "Rewards technical terms such as precision, CNC, semiconductor, cross-roller, processing, or fixture support.",
                "why_it_matters": "Keeps the shortlist grounded in technically usable suppliers, not just polished listings.",
            },
            {
                "dimension": "catalog_specialization",
                "max_points": 15,
                "logic_summary": "Rewards tighter linear-guide focus and lightly penalizes accessory-heavy or broad transmission catalogs.",
                "why_it_matters": "Protects shortlist quality by reducing attention on weak-fit or overly broad product stories.",
            },
            {
                "dimension": "website_quality",
                "max_points": 10,
                "logic_summary": "Rewards coherent direct-site structure and lightly penalizes rough, sparse, or marketplace-only evidence.",
                "why_it_matters": "Improves screenshot readiness and buyer review efficiency during analyst handoff.",
            },
            {
                "dimension": "commercial_clarity",
                "max_points": 10,
                "logic_summary": "Rewards quote pathways, buyer-facing language, and practical outreach cues rather than generic claims.",
                "why_it_matters": "Makes the workbook more operational for procurement teams deciding who to contact next.",
            },
            {
                "dimension": "total_score",
                "max_points": 100,
                "logic_summary": "Sum of the six scoring dimensions above, used with visible analyst notes and risk flags.",
                "why_it_matters": "Supports shortlist triage without pretending the score replaces human review.",
            },
        ]
    )


def build_source_evidence(supplier_master: pd.DataFrame) -> pd.DataFrame:
    return supplier_master[
        [
            "supplier_id",
            "english_name",
            "source_platform",
            "website",
            "product_focus",
            "evidence_notes",
            "website_observation",
            "sourcing_concern_summary",
            "risk_flags",
            "data_status",
        ]
    ].copy()


def build_method_notes(supplier_master: pd.DataFrame, shortlist: pd.DataFrame, workflow_example: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "section": "workbook_purpose",
                "details": "Structured sourcing analyst handoff workbook for a China linear guide supplier-intelligence portfolio.",
            },
            {
                "section": "dataset_status",
                "details": "All supplier names, URLs, and qualification notes remain fictional sample data intended for portfolio presentation only.",
            },
            {"section": "input_file", "details": str(INPUT_CSV.relative_to(PROJECT_ROOT))},
            {"section": "output_file", "details": str(OUTPUT_XLSX.relative_to(PROJECT_ROOT))},
            {"section": "record_count", "details": str(len(supplier_master))},
            {
                "section": "supplier_mix",
                "details": "Longlist intentionally includes mixed-quality manufacturer, integrator, and trader-risk profiles to show realistic sourcing ambiguity.",
            },
            {
                "section": "shortlist_rule",
                "details": "Shortlist keeps only rows marked Advance to shortlist or Advance with caution after first-pass analyst review.",
            },
            {"section": "shortlist_count", "details": str(len(shortlist))},
            {
                "section": "workflow_example_supplier",
                "details": str(workflow_example.iloc[0]["supplier_id"]),
            },
            {
                "section": "method_limitation",
                "details": "Scores remain keyword-driven demo logic based on the sample CSV columns, but the workbook now shows human-style concerns, workflow steps, and shortlist decisions in parallel.",
            },
            {
                "section": "buyer_use",
                "details": "Use this workbook to illustrate longlist review, shortlist triage, sourcing concerns, and a visible qualification workflow for procurement-facing presentation.",
            },
        ]
    )


def format_sheet(worksheet) -> None:
    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions
    worksheet.sheet_view.showGridLines = False
    worksheet.row_dimensions[1].height = 24

    for cell in worksheet[1]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.border = THIN_BORDER
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in worksheet.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = THIN_BORDER

    for column_cells in worksheet.columns:
        values = ["" if cell.value is None else str(cell.value) for cell in column_cells[:15]]
        width = min(max(len(value) for value in values) + 2, 42)
        worksheet.column_dimensions[get_column_letter(column_cells[0].column)].width = max(width, 12)

    custom_widths = SHEET_COLUMN_WIDTHS.get(worksheet.title, {})
    for column_letter, width in custom_widths.items():
        worksheet.column_dimensions[column_letter].width = width


def style_supplier_master(worksheet) -> None:
    worksheet.freeze_panes = "G2"
    decision_column = None
    for cell in worksheet[1]:
        if cell.value == "shortlist_decision":
            decision_column = cell.column
            break

    if decision_column is None:
        return

    for row in range(2, worksheet.max_row + 1):
        decision_cell = worksheet.cell(row=row, column=decision_column)
        if decision_cell.value == "Advance to shortlist":
            decision_cell.fill = STAGE_FILL
        elif decision_cell.value == "Advance with caution":
            decision_cell.fill = CAUTION_FILL
        else:
            decision_cell.fill = REJECT_FILL


def style_shortlist(worksheet) -> None:
    worksheet.freeze_panes = "A2"
    for row in range(2, worksheet.max_row + 1):
        worksheet.cell(row=row, column=1).font = Font(bold=True)


def style_workflow_example(worksheet) -> None:
    worksheet.freeze_panes = "A2"
    for row in range(2, worksheet.max_row + 1):
        worksheet.cell(row=row, column=1).fill = SUBHEADER_FILL
        worksheet.cell(row=row, column=1).font = Font(bold=True)
        worksheet.cell(row=row, column=5).fill = STAGE_FILL


def apply_sheet_specific_formatting(workbook) -> None:
    workbook["supplier_master"].sheet_properties.tabColor = "1F4E78"
    workbook["shortlist"].sheet_properties.tabColor = "70AD47"
    workbook["workflow_example"].sheet_properties.tabColor = "C55A11"
    workbook["scoring_logic"].sheet_properties.tabColor = "5B9BD5"
    workbook["source_evidence"].sheet_properties.tabColor = "7F6000"
    workbook["method_notes"].sheet_properties.tabColor = "7F7F7F"

    style_supplier_master(workbook["supplier_master"])
    style_shortlist(workbook["shortlist"])
    style_workflow_example(workbook["workflow_example"])


def export_workbook(output_path: Path | None = None) -> Path:
    raw_df = pd.read_csv(INPUT_CSV)
    supplier_master = build_supplier_master(raw_df)
    shortlist = build_shortlist(supplier_master)
    workflow_example = build_workflow_example(supplier_master)
    scoring_logic = build_scoring_logic()
    source_evidence = build_source_evidence(supplier_master)
    method_notes = build_method_notes(supplier_master, shortlist, workflow_example)

    output_xlsx = output_path or OUTPUT_XLSX
    output_xlsx.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output_xlsx, engine="openpyxl") as writer:
        supplier_master.to_excel(writer, sheet_name="supplier_master", index=False)
        shortlist.to_excel(writer, sheet_name="shortlist", index=False)
        workflow_example.to_excel(writer, sheet_name="workflow_example", index=False)
        scoring_logic.to_excel(writer, sheet_name="scoring_logic", index=False)
        source_evidence.to_excel(writer, sheet_name="source_evidence", index=False)
        method_notes.to_excel(writer, sheet_name="method_notes", index=False)

        for sheet_name in SHEET_ORDER:
            format_sheet(writer.book[sheet_name])

        apply_sheet_specific_formatting(writer.book)

    return output_xlsx


if __name__ == "__main__":
    workbook_path = export_workbook()
    print(f"Sample workbook exported to: {workbook_path}")
