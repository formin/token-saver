---
name: token-saver
description: Use when 토큰/컨텍스트 비용을 줄이며 작업할 때. 토큰 절감은 RTK(셸 출력 압축)·Headroom(컨텍스트 압축) 두 가지만 담당하고, 요청 작업이 완료된 최종 응답 끝에만 RTK·Headroom 절약 토큰을 각각 실측 보고하며 매주 월요일 주간 합계를 정리한다. omo·ulw(UltraWork)·lazycodex·Superpowers는 토큰 절감 도구가 아니라 멀티에이전트 오케스트레이션·코드 탐색·개발 방법론으로 함께 사용한다. 사용자가 "/token-saver", "토큰 절약", "토큰 아껴", "token saver", "컨텍스트 최적화", "절약된 토큰 보고", "세션 한도 방지" 등을 언급하거나 큰 출력·로그·리서치·멀티에이전트 작업을 토큰 아끼며 진행해 달라고 하면 트리거한다. 장기 탐색·리서치 작업에는 Harness-1(pat-jj/harness-1) 상태 외재화 패턴 — 후보·증거·검증 기록은 파일로, 컨텍스트는 예산 인지 슬라이스만 — 을 작업 방식으로 함께 적용한다.
version: 2.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [tokens, context-optimization, rtk, headroom, orchestration, methodology]
    related_skills: [writing-plans, systematic-debugging, subagent-driven-development]
---

# Token Saver

## Overview

이 스킬은 **두 가지를 분리해서** 다룬다. 둘을 혼동하지 않는 것이 이 스킬의 핵심이다.

1. **토큰 절감 (측정·보고 대상) — RTK · Headroom 둘뿐.** 셸 명령 출력은 **RTK**가, 컨텍스트/도구 출력·로그·파일은 **Headroom**이 압축한다. 절감량은 `rtk gain` · `headroom perf`(또는 `headroom_stats`) **실측만** 보고하고, 데이터가 없으면 `used=no`로 적는다(추정 금지). 최종 응답 1회 푸터와 주간 리포트는 **이 둘만** 수치로 보고한다.
2. **작업 보조 (토큰 절감과 무관) — omo · ulw · lazycodex · Superpowers.** 이들은 토큰을 줄이는 도구가 **아니다**. 복잡한 작업을 **잘 수행**하기 위한 멀티에이전트 오케스트레이션·코드 탐색·개발 방법론 계층이다. 최종 절감 푸터에 **수치로 보고하지 않으며**, "사용 여부"만 한 줄로 표기한다.

> 한 줄 요약: **token-saver = (RTK·Headroom 으로 토큰을 줄여 보고) + (omo·ulw·lazycodex·Superpowers 로 작업을 잘 수행) + (Harness-1 상태 외재화로 컨텍스트를 가볍고 복구 가능하게 유지)**. 토큰을 절감하는 것은 앞의 둘뿐이다.

## When to Use

- 큰 도구 출력·로그·빌드·테스트·grep/find·git·리서치 결과를 다뤄 토큰이 많이 드는 작업(→ RTK·Headroom)
- 멀티에이전트/장기·다단계 작업이라 오케스트레이션과 방법론이 필요한 작업(→ omo·ulw·lazycodex·Superpowers)
- 세션을 넘나드는 장기 탐색·리서치라 상태(후보·증거·검증 기록)를 파일로 외재화해야 하는 작업(→ ③ Harness-1 패턴)
- 사용자가 "토큰 아껴서", "컨텍스트 최적화", "절약된 토큰 보고", "/token-saver" 등을 언급할 때
- 다른 스킬/워크플로우의 하위 계층으로 얹어 토큰 절감 리포트를 붙이고 싶을 때

**Don't use for:** 출력이 거의 없는 단순 한두 줄 질의응답, 사용자가 "원본 그대로(필터 없이)"를 요구한 경우, 비밀값 자체를 다루는 작업.

---

## ① 토큰 절감 코어 — RTK · Headroom (유일한 절감 수단)

| 도구 | 절감 방식 | 공식 출처 | 활성 | 측정 |
|------|-----------|-----------|------|------|
| **RTK** (Rust Token Killer) | **셸 명령 출력**을 실행 시점에 필터·압축 (60~90%↓) | https://github.com/rtk-ai/rtk | `rtk init -g --codex` / `--agent hermes` / (Antigravity 프로젝트별 `rtk init --agent antigravity`) | `rtk gain --format json` |
| **Headroom** | **컨텍스트/도구 출력·로그·파일·RAG**를 LLM 투입 전 압축 (60~95%↓) | https://github.com/chopratejas/headroom (PyPI `headroom-ai`) | `headroom proxy` 또는 `headroom mcp install` | `headroom perf` / `headroom_stats` |

- **RTK 사용:** 파일/검색/git/테스트/로그를 `rtk read|grep|find|git|test|err|log ...` 로 호출(hook이 있으면 Bash 호출 자동 재작성). 미설치면 발췌·요약으로 폴백 후 최종 푸터에 `used=no`.
- **Headroom 사용:** 큰 컨텍스트를 LLM에 넣기 전 프록시/MCP로 압축, 필요 시 원본 복원. **최신 도구 출력은 보존하고 과거(stale) 출력을 압축**한다. 비밀값(API 키·토큰·서비스계정 JSON·GPS 원문)은 압축 대상에서 제외.
- **이 둘만** 절감량을 측정·보고한다.

## ② 작업 보조 도구 — omo · ulw · lazycodex · Superpowers (토큰 절감 아님)

> 아래 4종은 **토큰을 줄이지 않는다.** 작업을 분배·탐색·계획하는 데 쓰며, 최종 절감 푸터에는 사용 여부만 적는다.

| 도구 | 실제 용도(무엇인가) | token-saver에서의 사용 방식 | 공식 출처 |
|------|---------------------|------------------------------|-----------|
| **omo** (oh-my-openagent) | 멀티에이전트 **실행 하네스** — 리서치/구현/검증을 병렬 서브에이전트로 돌리고 모델 라우팅·LSP/AST 코드 지능 제공 | 복잡한 다단계 작업의 **실행 계층**으로 사용(무거운 작업을 전문 서브에이전트에 위임) | https://github.com/code-yeongyu/oh-my-openagent |
| **ulw** (UltraWork) | `/ulw` 한 명령으로 작업을 **전문 에이전트 계층에 자동 분배**하는 디스패처 | 독립적인 작업 묶음을 `/ulw <task>` 로 분배·실행하는 **오케스트레이션 진입점** | npm `ultrawork-sanguo` |
| **lazycodex** | omo의 Codex 에디션 — **LSP/AST 코드 탐색**, 프로젝트 메모리, 계획, 검증된 완료 | Codex에서 코드베이스를 **정밀 탐색·진행**하는 코드 지능 계층 | https://github.com/code-yeongyu/lazycodex |
| **Superpowers** | 개발 **방법론·스킬 프레임워크** — brainstorm→write-plan→execute-plan, TDD, 체계적 디버깅, 서브에이전트 주도 개발 | 큰 작업의 **계획·실행·검증 방법론** 계층(추측 대신 구조화된 절차) | https://github.com/obra/superpowers ([marketplace](https://github.com/obra/superpowers-marketplace)) |

- 이들의 산출물도 결국 셸/컨텍스트를 거치므로, 그 출력은 ①의 RTK/Headroom으로 압축해 전달한다. 즉 **절감은 항상 ①이 담당**하고, ②는 "작업 수행"을 담당한다.
- 설치/실행 불가 시 멈추지 말고 환경 기본 서브에이전트/순차 실행으로 폴백하고, 최종 푸터에 한 줄 사유를 남긴다.

## ③ 상태 외재화 패턴 — Harness-1 (작업 방식 계층, 절감 수치 보고 아님)

> 출처: [pat-jj/harness-1](https://github.com/pat-jj/harness-1) — "Harness-1: Reinforcement Learning for Search Agents with State-Externalizing Harnesses"(arXiv:2606.02373). 하니스가 **복구 가능한 검색 상태**(후보 문서·큐레이션된 증거·증거 링크·검증 기록·예산 인지 컨텍스트)를 보관하고, 모델(정책)은 **의미적 결정**(무엇을 검색할지, 어떤 문서를 검토·큐레이션할지, 어떤 주장을 검증할지, 증거가 충분한지)만 담당한다.

긴 탐색·리서치·멀티에이전트 작업에는 같은 원칙을 적용해 **상태를 대화 컨텍스트가 아니라 파일에 둔다**:

- **상태 외재화:** 후보 목록·중간 산출물·큐레이션한 증거·검증 기록을 작업 디렉터리 파일(예: `.work-state/` 또는 프로젝트 관례 경로)에 기록하고, 컨텍스트에는 **현재 결정에 필요한 슬라이스만** 올린다.
- **예산 인지 컨텍스트:** 남은 세션 예산을 기준으로 컨텍스트 투입량을 정하고, 과거(stale) 대용량 출력은 ①의 Headroom 압축 + 파일 원본 보관으로 대체한다.
- **증거 링크·검증 기록:** 결론에는 근거 위치(파일 경로:라인·명령·URL)를 링크하고, 검증한 주장에는 "무엇을 어떤 명령/출처로 확인했는지"를 남긴다.
- **복구 가능성:** 세션 한도·중단 후 새 세션이 상태 파일만 읽고 이어갈 수 있어야 한다(재검색·재실행 최소화). Headroom CCR TTL에 의존하지 말고 보존할 원본은 파일로 남긴다.
- **충분성 판단:** "증거가 충분한가"를 명시적으로 판단해 탐색을 멈춘다. 근거 없는 재검색 반복 금지.

이 패턴은 ②와 같은 **작업 방식 계층**이다. 절감 수치는 여전히 ①(RTK·Headroom) 실측만 보고하며, 상태 외재화로 줄인 컨텍스트를 푸터에 수치로 적지 않는다.

---

## 운영 규칙 (Operating Rules)

1. **토큰(절감):** 셸 대형 출력은 RTK 경유, 큰 컨텍스트는 Headroom 경유. **절감은 이 둘만**, 실측만 보고.
2. **작업(수행):** 무거운 다단계 작업은 omo/ulw/lazycodex로 분배·탐색하고, 큰 작업은 Superpowers로 계획→실행→검증한다. (절감과 무관)
3. **비밀값 비노출:** 키·토큰·서비스계정 JSON·GPS 원문은 출력/압축/footer 어디에도 원문 노출 금지.
4. **추정 금지:** 절감 수치는 `rtk gain`·`headroom perf`/`headroom_stats` 실측만. 없으면 `used=no`.
5. **혼동 금지:** omo/ulw/lazycodex/Superpowers의 효과를 "토큰 절감"으로 보고하지 않는다(사용 여부만).
6. **상태 외재화(Harness-1):** 장기 탐색·리서치·멀티에이전트 작업은 ③대로 상태·증거·검증 기록을 파일로 두고, 컨텍스트에는 현재 결정에 필요한 슬라이스만 올린다(새 세션이 파일만 읽고 복구 가능해야 한다).

## 주간 리포트 (세션 기반 · RTK·Headroom만)

주간 보고 자동화나 사용자의 명시적 보고 요청에서 `scripts/weekly_report.py`를 호출한다(절감은 RTK·Headroom만 집계). 일반 작업에서는 필요하면 내부 확인만 하고, 사용자에게 보이는 보고는 최종 응답 1회에 합친다:

```
python scripts/weekly_report.py        # 보고일이면 RTK·Headroom 주간 합계 출력, 아니면 무출력
```

- **트리거:** 로컬 시간 기준 **매주 월요일 첫 실행 1회**(ISO 주차당 한 번). 상태는 `~/.token-saver/weekly_state.json`.
- **내용:** 지난 한 주의 **RTK**(`rtk gain --weekly`)·**Headroom**(`headroom perf --hours 168`) 절감을 **각각**. 데이터 없으면 `used=no`.
- 수동: `--force`(강제 출력) / `--check`(예정 여부).

## 최종 토큰 리포트 — 완료 후 1회 푸터 (CORE)

요청 작업이 완료된 **최종 응답의 맨 끝에만** 아래 블록을 1회 붙인다. 중간 진행 업데이트, 툴 실행 전후 상태 메시지, 부분 실패 복구 메시지에는 이 블록을 붙이지 않는다. 작업이 차단되어 이번 턴을 종료할 때는 차단 보고의 맨 끝에 1회 붙인다. **절감 수치는 RTK·Headroom만** 각각 보고(실측, 추정 금지). 마지막 줄은 작업 보조 도구의 **사용 여부만**(절감 아님) 표기한다.

```
**🪙 Token Saver 리포트 (절약된 토큰)**
- **RTK**: used=<yes|no> — saved ≈ <N> tok (<P>%) · via `rtk gain`
- **Headroom**: used=<yes|no> — saved ≈ <N> tok (<P>%) · via `headroom perf`/`headroom_stats`
- **절감 합계**: ≈ <RTK+Headroom> tok   (둘 다 실측일 때만)
- **작업 도구(토큰 절감과 무관, 사용 여부만)**: ulw/omo=<used|n/a>, lazycodex=<used|n/a>, superpowers=<used|n/a>
```

미개입(가벼운 조회) 예시:
```
**🪙 Token Saver 리포트 (절약된 토큰)**
- **RTK**: used=no — 다음 대형 조회부터 `rtk read`/`rtk grep`/`rtk git` 적용 가능
- **Headroom**: used=no — 큰 컨텍스트 발생 시 `headroom proxy` 또는 `headroom mcp install`
- **작업 도구(토큰 절감과 무관)**: ulw/omo=n/a, lazycodex=n/a, superpowers=n/a
```

## Common Pitfalls

1. **작업 도구를 절감 수단으로 오인** — omo/ulw/lazycodex/Superpowers는 토큰을 줄이지 않는다. 절감은 **RTK·Headroom만** 측정·보고.
2. **절감 수치 추정/날조** — `rtk gain`/`headroom perf` 실측만. 없으면 `used=no`.
3. **최종 푸터 누락/반복** — 작업 완료 전 중간 업데이트에는 붙이지 말고, 최종 응답 맨 끝에 1회만 붙인다.
4. **RTK를 used로 오기** — 내장 Read/Grep만 썼다면 보통 `not used`. 셸에서 `rtk ...` 호출/hook 재작성된 경우만 used.
5. **Headroom 프록시 미가동인데 수치 기대** — `headroom perf`는 `~/.headroom/logs`가 비면 데이터 없음. 활성화 후에만 수치.
6. **비밀값을 압축/푸터에 노출** — 제외.

## Verification Checklist

- [ ] 실행 시작 시 `scripts/weekly_report.py` 호출(월요일 주간 리포트)
- [ ] 셸 대형 출력에 RTK 사용(또는 hook) — 토큰 절감
- [ ] 대용량 컨텍스트에 Headroom 적용/대체 — 토큰 절감
- [ ] 무거운 다단계 작업은 omo/ulw/lazycodex로 분배, 큰 작업은 Superpowers로 계획 — **작업 수행(절감 아님)**
- [ ] 장기 탐색·리서치면 상태·증거·검증 기록을 파일로 외재화하고 새 세션 복구 가능 확인 — **③ Harness-1 패턴(절감 아님)**
- [ ] 비밀값 비노출
- [ ] 작업 완료 후 최종 응답 맨 끝 푸터 1회: RTK·Headroom **각각** 절감 + 작업 도구는 사용 여부만

## Cross-Agent Registration (참고)

동일 스킬이 네 환경에 등록된다: Claude `~/.claude/skills/token-saver/` · Codex `~/.codex/skills/token-saver/`(+`agents/openai.yaml`) · Antigravity `~/.gemini/antigravity/skills/token-saver/`(+ `~/.gemini/commands/token_saver.toml`) · hermes-agent `~/.hermes/skills/software-development/token-saver/`. `scripts/weekly_report.py` 동봉. 어느 환경에서든 위 ①/② 구분, 주간 리포트, 푸터 규칙은 동일하다.
