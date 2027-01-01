# CoTe

Java로 푼 [백준 온라인 저지](https://acmicpc.net/) 문제를 기록합니다. 문제명을 누르면 원문으로, **Java**를 누르면 풀이 코드로 이동합니다.

<!-- BOJ:START -->
## 풀이 목록 · 5문제

| 번호 | 문제 | 분류 | 풀이 |
| ---: | --- | --- | :---: |
| 2750 | [수 정렬하기](https://acmicpc.net/problem/2750) | 정렬 | [Java](src/2750/Main.java) |
| 10807 | [개수 세기](https://acmicpc.net/problem/10807) | 배열 | [Java](src/10807/Main.java) |
| 10810 | [공 넣기](https://acmicpc.net/problem/10810) | 배열 | [Java](src/10810/Main.java) |
| 10813 | [공 바꾸기](https://acmicpc.net/problem/10813) | 배열 | [Java](src/10813/Main.java) |
| 11382 | [꼬마 정민](https://acmicpc.net/problem/11382) | 사칙연산 | [Java](src/11382/Main.java) |
<!-- BOJ:END -->

## 문제 풀기

프로젝트 루트에서 문제 번호를 입력하면 `src/번호/Main.java`와 IntelliJ 모듈이 만들어집니다. 기존 풀이 파일은 그대로 유지됩니다.

```bash
python3 new_problem.py 10811
```

백준에서 정답을 확인한 뒤 다음 명령으로 풀이를 공개합니다.

```bash
python3 submit.py 10811
```

스크립트는 컴파일을 확인하고 백준에서 제목을 조회합니다. 풀이 목록과 해당 문제의 `Main.java`만 커밋한 뒤 `origin/main`에 푸시합니다. 백준 제출과 채점은 직접 진행합니다.

- 분류를 기록하려면 `python3 submit.py 10811 --tag "배열"`을 사용합니다.
- 제목을 가져올 수 없으면 `--title "바구니 뒤집기"`를 추가합니다.
- 변경 내용을 먼저 확인하려면 `--dry-run`을 추가합니다. 파일과 Git 기록은 바뀌지 않습니다.
- 기존 문제는 같은 명령으로 풀이를 갱신합니다. 문제 수는 중복해서 세지 않습니다.

## 실행 환경

macOS 또는 Linux에서 Python 3.9 이상, JDK 17, Git, curl을 사용합니다. 업로드하려면 `origin`에 쓰기 권한이 필요합니다. 새로 복제한 프로젝트에서 `new_problem.py`를 처음 실행하면 기존 문제의 IntelliJ 모듈도 복원됩니다. 각 문제의 `Main` 클래스는 해당 모듈에서 개별 실행합니다.
