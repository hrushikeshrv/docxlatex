import unittest
from xml.etree.ElementTree import fromstring

from docxlatex.parser import OMMLParser

MATH_NS = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'


def function(*names):
    runs = "".join(f"<m:r><m:t>{name}</m:t></m:r>" for name in names)
    fname = f"<m:fName>{runs}</m:fName>" if names else ""
    xml = (
        f"<m:oMath {MATH_NS}><m:func>{fname}"
        "<m:e><m:r><m:t>x</m:t></m:r></m:e></m:func></m:oMath>"
    )
    return OMMLParser().parse(fromstring(xml))


class TestFunctionNames(unittest.TestCase):
    def test_name_split_over_runs(self):
        self.assertEqual(function("c", "os"), "\\cos_{}^{}{x}")
        self.assertEqual(function("l", "im"), "\\lim\\limits_{}^{}{x}")

    def test_whitespace_only_run(self):
        self.assertEqual(function("cos", " "), "\\cos_{}^{}{x}")

    def test_missing_name_is_not_replaced_by_sin(self):
        self.assertEqual(function(), "{}^{}_{}{x}")


if __name__ == "__main__":
    unittest.main()
