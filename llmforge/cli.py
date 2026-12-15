# LLMForge CLI - Command Line Interface

import importlib
import sys

SUBCOMMANDS = (
    "benchmark",
    "cache_prompt",
    "chat",
    "convert",
    "evaluate",
    "fuse",
    "generate",
    "lora",
    "manage",
    "perplexity",
    "awq",
    "dwq",
    "dynamic_quant",
    "gptq",
    "server",
    "upload",
    "share",
)

_SUBPACKAGES = {
    "awq": "quant",
    "dwq": "quant",
    "dynamic_quant": "quant",
    "gptq": "quant",
}

_USAGE = """usage: llmforge <subcommand> [options]

Supported subcommands:
  {subcommands}

For help on an individual subcommand, pass --help to it.
For example: llmforge generate --help
"""


def _print_usage(stream=None):
    print(_USAGE.format(subcommands=", ".join(SUBCOMMANDS)), file=stream or sys.stdout)


def main(argv=None):
    """Entry point for the ``llmforge`` console script.

    Returns an exit code instead of raising for usage errors, so
    ``llmforge``, ``llmforge --help`` and ``llmforge --version`` behave
    like a normal CLI even without the heavy runtime deps installed.
    """
    argv = list(sys.argv[1:] if argv is None else argv)

    if not argv:
        _print_usage(sys.stderr)
        return 2

    subcommand, rest = argv[0], argv[1:]

    if subcommand in ("-h", "--help", "help"):
        _print_usage()
        return 0
    if subcommand in ("-V", "--version", "version"):
        from ._version import __version__

        print(__version__)
        return 0
    if subcommand not in SUBCOMMANDS:
        print(f"llmforge: unknown subcommand {subcommand!r}\n", file=sys.stderr)
        _print_usage(sys.stderr)
        return 2

    module_name = subcommand
    if subpackage := _SUBPACKAGES.get(subcommand):
        module_name = f"{subpackage}.{subcommand}"
    submodule = importlib.import_module(f"llmforge.{module_name}")

    # Subcommand modules parse sys.argv themselves (argparse), so present
    # them the argv they expect: ["llmforge.<subcommand>", *rest].
    old_argv = sys.argv
    sys.argv = [f"llmforge.{subcommand}", *rest]
    try:
        result = submodule.main()
    finally:
        sys.argv = old_argv
    return result if isinstance(result, int) else 0


if __name__ == "__main__":
    sys.exit(main())
