"""Safe parser for the small DAVID PRIME command language.

Examples:
    remember("text")
    search("word")
    edit(1, "replacement text")
    forget(1)
    recall()
    say("hello")

This module parses a strict allow-list. It never evaluates Python code.
"""
import ast


def execute(source: str, assistant) -> str:
    try:
        node = ast.parse(source.strip(), mode="eval").body
    except SyntaxError as exc:
        raise SyntaxError("Invalid DAVID language statement.") from exc

    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
        raise ValueError("A DAVID command must be a function call.")

    name = node.func.id
    allowed = {"remember", "search", "edit", "forget", "recall", "say"}
    if name not in allowed:
        raise ValueError(f"Unknown DAVID command: {name}")
    if node.keywords:
        raise ValueError("Named arguments are not supported.")

    try:
        args = [ast.literal_eval(arg) for arg in node.args]
    except (ValueError, TypeError) as exc:
        raise ValueError("Arguments must be plain text or numbers.") from exc

    if name in {"remember", "search", "say"}:
        if len(args) != 1 or not isinstance(args[0], str):
            raise ValueError(f'{name} expects exactly one quoted text argument.')
    elif name in {"forget"}:
        if len(args) != 1 or type(args[0]) is not int:
            raise ValueError("forget expects one numeric memory ID.")
    elif name == "edit":
        if len(args) != 2 or type(args[0]) is not int or not isinstance(args[1], str):
            raise ValueError('edit expects an ID and quoted text: edit(1, "new text")')
    elif name == "recall" and args:
        raise ValueError("recall takes no arguments.")

    if name == "say":
        return args[0]
    return getattr(assistant, name)(*args)
