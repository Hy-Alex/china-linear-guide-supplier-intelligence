import tempfile
import unittest
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

from src import export_sample_workbook as workbook_export


class ExportSampleWorkbookTests(unittest.TestCase):
    def test_export_creates_workflow_friendly_workbook(self) -> None:
        raw_df = pd.read_csv(workbook_export.INPUT_CSV)
        self.assertGreaterEqual(len(raw_df), 40)
        self.assertLessEqual(len(raw_df), 60)

        with tempfile.TemporaryDirectory() as tmp_dir:
            output_path = Path(tmp_dir) / "sample.xlsx"
            workbook_export.export_workbook(output_path=output_path)

            wb = load_workbook(output_path)
            self.assertEqual(
                wb.sheetnames,
                [
                    "supplier_master",
                    "shortlist",
                    "workflow_example",
                    "scoring_logic",
                    "source_evidence",
                    "method_notes",
                ],
            )

            supplier_master = wb["supplier_master"]
            headers = [cell.value for cell in supplier_master[1]]
            for expected_header in [
                "normalized_supplier_type",
                "qualification_signal_summary",
                "sourcing_concern_summary",
                "shortlist_decision",
            ]:
                self.assertIn(expected_header, headers)

            workflow_example = wb["workflow_example"]
            workflow_headers = [cell.value for cell in workflow_example[1]]
            self.assertEqual(
                workflow_headers[:5],
                [
                    "workflow_stage",
                    "supplier_id",
                    "analyst_view",
                    "key_signal",
                    "decision_note",
                ],
            )
            self.assertGreaterEqual(workflow_example.max_row, 6)
            self.assertEqual(workflow_example.freeze_panes, "A2")

            shortlist = wb["shortlist"]
            self.assertGreater(shortlist.max_row, 3)
            self.assertLess(shortlist.max_row, supplier_master.max_row)


if __name__ == "__main__":
    unittest.main()
