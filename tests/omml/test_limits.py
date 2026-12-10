import unittest
from xml.etree.ElementTree import fromstring

from docxlatex.parser import OMMLParser

MATH_NS = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'


def run(text):
    return f"<m:r><m:t>{text}</m:t></m:r>"


def to_latex(body):
    return OMMLParser().parse(fromstring(f"<m:oMath {MATH_NS}>{body}</m:oMath>"))


class TestLimits(unittest.TestCase):
    def test_lower_limit_outside_a_function(self):
        body = (
            f"<m:limLow><m:e>{run('lim')}</m:e><m:lim>{run('n→∞')}</m:lim></m:limLow>"
            + run("a")
        )
        self.assertEqual(to_latex(body), "\\lim\\limits_{n→\\infty }a")

    def test_label_under_a_brace(self):
        body = (
            f"<m:limLow><m:e><m:groupChr><m:e>{run('a+b')}</m:e></m:groupChr></m:e>"
            f"<m:lim>{run('k')}</m:lim></m:limLow>"
        )
        self.assertEqual(to_latex(body), "\\underset{k}{\\underbrace{a+b}}")

    def test_label_over_a_base(self):
        body = f"<m:limUpp><m:e>{run('x')}</m:e><m:lim>{run('n')}</m:lim></m:limUpp>"
        self.assertEqual(to_latex(body), "\\overset{n}{x}")


if __name__ == "__main__":
    unittest.main()
