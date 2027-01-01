#!/usr/bin/env python3
"""Decode extracted ArmorCreation GDScript token buffers (*.gddec.bin).

Usage:
    python Tools/DecodeGameScripts.py <input_dir_or_file> <output_dir_or_file>

Directory mode converts `path.gddec.bin` into `path.gd.txt` using the same
relative layout. The output is token-level pseudo source for searching field
names and constants; it is not guaranteed to be compilable GDScript.
"""

from __future__ import annotations

import struct
import sys
from pathlib import Path

TOKEN_NAMES = """EMPTY ANNOTATION IDENTIFIER LITERAL LESS LESS_EQUAL GREATER GREATER_EQUAL EQUAL_EQUAL BANG_EQUAL
AND OR NOT AMPERSAND_AMPERSAND PIPE_PIPE BANG AMPERSAND PIPE TILDE CARET LESS_LESS GREATER_GREATER
PLUS MINUS STAR STAR_STAR SLASH PERCENT EQUAL PLUS_EQUAL MINUS_EQUAL STAR_EQUAL STAR_STAR_EQUAL SLASH_EQUAL
PERCENT_EQUAL LESS_LESS_EQUAL GREATER_GREATER_EQUAL AMPERSAND_EQUAL PIPE_EQUAL CARET_EQUAL
IF ELIF ELSE FOR WHILE BREAK CONTINUE PASS RETURN MATCH WHEN
AS ASSERT AWAIT BREAKPOINT CLASS CLASS_NAME TK_CONST ENUM EXTENDS FUNC TK_IN IS NAMESPACE PRELOAD SELF
SIGNAL STATIC SUPER TRAIT VAR TK_VOID YIELD
BRACKET_OPEN BRACKET_CLOSE BRACE_OPEN BRACE_CLOSE PARENTHESIS_OPEN PARENTHESIS_CLOSE COMMA SEMICOLON PERIOD
PERIOD_PERIOD PERIOD_PERIOD_PERIOD COLON DOLLAR FORWARD_ARROW UNDERSCORE
NEWLINE INDENT DEDENT CONST_PI CONST_TAU CONST_INF CONST_NAN VCS_CONFLICT_MARKER BACKTICK QUESTION_MARK ERROR TK_EOF""".split()
TOKEN_BY_ID = {index: name for index, name in enumerate(TOKEN_NAMES)}

TEXT_TOKENS = {
    "LESS": "<",
    "LESS_EQUAL": "<=",
    "GREATER": ">",
    "GREATER_EQUAL": ">=",
    "EQUAL_EQUAL": "==",
    "BANG_EQUAL": "!=",
    "AND": "and",
    "OR": "or",
    "NOT": "not",
    "AMPERSAND_AMPERSAND": "&&",
    "PIPE_PIPE": "||",
    "BANG": "!",
    "AMPERSAND": "&",
    "PIPE": "|",
    "TILDE": "~",
    "CARET": "^",
    "LESS_LESS": "<<",
    "GREATER_GREATER": ">>",
    "PLUS": "+",
    "MINUS": "-",
    "STAR": "*",
    "STAR_STAR": "**",
    "SLASH": "/",
    "PERCENT": "%",
    "EQUAL": "=",
    "PLUS_EQUAL": "+=",
    "MINUS_EQUAL": "-=",
    "STAR_EQUAL": "*=",
    "STAR_STAR_EQUAL": "**=",
    "SLASH_EQUAL": "/=",
    "PERCENT_EQUAL": "%=",
    "LESS_LESS_EQUAL": "<<=",
    "GREATER_GREATER_EQUAL": ">>=",
    "AMPERSAND_EQUAL": "&=",
    "PIPE_EQUAL": "|=",
    "CARET_EQUAL": "^=",
    "IF": "if",
    "ELIF": "elif",
    "ELSE": "else",
    "FOR": "for",
    "WHILE": "while",
    "BREAK": "break",
    "CONTINUE": "continue",
    "PASS": "pass",
    "RETURN": "return",
    "MATCH": "match",
    "WHEN": "when",
    "AS": "as",
    "ASSERT": "assert",
    "AWAIT": "await",
    "BREAKPOINT": "breakpoint",
    "CLASS": "class",
    "CLASS_NAME": "class_name",
    "TK_CONST": "const",
    "ENUM": "enum",
    "EXTENDS": "extends",
    "FUNC": "func",
    "TK_IN": "in",
    "IS": "is",
    "NAMESPACE": "namespace",
    "PRELOAD": "preload",
    "SELF": "self",
    "SIGNAL": "signal",
    "STATIC": "static",
    "SUPER": "super",
    "TRAIT": "trait",
    "VAR": "var",
    "TK_VOID": "void",
    "YIELD": "yield",
    "BRACKET_OPEN": "[",
    "BRACKET_CLOSE": "]",
    "BRACE_OPEN": "{",
    "BRACE_CLOSE": "}",
    "PARENTHESIS_OPEN": "(",
    "PARENTHESIS_CLOSE": ")",
    "COMMA": ",",
    "SEMICOLON": ";",
    "PERIOD": ".",
    "PERIOD_PERIOD": "..",
    "PERIOD_PERIOD_PERIOD": "...",
    "COLON": ":",
    "DOLLAR": "$",
    "FORWARD_ARROW": "->",
    "UNDERSCORE": "_",
    "CONST_PI": "PI",
    "CONST_TAU": "TAU",
    "CONST_INF": "INF",
    "CONST_NAN": "NAN",
    "QUESTION_MARK": "?",
    "BACKTICK": "`",
}


class Reader:
    def __init__(self, data: bytes, pos: int = 0) -> None:
        self.data = data
        self.pos = pos

    def u32(self) -> int:
        value = struct.unpack_from("<I", self.data, self.pos)[0]
        self.pos += 4
        return value

    def i32(self) -> int:
        value = struct.unpack_from("<i", self.data, self.pos)[0]
        self.pos += 4
        return value

    def u64(self) -> int:
        value = struct.unpack_from("<Q", self.data, self.pos)[0]
        self.pos += 8
        return value

    def f32(self) -> float:
        value = struct.unpack_from("<f", self.data, self.pos)[0]
        self.pos += 4
        return value

    def f64(self) -> float:
        value = struct.unpack_from("<d", self.data, self.pos)[0]
        self.pos += 8
        return value

    def raw(self, size: int) -> bytes:
        value = self.data[self.pos : self.pos + size]
        self.pos += size
        return value


def decode_variant(reader: Reader):
    header = reader.u32()
    variant_type = header & 0xFFFF
    big = header >> 16
    if variant_type == 0:
        return None
    if variant_type == 1:
        return bool(reader.u32())
    if variant_type == 2:
        return reader.u64() if big else reader.i32()
    if variant_type == 3:
        return reader.f64() if big else reader.f32()
    if variant_type == 4:
        size = reader.u32()
        raw = reader.raw(size)
        reader.pos = (reader.pos + 3) & ~3
        return raw.decode("utf-8", "replace")
    if variant_type == 21:
        size = reader.u32()
        raw = reader.raw(size)
        reader.pos = (reader.pos + 3) & ~3
        return "&" + raw.decode("utf-8", "replace")
    if variant_type in (28, 32):
        count = reader.u32()
        return [decode_variant(reader) for _ in range(count)]
    if variant_type == 27:
        count = reader.u32()
        result = {}
        for _ in range(count):
            key = decode_variant(reader)
            value = decode_variant(reader)
            result[repr(key)] = value
        return result
    if variant_type == 29:
        size = reader.u32()
        raw = reader.raw(size)
        reader.pos = (reader.pos + 3) & ~3
        return list(raw)
    if variant_type == 30:
        count = reader.u32()
        values = list(struct.unpack_from(f"<{count}i", reader.data, reader.pos))
        reader.pos += 4 * count
        return values
    if variant_type == 31:
        count = reader.u32()
        values = list(struct.unpack_from(f"<{count}f", reader.data, reader.pos))
        reader.pos += 4 * count
        return values
    if variant_type == 36:
        count = reader.u32()
        values = list(struct.unpack_from(f"<{count}q", reader.data, reader.pos))
        reader.pos += 8 * count
        return values
    if variant_type == 37:
        count = reader.u32()
        values = list(struct.unpack_from(f"<{count}d", reader.data, reader.pos))
        reader.pos += 8 * count
        return values
    raise ValueError(f"unsupported variant type {variant_type} big={big} at {reader.pos - 4:#x}")


def parse(path: Path) -> dict:
    reader = Reader(path.read_bytes())
    identifier_count = reader.u32()
    constant_count = reader.u32()
    line_count = reader.u32()
    token_count = reader.u32()

    identifiers = []
    for _ in range(identifier_count):
        length = reader.u32()
        raw = bytes(byte ^ 0xB6 for byte in reader.raw(length * 4))
        identifiers.append(raw.decode("utf-32-le", "replace"))

    constants = [decode_variant(reader) for _ in range(constant_count)]

    lines = {}
    for _ in range(line_count):
        index, line = reader.u32(), reader.u32()
        lines[index] = line
    columns = {}
    for _ in range(line_count):
        index, column = reader.u32(), reader.u32()
        columns[index] = column

    tokens = []
    data = reader.data
    for index in range(token_count):
        first = data[reader.pos]
        if first & 0x80:
            value = reader.u32()
            token_type = value & 0x7F
            arg = value >> 8
        else:
            token_type = data[reader.pos]
            reader.pos += 1
            arg = None
        line = reader.u32()
        tokens.append((token_type, arg, line, lines.get(index), columns.get(index)))

    return {
        "identifiers": identifiers,
        "constants": constants,
        "tokens": tokens,
    }


def render_source(parsed: dict) -> str:
    identifiers = parsed["identifiers"]
    constants = parsed["constants"]
    output_lines: list[str] = []
    current: list[str] = []
    indent = ""

    def flush() -> None:
        nonlocal current
        if current:
            output_lines.append(indent + " ".join(current))
            current = []

    for token_type, arg, line, source_line, column in parsed["tokens"]:
        name = TOKEN_BY_ID.get(token_type, f"?{token_type}")
        if name == "TK_EOF":
            break
        if source_line is not None and name != "NEWLINE":
            flush()
            indent = " " * max(0, (column or 1) - 1)
        if name == "NEWLINE":
            flush()
            continue
        if name in ("INDENT", "DEDENT"):
            continue
        if name in ("IDENTIFIER", "ANNOTATION"):
            text = identifiers[arg] if arg is not None and arg < len(identifiers) else f"<id{arg}>"
            if name == "ANNOTATION":
                text = "@" + text
        elif name == "LITERAL":
            value = constants[arg] if arg is not None and arg < len(constants) else f"<c{arg}>"
            if isinstance(value, str):
                escaped = value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
                text = f'"{escaped}"'
            else:
                text = repr(value)
        elif name in TEXT_TOKENS:
            text = TEXT_TOKENS[name]
        else:
            text = f"<{name}>"
        current.append(text)

    flush()
    return "\n".join(output_lines) + "\n"


def output_name(path: Path) -> str:
    name = path.name
    if name.endswith(".gddec.bin"):
        return name[: -len(".gddec.bin")] + ".gd.txt"
    return name + ".gd.txt"


def decode_file(source: Path, target: Path) -> None:
    text = render_source(parse(source))
    header = (
        f"# pseudo source decoded from {source.name}\n"
        "# token-level output for searching fields/constants only; not guaranteed to compile\n\n"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(header + text, encoding="utf-8", newline="\n")


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 2:
        print("usage: python Tools/DecodeGameScripts.py <input_dir_or_file> <output_dir_or_file>")
        return 2
    source = Path(args[0])
    output = Path(args[1])
    if not source.exists():
        print(f"input not found: {source}", file=sys.stderr)
        return 2

    done = failed = 0
    if source.is_dir():
        output.mkdir(parents=True, exist_ok=True)
        for item in sorted(source.rglob("*.gddec.bin")):
            rel = item.relative_to(source)
            target = output / rel.parent / output_name(rel)
            try:
                decode_file(item, target)
                done += 1
            except Exception as exc:  # noqa: BLE001 - continue other scripts
                failed += 1
                print(f"failed: {item}: {exc}", file=sys.stderr)
    else:
        target = output / output_name(source) if output.is_dir() or not output.suffix else output
        try:
            decode_file(source, target)
            done = 1
        except Exception as exc:  # noqa: BLE001 - report single file failure
            print(f"failed: {source}: {exc}", file=sys.stderr)
            return 1

    print(f"decoded {done} script(s), failed {failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
