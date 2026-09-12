from pathlib import Path


def main() -> None:
    Path('output').mkdir(exist_ok=True)


if __name__ == '__main__':
    main()
