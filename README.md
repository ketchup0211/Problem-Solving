# Problem Solving

2024년 7월부터 이 레포에 알고리즘 풀이를 기록하고 있어요. 2026년 6월부터는 JavaScript와 C++로 LeetCode 75를 풀며 기본 알고리즘을 다졌어요.

2026년 12월 21일부터는 실력을 꾸준히 쌓고 유지하기 위해 **Python으로 하루 최소 1문제**를 풀고 있어요.

Computer Vision·AI Engineer를 목표로 하면서 주력 언어를 Python으로 바꿨고, C++로도 종종 풀고 있어요.

<p>
  <a href="https://solved.ac/ko/u/ketchup0211"><img src="http://mazassumnida.wtf/api/generate_badge?boj=ketchup0211" alt="solved.ac 프로필"></a>
</p>

<p>
  <img src="https://streak-stats.demolab.com/?user=ketchup0211&locale=ko" alt="GitHub 커밋 스트릭" height="160">
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black">
  <a href="https://leetcode.com/u/CHAM02/"><img src="https://img.shields.io/badge/LeetCode-CHAM02-FFA116?style=for-the-badge&logo=leetcode&logoColor=black"></a>
</p>

## 걸어온 길

| 시기 | 한 일 |
|---|---|
| 2024.07 ~ | 백준 풀이(C++)를 이 레포에 기록하기 시작 |
| 2025.07 ~ 08 | 백준 실버·골드 (N과 M, 부분합, 보석 도둑 등) |
| 2026.06 ~ 12 | LeetCode 75 풀이 (JavaScript·C++), 12월부터 이 레포에 자동 업로드 |
| 2026.11 | SWEA D2·D3 (C++) |
| **2026.12.21** **~** | **하루 최소 1문제** |

## 언어별 풀이

자동 업로드를 연결하기 전의 LeetCode 풀이는 [LeetCode 프로필](https://leetcode.com/u/CHAM02/)에서 볼 수 있어요.

| 언어 | 플랫폼 |
|---|---|
| Python | [백준](Python/백준) · [LeetCode](Python/LeetCode) · [프로그래머스](Python/프로그래머스) |
| C++ | [백준](C++/백준) · [SWEA](C++/SWEA) · [구름](C++%2017/goormlevel) |
| JavaScript | [LeetCode](JavaScript/LeetCode) |
| C | [백준](C/백준) |

## 푸는 방식

- 30분은 혼자 풀고, 막히면 분류 태그만 보고 15분 더 시도해요
- 코드는 BaekjoonHub가 자동으로 올리고, 접근·막힌 지점·배운 점은 아래 풀이 기록에 모아요
- 다시 볼 문제는 토요일에 풀이 없이 다시 풀어요


## 하루 지정 문제 풀이 기록 (Python)

| 날짜 | 문제 | 유형 | 배운 점 | 노트 |
|---|---|---|---|---|
| 2026-12-31 | [LeetCode 643 Maximum Average Subarray I](Python/LeetCode/Easy/643.%E2%80%85Maximum%E2%80%85Average%E2%80%85Subarray%E2%80%85I) | 슬라이딩 윈도우 | `cur`(지금 창)와 `best`(최댓값) 변수 두 개: `cur += nums[i] - nums[i-k]` | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/447090237aeb8136bcd0ddba97b17380) |
| 2026-12-30 | [LeetCode 283 Move Zeroes](Python/LeetCode/Easy/283.%E2%80%85Move%E2%80%85Zeroes) | 투 포인터 | in-place 정리는 read/write 포인터 + 불변식(`write` 왼쪽 = 처리 끝난 값), 이동은 `a, b = b, a` swap | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/446090237aeb8184a317e2cca619db7f) |
| 2026-12-29 | [LeetCode 1071 Greatest Common Divisor of Strings](Python/LeetCode/Easy/1071.%E2%80%85Greatest%E2%80%85Common%E2%80%85Divisor%E2%80%85of%E2%80%85Strings) | 문자열 | 반복 구조 확인은 `s1 + s2 == s2 + s1`, 최대공약수는 유클리드 호제법(또는 `math.gcd`) | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/445090237aeb81778b72f170ef45b778) |
| 2026-12-28 | [백준 15552 빠른 A+B](Python/백준/Unrated/15552.%E2%80%85빠른%E2%80%85A%EF%BC%8BB) | 입출력, 반복문 | 맨 위에 `import sys` + `input = sys.stdin.readline` | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/444090237aeb81e89b22c0e5fbf67f93) |
| 2026-12-23 | [백준 2525 오븐 시계](Python/백준/Bronze/2525.%E2%80%85오븐%E2%80%85시계) | 조건문, 입출력 | 시각 계산은 분으로 합쳐 `// 60 % 24`·`% 60`, 입출력 형식을 주석으로 먼저 적고 시작 | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/43f090237aeb81c7ba74fae7cdb5de4d) |
| 2026-12-22 | [백준 2884 알람 시계](Python/백준/Bronze/2884.%E2%80%85알람%E2%80%85시계) | 조건문, 입출력 | 한 줄 두 수는 `map(int, input().split())`, 시간 넘김은 분으로 합쳐 `//`·`%`, 제출 전 예제 전부 돌리기 | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/43e090237aeb81cf9aa1e1515887f5b0) |
| 2026-12-22 | [백준 10430 나머지](Python/백준/Bronze/10430.%E2%80%85나머지) | 입출력 | 수학 기호(×, ÷)는 Python 연산자(`*`, `/`, `//`)로 바꿔 읽기, 여러 줄 출력은 `print(..., sep="\n")` | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/43e090237aeb818a80d1f06c71fe8f99) |
| 2026-12-21 | [백준 2588 곱셈](Python/백준/Bronze/2588.%E2%80%85곱셈) | 입출력, 문자열 | 자릿수를 다룰 땐 문자열로 받아 `for ch in s[::-1]: int(ch)` | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/43d090237aeb817eb841dffbb53746d4) |
| 2026-12-21 | [LeetCode 1768 Merge Strings Alternately](Python/LeetCode/Easy/1768.%E2%80%85Merge%E2%80%85Strings%E2%80%85Alternately) | 문자열 | 남은 꼬리는 `s[i:]`, 길게 이어 붙일 땐 리스트에 모아 `"".join()` | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/43d090237aeb818ca757c4d383bccdf8) |
| 2026-12-21 | [백준 10869 사칙연산](Python/백준/Bronze/10869.%E2%80%85사칙연산) | 입출력 | 몫은 `//`, 여러 줄 출력은 `print(..., sep="\n")` | [![Notion](https://img.shields.io/badge/Notion-000000?style=flat-square&logo=notion&logoColor=white)](https://www.notion.so/43d090237aeb8101a368ecabb523fd61) |

---

백준, 프로그래머스, LeetCode, SWEA 풀이는 [BaekjoonHub](https://github.com/BaekjoonHub/BaekjoonHub)로 자동 업로드돼요.
