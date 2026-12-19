"""A tiny, deliberately limited language for DAVID PRIME.

Supported statements:
    remember("text")
    say("text")

This is a safe parser for two commands, not Python eval/exec.
"""
import ast


def execute(source: str, assistant) -> str:
    try:
        node = ast.parse(source.strip(), mode="eval").body
    except SyntaxError as exc:
        raise SyntaxError("Expected remember(\"text\") or say(\"text\").") from exc

    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
        raise ValueError("Only remember(...) and say(...) are supported.")
    if len(node.args) != 1 or node.keywords:
        raise ValueError("Provide exactly one text argument.")
    if not isinstance(node.args[0], ast.Constant) or not isinstance(node.args[0].value, str):
        raise ValueError("The argument must be a quoted string.")

    value = node.args[0].value
    if node.func.id == "remember":
        return assistant.remember(value)
    if node.func.id == "say":
        return value
    raise ValueError(f"Unknown DAVID command: {node.func.id}")
