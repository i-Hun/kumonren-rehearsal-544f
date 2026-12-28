import csv

from markupsafe import Markup

ROW = Markup("<tr><td>{}</td><td>{}</td><td>{}</td></tr>")


def cell(value):
    return str(value).strip()


def render(source):
    rows = [
        ROW.format(cell(row["number"]), cell(row["customer"]), "%.2f" % float(row["total"]))
        for row in csv.DictReader(source)
    ]
    return "\n".join(["<table>", *rows, "</table>"])
