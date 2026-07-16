"""Extract every code listing from the LaTeX course into browsable files.

The generated files intentionally preserve the snippets as printed in the book.
Some listings are fragments that depend on nearby listings; see listings/INDEX.md.
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Listing:
    number: int
    line: int
    part: str
    chapter: str
    section: str
    content: str


CATEGORIES = (
    (1, 21, "01_python_fundamentals", "Python 基础与接口设计"),
    (22, 41, "02_algorithms", "Hot100 风格算法"),
    (42, 55, "03_numpy_pytorch", "NumPy 与 PyTorch"),
    (56, 68, "04_research_project", "科研项目工程化"),
    (69, 78, "05_engineering_practice", "调试、测试与性能"),
    (79, 86, "06_llm_research", "LLM 科研实战"),
    (87, 87, "07_appendix", "附录"),
)

FALLBACK_SLUGS = {
    2: "list_aliasing",
    4: "comprehensions",
    6: "enumerate_and_zip",
    9: "keyword_only_arguments",
    42: "numpy_shapes_and_broadcasting",
    43: "numpy_vectorization",
    44: "numpy_views_and_copies",
    47: "numpy_random_generator",
    48: "torch_tensor_device",
    49: "torch_autograd_and_detach",
    50: "torch_shape_assertions",
    57: "pyproject",
    59: "baseline_config",
}


def parse_listings(source: Path) -> list[Listing]:
    text = source.read_text(encoding="utf-8")
    part = chapter = section = ""
    inside = False
    start_line = 0
    buffer: list[str] = []
    listings: list[Listing] = []

    for line_number, line in enumerate(text.splitlines(), start=1):
        for command, target in (
            ("part", "part"),
            ("chapter", "chapter"),
            ("section", "section"),
        ):
            match = re.match(rf"\\{command}\{{(.+)\}}", line)
            if match:
                if target == "part":
                    part = match.group(1)
                elif target == "chapter":
                    chapter = match.group(1)
                else:
                    section = match.group(1)

        if line == r"\begin{pycode}":
            inside = True
            start_line = line_number
            buffer = []
        elif line == r"\end{pycode}" and inside:
            listings.append(
                Listing(
                    number=len(listings) + 1,
                    line=start_line,
                    part=part,
                    chapter=chapter,
                    section=section,
                    content="\n".join(buffer).rstrip() + "\n",
                )
            )
            inside = False
        elif inside:
            buffer.append(line)

    if inside:
        raise ValueError(f"Unclosed pycode block beginning at line {start_line}")
    return listings


def category_for(number: int) -> tuple[str, str]:
    for first, last, directory, title in CATEGORIES:
        if first <= number <= last:
            return directory, title
    raise ValueError(f"No category for listing {number}")


def slug_for(listing: Listing) -> str:
    if listing.number in FALLBACK_SLUGS:
        return FALLBACK_SLUGS[listing.number]

    symbols = re.findall(
        r"^(?:async\s+)?(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)",
        listing.content,
        flags=re.MULTILINE,
    )
    if symbols:
        return "_".join(symbols[:2])
    return f"listing_{listing.number:03d}"


def extension_for(number: int) -> str:
    if number == 57:
        return ".toml"
    if number == 59:
        return ".jsonc"
    return ".py"


def render_index(listings: list[Listing], source_name: str) -> str:
    lines = [
        "# 课程代码块索引",
        "",
        f"本目录由 `tools/extract_listings.py` 从 `{source_name}` 自动生成。",
        "共收录 **87/87** 个 `pycode` 代码块，编号与讲义出现顺序一致。",
        "",
        "> 这些文件忠实保留书中的教学片段；部分片段依赖同章前文，完整可运行练习请看 `exercises/`。",
        "",
    ]
    current_category = ""
    for listing in listings:
        directory, title = category_for(listing.number)
        if directory != current_category:
            lines.extend((f"## {title}", ""))
            current_category = directory
        filename = f"{listing.number:03d}_{slug_for(listing)}{extension_for(listing.number)}"
        section = listing.section.replace(r"\_", "_")
        chapter = listing.chapter.replace(r"\_", "_")
        lines.append(
            f"- [`{listing.number:03d}` {chapter} / {section}]"
            f"({directory}/{filename}) — LaTeX 第 {listing.line} 行"
        )
    lines.append("")
    return "\n".join(lines)


def extract(source: Path, output: Path) -> None:
    listings = parse_listings(source)
    if len(listings) != 87:
        raise ValueError(f"Expected 87 code blocks, found {len(listings)}")

    output.mkdir(parents=True, exist_ok=True)
    for listing in listings:
        directory, _ = category_for(listing.number)
        target_directory = output / directory
        target_directory.mkdir(parents=True, exist_ok=True)
        filename = f"{listing.number:03d}_{slug_for(listing)}{extension_for(listing.number)}"
        target = target_directory / filename

        if target.suffix == ".jsonc":
            rendered = listing.content
        else:
            prefix = "#"
            rendered = (
                f"{prefix} Source: {source.name}, listing {listing.number:03d}, line {listing.line}\n"
                f"{prefix} Chapter: {listing.chapter}\n"
                f"{prefix} Section: {listing.section}\n\n"
                f"{listing.content}"
            )
        target.write_text(rendered, encoding="utf-8", newline="\n")

    (output / "INDEX.md").write_text(
        render_index(listings, source.name), encoding="utf-8", newline="\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Path to the LaTeX course")
    parser.add_argument("output", type=Path, help="Directory for extracted listings")
    args = parser.parse_args()
    extract(args.source, args.output)


if __name__ == "__main__":
    main()
