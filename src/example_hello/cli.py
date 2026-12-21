import argparse

from rich.console import Console

from example_hello import greet


def main() -> None:
    parser = argparse.ArgumentParser(description="Say hello")
    parser.add_argument("name")
    args = parser.parse_args()
    Console().print(greet(args.name), style="bold green", markup=False)
