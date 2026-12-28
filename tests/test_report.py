import io
import unittest

from app.report import render

SOURCE = "number,customer,total\n1, Ada <Ltd> ,19.5\n"


class Report(unittest.TestCase):
    def test_rows_are_escaped(self):
        self.assertEqual(
            render(io.StringIO(SOURCE)),
            "<table>\n<tr><td>1</td><td>Ada &lt;Ltd&gt;</td><td>19.50</td></tr>\n</table>",
        )
