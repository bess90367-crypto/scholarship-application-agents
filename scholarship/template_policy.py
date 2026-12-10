"""Template selection policy for the scholarship workflow.

Private Drive URLs/IDs are intentionally not stored here.
"""

CANONICAL_EXCEL_TEMPLATE = "更正範本_1141105已填入資料-NEW!!獎學金平均計算模板1141104-2 - 複製.xlsx"


def select_excel_template(file_names):
    """Select the user-designated corrected Excel template.

    The corrected file supersedes older same-series Excel templates.
    """
    names = [str(name) for name in file_names]
    matches = [name for name in names if name == CANONICAL_EXCEL_TEMPLATE]
    if len(matches) != 1:
        raise ValueError("canonical corrected Excel template must exist exactly once")
    return matches[0]
