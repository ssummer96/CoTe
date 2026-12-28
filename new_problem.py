import argparse
import fcntl
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
import xml.etree.ElementTree as ET


PROJECT = Path(__file__).resolve().parent
MODULE = """<?xml version="1.0" encoding="UTF-8"?>
<module type="JAVA_MODULE" version="4">
  <component name="NewModuleRootManager" inherit-compiler-output="true">
    <exclude-output />
    <content url="file://$MODULE_DIR$">
      <sourceFolder url="file://$MODULE_DIR$" isTestSource="false" />
    </content>
    <orderEntry type="inheritedJdk" />
    <orderEntry type="sourceFolder" forTests="false" />
  </component>
</module>
"""
MAIN = """public class Main {
    public static void main(String[] args) throws Exception {
        // 풀이를 작성하세요.
    }
}
"""


def register(number):
    registry = PROJECT / ".idea" / "modules.xml"
    if registry.exists():
        tree = ET.parse(registry)
    else:
        root = ET.Element("project", version="4")
        manager = ET.SubElement(root, "component", name="ProjectModuleManager")
        ET.SubElement(manager, "modules")
        tree = ET.ElementTree(root)
    modules = tree.find("./component[@name='ProjectModuleManager']/modules")
    if modules is None:
        raise ValueError("IntelliJ 모듈 목록을 찾을 수 없습니다.")

    source_root = PROJECT / "src"
    directory = source_root / number
    directory.mkdir(parents=True, exist_ok=True)
    main_source = f"// https://acmicpc.net/problem/{number}\n{MAIN}"
    source = directory / "Main.java"
    if not source.exists():
        source.write_text(main_source, encoding="utf-8")

    # 새로 복제한 프로젝트에서도 기존 풀이를 각각 독립된 모듈로 실행한다.
    registered = {entry.get("filepath") for entry in modules.findall("module")}
    changed = False
    for source in sorted(source_root.glob("*/Main.java")):
        folder = source.parent
        if not re.fullmatch(r"[1-9][0-9]*", folder.name):
            continue
        module_file = folder / f"BOJ{folder.name}.iml"
        if not module_file.exists():
            module_file.write_text(MODULE, encoding="utf-8")
        location = f"$PROJECT_DIR$/{module_file.relative_to(PROJECT)}"
        if location not in registered:
            ET.SubElement(modules, "module", fileurl=f"file://{location}", filepath=location)
            changed = True
    if not changed:
        return
    ET.indent(tree, space="  ")
    with NamedTemporaryFile(dir=registry.parent, delete=False) as temp:
        tree.write(temp, encoding="UTF-8", xml_declaration=True)
        temp.write(b"\n")
    os.replace(temp.name, registry)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="백준 문제 폴더와 IntelliJ 모듈을 준비합니다.")
    parser.add_argument("number", help="백준 문제 번호")
    args = parser.parse_args()
    if not re.fullmatch(r"[1-9][0-9]*", args.number):
        parser.error("문제 번호는 양의 정수로 입력하세요.")
    (PROJECT / ".idea").mkdir(exist_ok=True)
    lock = os.open(PROJECT / ".idea", os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        register(args.number)
    finally:
        os.close(lock)
    print(f"src/{args.number}/Main.java")
