---
name: token-saver
description: Use when 토큰/컨텍스트 사용량을 줄여야 할 때. RTK·Headroom·omo·ulw(UltraWork)·lazycodex·Superpowers 여섯 계층을 묶어 모든 작업의 토큰 사용을 최소화하고, 응답 맨 끝에 RTK와 Headroom 각각의 절약 토큰을 실측으로 보고하며, 매주 월요일 첫 실행에 한 주간 절감 합계를 정리하는 토큰 절약 오케스트레이터. 사용자가 "/token-saver", "토큰 절약", "토큰 아껴", "token saver", "컨텍스트 최적화", "토큰 절감 모드", "절약된 토큰 보고", "rtk/headroom 로 줄여줘", "세션 한도 방지" 등을 언급하거나, 큰 출력·로그·리서치·멀티에이전트 작업에서 토큰을 아끼며 진행해 달라고 요청하면 트리거한다. 명시적으로 스킬명을 쓰지 않아도 토큰/컨텍스트 절감 맥락이면 사용한다.
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [tokens, context-optimization, rtk, headroom, ultrawork, superpowers, cost]
    related_skills: [writing-plans, systematic-debugging, subagent-driven-development]
---

# Token Saver — 토큰 절약 오케스트레이터

## Overview

여섯 개의 검증된 도구를 하나의 운영 규칙으로 묶어 **어떤 작업이든 토큰/컨텍스트 사용량을 최소화**하고, **모든 응답의 맨 끝에 RTK와 Headroom 각각이 절약한 토큰을 실측 수치로 보고**하는 메타 스킬이다. 두 계층(RTK·Headroom)은 로컬·가역(reversible)·프라이빗 처리라 원본을 외부로 보내지 않으며 필요 시 복원한다.

- **출력 경계**는 RTK가, **컨텍스트/에이전트 간 전달 경계**는 Headroom이, **작업 분배(멀티에이전트)**는 omo/ulw/lazycode가, **작업 방법론**은 Superpowers가 담당한다.
- 절감 수치는 **실측만** 보고한다(`rtk gain`, `headroom perf`/`headroom_stats`). 미사용/미설치면 `used=no`로 적고 **추정하지 않는다**.
- **주간 리포트는 세션 기반**으로 제공한다(OS 스케줄러 불필요). 각 실행 시작 시 `scripts/weekly_report.py` 가 ISO 주차의 첫 월요일 실행에 **한 번만** RTK·Headroom 주간 절감 합계를 출력한다(아래 "주간 리포트" 참고).

## When to Use

- 큰 도구 출력·로그·빌드·테스트·grep/find·git·리서치 결과를 다루어 토큰이 많이 드는 작업
- 멀티에이전트/장기 작업으로 세션 컨텍스트 한도가 우려될 때
- 사용자가 "토큰 아껴서", "컨텍스트 최적화", "절약된 토큰 보고", "/token-saver" 등을 언급할 때
- 다른 스킬/워크플로우의 **하위 계층**으로 얹어 토큰을 아끼고 절감 리포트를 붙이고 싶을 때

**Don't use for:** 출력이 거의 없는 단순 한두 줄 질의응답, 사용자가 명시적으로 "원본 그대로(필터 없이)"를 요구한 경우, 비밀값 자체를 다루는 작업(압축 대상에서 제외).

## The Six Layers — 역할 · 공식 출처 · 설치/활성

| # | 계층 | 역할(토큰 절감 방식) | 공식 다운로드 URL | 설치/활성 |
|---|------|----------------------|-------------------|-----------|
| 1 | **RTK** (Rust Token Killer) | 셸 명령 출력 필터·압축 60~90% | https://github.com/rtk-ai/rtk | `rtk init -g --codex` / `--agent hermes` / (Antigravity는 프로젝트별 `rtk init --agent antigravity`) |
| 2 | **Headroom** | 도구 출력·로그·파일·RAG·히스토리 압축 60~95% | https://github.com/chopratejas/headroom (PyPI `headroom-ai`) | `pip install headroom-ai`; 활성 `headroom proxy` 또는 `headroom mcp install` |
| 3 | **omo** (oh-my-openagent) | 멀티에이전트 하네스 — 무거운 작업을 병렬 서브에이전트로 분리해 메인 컨텍스트 축소 | https://github.com/code-yeongyu/oh-my-openagent | `bunx oh-my-openagent install` (OpenCode+bun 필요) |
| 4 | **ulw** (UltraWork) | `/ulw` 한 명령으로 작업을 전문 에이전트 계층에 자동 라우팅 | `ultrawork-sanguo` (npm) | `npm i -g ultrawork-sanguo` → `ultrawork-init` |
| 5 | **lazycode** (lazycodex) | omo의 Codex Light 에디션 — LSP/AST 기반 지연 탐색으로 파일 통독 회피 | https://github.com/code-yeongyu/lazycodex | `npx lazycodex-ai install` (Codex; Windows는 WSL 권장) |
| 6 | **Superpowers** | 방법론(brainstorm/write-plan/execute-plan, skills-search, 서브에이전트 주도 개발)으로 낭비 탐색 토큰 절감 | https://github.com/obra/superpowers ([marketplace](https://github.com/obra/superpowers-marketplace)) | `claude plugin install superpowers@superpowers-marketplace` |

### 1. RTK — 셸 출력 압축 (측정 가능)
- 사전확인/폴백: `rtk --version` · `rtk gain`. 미설치면 멈추지 말고 RTK 없이 진행하되 큰 출력은 발췌·요약하고 푸터에 `used=no`.
- 자주 쓰는 명령: `rtk read <f>`(`-l aggressive`=시그니처만) · `rtk grep` · `rtk find` · `rtk git status|diff|log` · `rtk test <cmd>` · `rtk err <cmd>` · `rtk log <f>` · `rtk docker logs <c>`.
- **측정:** `rtk gain --format json`(누적 `tokens_saved`/`savings_percent`), 프로젝트 한정 `rtk gain -p`, 주간 `rtk gain --weekly`.

### 2. Headroom — 컨텍스트 압축 (측정 가능)
- 사전확인/폴백: `headroom --version`. 미설치면 발췌·요약으로 대체하고 푸터에 `used=no`.
- 활성(택1): 세션 프록시 `headroom proxy`(이후 `ANTHROPIC_BASE_URL=http://127.0.0.1:8787` 또는 `OPENAI_BASE_URL=http://127.0.0.1:8787/v1` 라우팅) · 온디맨드 MCP `headroom mcp install`(도구 `headroom_compress`/`headroom_retrieve`/`headroom_stats`) · 래핑 `headroom wrap codex`.
- 압축 대상: 빌드/린트/테스트 출력, 로그, 웹 리서치, 대용량 파일/검색 결과. **비압축:** API 키·토큰·서비스계정 JSON·GPS 원문.
- **측정:** `headroom perf`(`~/.headroom/logs` 기반; 프록시 미사용 시 데이터 없음) 또는 MCP `headroom_stats`(`compressions`/`retrievals`/`tokens_saved`/`savings_percent`).

### 3~5. omo · ulw · lazycode — 멀티에이전트로 메인 컨텍스트 축소
- 독립성이 높은 묶음(리서치·구현·테스트·QA 등)은 `/ulw <task>` 또는 omo/lazycodex 서브에이전트로 분리해, 무거운 탐색·출력이 메인 세션을 오염시키지 않게 한다.
- 서브에이전트 결과는 그대로 신뢰하지 말고 핵심 산출물(경로·명령 출력·해시)만 회수한다. 하위 작업의 대용량 출력도 RTK/Headroom으로 압축해 전달한다.
- 폴백: 설치/실행 불가하면 환경 기본 서브에이전트/순차 실행으로 폴백하고 푸터에 한 줄로 사유를 남긴다. (Windows 네이티브 Codex에서 lazycodex 설치가 막히면 WSL에서 실행.)

### 6. Superpowers — 낭비 탐색 줄이는 방법론
- 큰 작업은 추측 탐색 대신 `/brainstorm` → `/write-plan` → `/execute-plan`, 재사용 가능한 패턴은 skills-search로 찾아 토큰을 아낀다.

## 토큰 절약 운영 규칙 (Operating Rules)

1. **모든 셸 출력은 RTK 경유**: 파일/검색/git/테스트/로그는 `rtk ...`로 호출(hook이 있으면 자동 재작성).
2. **큰 컨텍스트는 Headroom 경유**: LLM에 넣기 전 압축, 필요 시 원본 복원.
3. **무거운 다단계 작업은 ulw/omo/lazycode 서브에이전트로 분리**.
4. **큰 작업 전 Superpowers로 계획** 후 실행(낭비 탐색 회피).
5. **비밀값 비노출**: 키·토큰·서비스계정 JSON·GPS 원문은 출력/압축/footer 어디에도 원문 노출 금지(요약·마스킹).
6. **추정 금지**: 절감 수치는 `rtk gain`·`headroom perf`/`headroom_stats` 실측만. 데이터 없으면 `used=no`.

## 주간 리포트 (세션 기반 · OS 스케줄러 불필요)

매 실행 **시작 시** 이 스킬 디렉터리의 `scripts/weekly_report.py` 를 1회 호출한다:

```
python scripts/weekly_report.py     # 보고일이면 RTK·Headroom 주간 합계 출력, 아니면 무출력
```

- **트리거:** 로컬 시간 기준 **매주 월요일 첫 실행 1회**(ISO 주차당 한 번). 상태는 `~/.token-saver/weekly_state.json` 에 기록되어 중복 출력하지 않는다.
- **내용:** 지난 한 주의 **RTK** 절감(`rtk gain --weekly` 해당 주 `saved_tokens`/`savings_pct`)과 **Headroom** 절감(`headroom perf --hours 168`)을 **각각** 보고. 데이터 없으면 `used=no`(추정 금지).
- 출력이 비어있지 않으면 응답 **맨 위**에 그 블록을 그대로 싣고, 평소처럼 맨 끝 푸터도 함께 부착한다.
- 수동 확인/강제 출력: `python scripts/weekly_report.py --force` · 상태만 점검: `--check`.

## 최종 토큰 리포트 — 응답 맨 끝 필수 푸터 (CORE)

이 스킬로 수행하는 **모든 응답(중간·최종)의 맨 끝**에 아래 블록을 붙여 **RTK와 Headroom 각각의 절약 토큰을 따로** 노출한다. 수치는 실측만 적고, 미사용/미설치면 `used=no` + 다음 적용 가능한 명령을 한 줄 덧붙인다(추정 금지). 비밀값·민감 경로는 넣지 않는다.

```
**🪙 Token Saver 리포트 (절약된 토큰)**
- **RTK**: used=<yes|no> — saved ≈ <N> tok (<P>%) · via `rtk gain`
- **Headroom**: used=<yes|no> — saved ≈ <N> tok (<P>%) · via `headroom perf`/`headroom_stats`
- **절감 합계**: ≈ <RTK+Headroom> tok   (둘 다 실측일 때만)
- **오케스트레이션**: ulw/omo=<used|n/a>, lazycode=<used|n/a>, superpowers=<used|n/a>
```

수치 취득 예:
```
rtk gain --format json      # → tokens_saved, savings_percent (RTK)
headroom perf               # → tokens saved / compression (프록시 사용 시)
# MCP 사용 시: headroom_stats 도구의 tokens_saved / savings_percent
```

미개입(가벼운 조회) 예시:
```
**🪙 Token Saver 리포트 (절약된 토큰)**
- **RTK**: used=no — 다음 대형 조회부터 `rtk read`/`rtk grep`/`rtk git` 적용 가능
- **Headroom**: used=no — 큰 컨텍스트 발생 시 `headroom proxy` 또는 `headroom mcp install`
- **오케스트레이션**: ulw/omo=n/a, lazycode=n/a, superpowers=n/a
```

## Common Pitfalls

1. **절감 수치를 추정/날조** — `used=no`로 적어야 한다. `rtk gain`/`headroom perf` 실측만 신뢰.
2. **푸터 누락** — 맨 끝 "🪙 Token Saver 리포트"는 모든 응답에 필수.
3. **RTK를 used로 오기** — 내장 Read/Grep만 썼다면 보통 `not used`. 셸에서 `rtk ...` 호출/hook 재작성된 경우만 used.
4. **Headroom 프록시 미가동인데 수치 기대** — `headroom perf`는 `~/.headroom/logs`가 비면 데이터 없음. 활성화 후에만 수치.
5. **비밀값을 압축/푸터에 노출** — 키·토큰·GPS는 제외.
6. **주간 리포트 중복 출력** — `weekly_report.py` 는 상태 파일로 주 1회만 출력. 상태 파일을 지우지 말 것(중복 방지).
7. **설치 실패에 멈춤** — omo/lazycode 미설치 시 폴백하고 사유 한 줄. (Windows: lazycodex는 WSL에서 설치; omo Ultimate는 OpenCode+bun 필요.)

## Verification Checklist

- [ ] 실행 시작 시 `scripts/weekly_report.py` 호출(월요일 주간 리포트 자동 출력)
- [ ] 셸 대형 출력에 `rtk ...` 사용(또는 hook) 여부 확인
- [ ] 대용량 컨텍스트에 Headroom 적용 또는 발췌·요약 대체
- [ ] 무거운 다단계 작업은 ulw/omo/lazycode로 분리 시도
- [ ] 비밀값 비노출 준수
- [ ] 응답 맨 끝에 RTK·Headroom **각각**의 절약 토큰 푸터 부착(실측/`used=no`)

## Cross-Agent Registration (참고)

동일 스킬이 네 환경에 등록된다: Claude `~/.claude/skills/token-saver/` · Codex `~/.codex/skills/token-saver/`(+`agents/openai.yaml`) · Antigravity `~/.gemini/antigravity/skills/token-saver/`(+ `~/.gemini/commands/token_saver.toml`) · hermes-agent `~/.hermes/skills/software-development/token-saver/`. `scripts/weekly_report.py` 는 각 위치에 동봉되며, 어느 환경에서든 위 운영 규칙·주간 리포트·푸터 규칙은 동일하게 적용한다.
