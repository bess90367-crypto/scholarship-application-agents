import unittest

from scholarship.template_policy import (
    CANONICAL_EXCEL_TEMPLATE,
    select_excel_template,
)


class TemplatePolicyTests(unittest.TestCase):
    def test_corrected_excel_supersedes_obsolete_version(self):
        files = [
            "範本_舊版.xlsx",
            CANONICAL_EXCEL_TEMPLATE,
            "範本_申請名單.docx",
        ]
        self.assertEqual(select_excel_template(files), CANONICAL_EXCEL_TEMPLATE)

    def test_missing_corrected_excel_blocks_output(self):
        with self.assertRaises(ValueError):
            select_excel_template(["範本_舊版.xlsx", "範本_申請名單.docx"])

    def test_duplicate_corrected_excel_blocks_ambiguity(self):
        with self.assertRaises(ValueError):
            select_excel_template([CANONICAL_EXCEL_TEMPLATE, CANONICAL_EXCEL_TEMPLATE])


if __name__ == "__main__":
    unittest.main()
