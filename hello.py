#!/usr/bin/env python3
"""hello.py — prints a friendly greeting"""


def main():
name = input("What's your name? ").strip() or "World"
print(f"Hello, {name}! Welcome to my GitHub profile.")


if __name__ == '__main__':
main()
