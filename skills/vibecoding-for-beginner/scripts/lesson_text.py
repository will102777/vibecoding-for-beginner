"""Shared language choice for these two single-invocation command line tools."""
import argparse

# Importing the helpers must not inspect the caller's argv or change its locale.
_language = "zh-Hant"


def text(chinese: str, english: str) -> str:
    return english if _language == "en" else chinese


def parser(chinese: str, english: str) -> argparse.ArgumentParser:
    """Read the language before rendering --help; validate all arguments later."""
    global _language
    common = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    common.add_argument("--lang", choices=("zh-Hant", "en"), default="zh-Hant",
                        help="語言 / Language (default: zh-Hant)")
    _language = common.parse_known_args()[0].lang
    return argparse.ArgumentParser(
        description=text(chinese, english), parents=[common], allow_abbrev=False,
    )
