#!/usr/bin/env python3
"""Entry for make.fun bounty: The Long Roast

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "I've been roasting you for so long, the smoke alarm went off. Even the fire department is tired of this."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
