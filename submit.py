"""백준에서 정답을 확인한 Java 풀이 한 건을 기록하고 푸시한다."""

import argparse
import html
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from new_problem import PROJECT

README = PROJECT / "README.md"
START = "<!-- BOJ:START -->"
END = "<!-- BOJ:END -->"
BASE = "https://acmicpc.net/problem/"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=PROJECT, text=True).strip()


def fetch_title(number):
    try:
        page = subprocess.check_output(
            ["curl", "-fsSL", "--proto", "=https", "--max-time", "10", BASE + number],
            encoding="utf-8",
        )
        match = re.search(rf"<title>\s*{number}번\s*:\s*(.*?)</title>", page, re.I | re.S)
        if match:
            return html.unescape(match[1])
    except (OSError, subprocess.CalledProcessError, UnicodeError):
        pass
    raise ValueError('제목 조회 실패. --title "문제명"을 추가해 다시 실행하세요.')


def cell(text):
    # 제목 속 괄호와 세로줄 등이 마크다운 링크나 표를 깨지 않게 한다.
    return re.sub(r"[\[\]|*_`\\~]", lambda m: f"&#{ord(m[0])};", html.escape(text))


def update_index(number, title, tag):
    original = README.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("README의 BOJ 목록 구분선을 확인하세요.")
    before, rest = original.split(START)
    section, after = rest.split(END)
    rows = {}
    _, separator, table = section.strip().partition("| ---: | --- | --- | :---: |")
    if not separator:
        raise ValueError("README의 풀이 목록 표를 확인하세요.")
    for line in table.strip().splitlines():
        key, name, label, _ = line.strip("|").split(" | ")
        key = key.strip()
        if not key.isdecimal() or key in rows:
            raise ValueError("README의 문제 번호를 확인하세요.")
        rows[key] = (html.unescape(name[1:name.rindex("](")]), html.unescape(label))

    previous, category = rows.get(number, (None, "—"))
    title = " ".join((title or previous or fetch_title(number)).split())
    category = " ".join((tag or category).split())
    if not title or not category:
        raise ValueError("문제명과 분류에 공백만 입력할 수 없습니다.")
    rows[number] = (title, category)
    lines = [
        f"## 풀이 목록 · {len(rows)}문제", "",
        "| 번호 | 문제 | 분류 | 풀이 |", "| ---: | --- | --- | :---: |",
    ]
    for key in sorted(rows, key=int):
        name, label = rows[key]
        lines.append(
            f"| {key} | [{cell(name)}]({BASE}{key}) | {cell(label)} | "
            f"[Java](src/{key}/Main.java) |"
        )
    updated = before + START + "\n" + "\n".join(lines) + "\n" + END + after
    return title, updated


def submit(args):
    number = args.number
    relative = f"src/{number}/Main.java"
    source = PROJECT / relative
    if not source.is_file() or source.resolve() != source or README.is_symlink():
        raise ValueError(f"{relative} 파일과 README 경로를 확인하세요.")
    code = source.read_text(encoding="utf-8")
    body = re.sub(r"//[^\n]*|/\*.*?\*/", "", code, flags=re.S)
    if not re.search(r"\bvoid\s+main\s*\([^)]*\)[^{]*\{\s*[^}\s]", body):
        raise ValueError("풀이를 먼저 작성하세요.")
    if git("branch", "--show-current") != "main":
        raise ValueError("main 브랜치에서 실행하세요.")
    if git("status", "--porcelain", "--", "README.md") or git("diff", "--cached", "--name-only"):
        raise ValueError("README 수정 사항이나 스테이징된 파일을 먼저 확인하세요.")
    if not args.dry_run and git("rev-parse", "HEAD") != git("rev-parse", "origin/main"):
        raise ValueError("로컬과 origin/main의 커밋이 다릅니다. git status를 확인하세요.")

    with TemporaryDirectory() as output:
        subprocess.run(["javac", "--release", "17", "-proc:none", "-encoding", "UTF-8", "-d", output, source],
                       cwd=PROJECT, check=True)
        if not (Path(output) / "Main.class").is_file():
            raise ValueError("Main 클래스를 확인하세요.")

    title, updated = update_index(number, args.title, args.tag)
    if updated == README.read_text(encoding="utf-8") and not git("status", "--porcelain", "--", relative):
        print("이미 기록된 풀이입니다. 변경 사항이 없습니다.")
        return
    message = f"[BOJ] {number} - {title}"
    if args.dry_run:
        print(message, relative, "README.md", sep="\n")
        print(next(line for line in updated.splitlines() if line.startswith(f"| {number} |")))
        return

    README.write_text(updated, encoding="utf-8")
    git("add", "--", relative, "README.md")
    print(git("commit", "--only", "-m", message, "--", relative, "README.md"), flush=True)
    try:
        subprocess.run(["git", "push", "origin", "main"], cwd=PROJECT, check=True)
    except subprocess.CalledProcessError:
        raise ValueError("커밋은 저장됐습니다. 연결 상태를 확인한 뒤 git push origin main을 실행하세요.")
    print(f"{number}번 풀이 업로드 완료")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", help="백준 문제 번호")
    parser.add_argument("--title", help="직접 지정할 문제명")
    parser.add_argument("--tag", help="알고리즘 분류")
    parser.add_argument("--dry-run", action="store_true", help="커밋과 푸시 없이 미리 보기")
    args = parser.parse_args()
    if not re.fullmatch(r"[1-9][0-9]*", args.number):
        parser.error("문제 번호는 양의 정수로 입력하세요.")
    try:
        submit(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"업로드 중단 — {error}")
