import sys

from app.report import render


def main():
    with open(sys.argv[1], newline="") as source:
        print(render(source))
