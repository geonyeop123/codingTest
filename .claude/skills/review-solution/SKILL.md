---
name: review-solution
description: Use when the user has just solved a coding-test problem and wants feedback on the commit — '풀었어', '제출했어', '맞았어', '리뷰해줘', '피드백 줘', '방금 푼 거 봐줘', or /review-solution [커밋|문제번호]. Pulls the latest BaekjoonHub commits, reads the problem README and the solution, runs it against edge cases, and gives study-oriented feedback without handing out rewritten code.
---

# review-solution — 풀이 커밋 리뷰

문제를 하나 풀 때마다 그 커밋을 확인하고, **다음 문제를 더 잘 풀 수 있게 만드는** 피드백을 준다. 저장소 `CLAUDE.md`의 "정답 코드 제공 금지" 정책을 그대로 따른다.

## 1. 대상 커밋 찾기

```bash
git pull --ff-only          # BaekjoonHub는 GitHub에 바로 푸시하므로 먼저 받아온다
```

pull이 실패하면(로컬 변경 충돌 등) 멈추고 사용자에게 상황을 알린다. 임의로 reset/stash 하지 않는다.

인자에 따라 대상을 고른다.

| 인자 | 대상 |
|---|---|
| 커밋 해시 | 그 커밋 |
| 문제 번호 (예: `2493`) | `git log --format='%H %s' -- "백준/*/2493.*"` 중 가장 최근 커밋 |
| 없음 | 아직 리뷰하지 않은 풀이 커밋 전부 (아래 상태 파일 기준). 상태 파일이 없으면 가장 최근 풀이 커밋 1개 |

리뷰 상태는 커밋되지 않도록 `.git` 안에 둔다.

```bash
STATE="$(git rev-parse --git-dir)/claude-last-reviewed"
LAST=$(cat "$STATE" 2>/dev/null)
# 미리뷰 풀이 커밋 목록 (오래된 순)
git log --reverse --format='%H %s' ${LAST:+$LAST..HEAD} -- '백준/'
```

"풀이 커밋"은 `백준/` 아래 풀이 파일(`.java`, `.py`, `.cpp` 등)을 추가·수정한 커밋이다. README만 바뀐 커밋, merge 커밋은 건너뛴다. 미리뷰 커밋이 여러 개면 목록을 먼저 보여주고 오래된 것부터 하나씩 리뷰한다(많으면 몇 개를 볼지 묻는다).

## 2. 자료 읽기

```bash
git -c core.quotepath=off show --stat --format='%H%n%s%n%ad' <commit>
git -c core.quotepath=off show --name-only --format= <commit>   # 경로를 여기서 그대로 복사 (공백이 U+2005다). quotepath=off 없으면 경로가 8진수 이스케이프로 나온다
```

- `README.md`: 티어, 분류, 성능(시간·메모리·언어), 문제 설명·입력·출력.
- 풀이 파일 전체.
- 같은 문제를 이전에 제출한 이력이 있으면 (`git log -- <풀이 경로>`) 이전 버전과의 diff도 본다. 무엇을 고쳐서 맞았는지가 좋은 학습 포인트다.
- README에는 입력 제한(N 범위)이 빠져 있는 경우가 많다. 문제 번호로 아는 제한이 있으면 쓰되, 확실하지 않으면 "제한을 확인해 보자"고 사용자에게 묻는다. 지어내지 않는다.

## 3. 직접 실행해 보기

풀이 파일은 수정하지 않는다. 저장소 밖 임시 디렉터리에 복사해서 실행한다.

```bash
TMP=$(mktemp -d)
# Java: BaekjoonHub 파일명은 한글이지만 클래스는 Main
cp "<풀이.java>" "$TMP/Main.java" && javac -d "$TMP" "$TMP/Main.java" && echo "<입력>" | java -cp "$TMP" Main
# Python
echo "<입력>" | python3 "<풀이.py>"
```

- 경계값(최소 N, 최대 N, 모두 같은 값, 정렬/역정렬, 음수·0 등 문제에 맞는 것)으로 몇 개 돌려 본다.
- 최대 입력 크기로 생성한 입력으로 실행 시간을 대략 확인한다(필요할 때만).
- 이미 맞은 풀이라 대부분 통과하겠지만, 채점 데이터가 약해서 통과한 경우를 찾으면 그게 가장 가치 있는 피드백이다.

## 4. 피드백 작성

아래 형식으로 한국어로 쓴다. 칭찬은 구체적으로, 지적은 근거(줄 번호·복잡도·반례)와 함께.

```markdown
## [티어] 번호. 제목 — 리뷰
커밋 `abc1234` · 언어 · 시간 / 메모리

### 한 줄 요약
(접근 방식이 무엇이었고, 문제의 의도와 맞았는지)

### 잘한 점
- ...

### 정확성
- 의도한 풀이인지, 우연히 통과한 건지
- 놓친 엣지 케이스가 있으면 **반례 입력과 기대 출력**만 제시

### 복잡도
- 현재: 시간 O(?), 공간 O(?) — 어디서 그렇게 되는지
- 제한 대비 여유가 있는지. 더 좋은 복잡도가 가능하면 "가능하다"와 그 방향(자료구조/관찰)만

### 코드 품질 / 언어 활용
- 사용자 코드의 해당 줄을 인용해서 지적 (사용자 자신의 코드 인용은 허용)
- 예: 입출력 방식, 불필요한 자료구조, 변수명, 중복 로직, 언어별 관용구

### 다른 접근
- 대표적인 다른 풀이를 **이름과 한두 문장 설명으로만** (예: "단조 스택 대신 세그먼트 트리로도 풀 수 있다")

### 다음에 풀어볼 문제
- 같은 개념을 강화하는 문제 1~3개 (번호·제목). 확실히 아는 문제만 추천한다.

### 스스로 점검해 볼 질문
- 이 풀이를 다시 떠올리게 만드는 질문 1~2개 (예: "왜 스택에서 pop해도 이후 답에 영향이 없을까?")
```

### 코드 제공 규칙

- 개선된 전체 코드, 리팩터링된 버전, 다른 풀이의 코드는 **쓰지 않는다.**
- 표준 라이브러리 사용법처럼 문제와 무관한 일반 문법은 짧은 예시를 들어도 된다.
- 사용자가 `정답을 알려줘` 라고 정확히 말한 경우에만 모범 풀이 코드를 보여준다 (CLAUDE.md 참고).

## 5. 마무리

리뷰를 마친 커밋까지 상태를 기록한다.

```bash
git rev-parse <리뷰한 마지막 커밋> > "$(git rev-parse --git-dir)/claude-last-reviewed"
```

리뷰 후 사용자가 후속 질문을 하면 같은 정책(힌트·질문 위주)으로 답한다.
