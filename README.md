# 🪙 token-saver

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Platforms](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)
![Agents](https://img.shields.io/badge/agents-Claude%20%C2%B7%20Codex%20%C2%B7%20Antigravity%20%C2%B7%20hermes-8A2BE2)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-orange)
![Token savings](https://img.shields.io/badge/RTK%20%2B%20Headroom-60--95%25%20fewer%20tokens-brightgreen)

**여섯 개의 토큰 절약 도구(RTK · Headroom · omo · UltraWork · lazycodex · Superpowers)를 하나의 스킬로 묶어, 어떤 작업이든 토큰/컨텍스트 사용량을 최소화하고, 응답 끝마다 RTK·Headroom이 절약한 토큰을 각각 보고하는 크로스 에이전트(Agent Skill) 스킬.**

Claude Code · OpenAI Codex CLI · Google Antigravity · hermes-agent 어디서나 동일하게 동작합니다. (Agent Skills 오픈 표준 = `SKILL.md` 폴더)

> 영어 요약은 맨 아래 [English](#english) 참고.

## 🎬 데모

![token-saver demo](assets/demo.svg)

> 실측 예: RTK 누적 **112,145 tok 절감(21.6%)** · Headroom 한 요청에서 **92,232 tok 압축(75.4%)**. 수치는 `rtk gain` / `headroom perf` 실측이며, 데이터가 없으면 `used=no`로 정직하게 표시합니다.

---

## ✨ 한눈에

- **무엇을 하나?** 큰 출력·로그·리서치·멀티에이전트 작업에서 토큰을 아끼도록 6개 계층을 자동으로 활용하고, **응답 맨 끝에 "절약한 토큰"을 RTK/Headroom 각각 실측으로** 붙여줍니다.
- **왜?** 토큰 비용 절감 + 대화 세션 컨텍스트 한도(Limit) 예방.
- **정직성 원칙:** 절감 수치는 `rtk gain` / `headroom perf` **실측만** 보고합니다. 데이터가 없으면 추정하지 않고 `used=no`로 표기합니다.

## 🎯 핵심 기능 2가지

1. **응답마다 절약 토큰 푸터** — 모든 응답 맨 끝에 RTK와 Headroom이 각각 절약한 토큰을 보고.
2. **세션 기반 주간 리포트** — 매주 월요일 첫 실행 1회, 지난 한 주의 RTK·Headroom 절감 합계를 정리(별도 OS 스케줄러/크론 불필요).

---

## 🧩 여섯 계층

| # | 계층 | 역할(토큰 절감 방식) | 공식 저장소 |
|---|------|----------------------|-------------|
| 1 | **RTK** (Rust Token Killer) | 셸 명령 출력을 실행 시점에 필터·압축 (60~90%↓) | https://github.com/rtk-ai/rtk |
| 2 | **Headroom** | 도구 출력·로그·파일·RAG·히스토리를 LLM 투입 전 압축 (60~95%↓) | https://github.com/chopratejas/headroom |
| 3 | **omo** (oh-my-openagent) | 멀티에이전트 하네스 — 무거운 작업을 병렬 서브에이전트로 분리 | https://github.com/code-yeongyu/oh-my-openagent |
| 4 | **ulw** (UltraWork) | `/ulw` 한 명령으로 작업을 전문 에이전트 계층에 자동 라우팅 | npm: `ultrawork-sanguo` |
| 5 | **lazycode** (lazycodex) | omo의 Codex Light — LSP/AST 지연 탐색으로 파일 통독 회피 | https://github.com/code-yeongyu/lazycodex |
| 6 | **Superpowers** | brainstorm/plan/execute 방법론으로 낭비 탐색 토큰 절감 | https://github.com/obra/superpowers |

> 역할 분담: **RTK = 출력 경계**, **Headroom = 컨텍스트/에이전트 간 전달 경계**, **omo/ulw/lazycode = 작업 분배**, **Superpowers = 작업 방법론**.

---

## 🚀 빠른 설치

```bash
git clone https://github.com/formin/token-saver.git
cd token-saver
```

**Windows (PowerShell):**
```powershell
./install/install.ps1
```

**macOS / Linux:**
```bash
bash ./install/install.sh
```

설치 스크립트는 `SKILL.md` 와 `scripts/weekly_report.py` 를 아래 4개 에이전트 위치에 복사하고, Codex용 `agents/openai.yaml` 과 Antigravity용 `commands/token_saver.toml` 도 함께 배치합니다. (설치는 **추가(additive)** 이며, 도구 설정을 덮어쓰지 않습니다.)

### 수동 설치 경로 (에이전트별)

| 에이전트 | 위치 | 추가 파일 |
|---|---|---|
| **Claude Code** | `~/.claude/skills/token-saver/SKILL.md` | `scripts/weekly_report.py` |
| **Codex CLI** | `~/.codex/skills/token-saver/SKILL.md` | `agents/openai.yaml`, `scripts/` |
| **Antigravity** | `~/.gemini/antigravity/skills/token-saver/SKILL.md` | `~/.gemini/commands/token_saver.toml`, `scripts/` |
| **hermes-agent** | `~/.hermes/skills/software-development/token-saver/SKILL.md` | `scripts/` |

> 새 스킬은 보통 **새 에이전트 세션부터** 인식됩니다(스킬 로더 캐시).

---

## 🛠️ 사용법

| 에이전트 | 호출 |
|---|---|
| Claude Code | `/token-saver` 또는 "토큰 절약 모드로 …" |
| Codex CLI | `$token-saver` |
| Antigravity | `/token_saver` |
| hermes-agent | `token-saver` (다음 세션) |

명시적으로 호출하지 않아도, "토큰 아껴서", "컨텍스트 최적화", "절약된 토큰 보고" 같은 맥락이면 자동 트리거됩니다.

---

## 📊 출력 예시

**응답마다 붙는 푸터** (실제 수치 예):
```
🪙 Token Saver 리포트 (절약된 토큰)
- RTK:      used=yes — saved ≈ 112,145 tok (21.6%) · via rtk gain
- Headroom: used=no  — 활성: headroom proxy 또는 headroom mcp install
- 오케스트레이션: ulw/omo=available, lazycode=available(WSL), superpowers=installed
```

**주간 리포트** (매주 월요일 첫 실행 1회):
```
📅 주간 토큰 절약 리포트 — 2026-W23 (매주 월요일 / 지난 한 주 누적)
- RTK: 2026-06-01~2026-06-07 · saved ≈ 112,145 tok (21.6%) · cmds=360 · via rtk gain --weekly
- Headroom: used=no (proxy 미라우팅) — 활성: headroom proxy + base URL 라우팅
```

수동으로 주간 리포트를 보려면:
```bash
python scripts/weekly_report.py --force   # 강제 출력
python scripts/weekly_report.py --check   # 출력 예정 여부(JSON)만 점검
```

---

## ⚙️ RTK · Headroom 활성화와 측정

토큰 절감 수치는 RTK와 Headroom이 실제로 동작할 때만 나옵니다.

**RTK**
```bash
rtk init -g --codex          # Codex 연동(AGENTS.md + RTK.md)
rtk init -g --agent hermes   # hermes-agent 연동
rtk init --agent antigravity # Antigravity(프로젝트 스코프)
rtk gain --format json       # 절감 측정(tokens_saved / savings_percent)
rtk gain --weekly            # 주간 절감
```

**Headroom**
```bash
pip install headroom-ai
headroom proxy               # 최적화 프록시 시작(127.0.0.1:8787)
#  → 에이전트를 프록시로 라우팅:
#    Claude:  ANTHROPIC_BASE_URL=http://127.0.0.1:8787 claude
#    Codex 등: OPENAI_BASE_URL=http://127.0.0.1:8787/v1 <tool>
headroom mcp install         # (대안) 온디맨드 MCP 도구: headroom_compress/retrieve/stats
headroom perf --hours 168    # 최근 7일 절감 측정
```

> Headroom은 프록시로 **트래픽이 흐를 때만** `~/.headroom/logs` 에 절감을 기록합니다. 라우팅 전에는 푸터에 정직하게 `used=no`로 표시됩니다. 또한 Headroom은 **최신이 아닌 과거(stale) 도구 출력**을 압축합니다(가장 최근 출력은 보존).
>
> **Windows + WSL 사용 시:** `headroom` 이 WSL을 통해 실행되면, `~/.wslconfig` 에 `[wsl2]\nnetworkingMode=mirrored` 를 넣고 `wsl --shutdown` 후 재시작해야 Windows 에이전트가 `127.0.0.1:8787` 로 닿습니다(WSL VM이 떠 있는 동안). 영구 서비스는 `headroom install apply --preset persistent-service` + `loginctl enable-linger <user>`.

---

## 🔒 안전 · 정직성 원칙

- **비밀값 비노출:** API 키·토큰·서비스계정 JSON·GPS 원문은 출력/압축/푸터 어디에도 원문으로 넣지 않습니다.
- **추정 금지:** 절감량은 `rtk gain` / `headroom perf`(또는 `headroom_stats`) 실측만. 데이터 없으면 `used=no`.
- **가역·로컬:** RTK/Headroom은 로컬에서 동작하며 원본을 외부로 보내지 않고 필요 시 복원합니다.
- **폴백:** 도구 미설치/실행 불가 시 멈추지 않고 발췌·요약으로 진행하고, 푸터에 한 줄 사유를 남깁니다.

## 📁 디렉터리 구조

```
token-saver/
├── README.md                 # 이 문서
├── LICENSE                   # MIT
├── SKILL.md                  # 스킬 본문(Claude/Codex/Antigravity/hermes 공통)
├── agents/openai.yaml        # Codex interface(표시명/요약/기본 프롬프트)
├── commands/token_saver.toml # Antigravity/Gemini 슬래시 커맨드
├── scripts/weekly_report.py  # 세션 기반 주간 리포트(stdlib만 사용)
└── install/
    ├── install.ps1           # Windows 설치
    └── install.sh            # macOS/Linux 설치
```

## 🙏 크레딧

이 스킬은 다음 오픈소스 도구들을 오케스트레이션합니다:
[RTK](https://github.com/rtk-ai/rtk) · [Headroom](https://github.com/chopratejas/headroom) · [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) · [lazycodex](https://github.com/code-yeongyu/lazycodex) · [UltraWork(ultrawork-sanguo)](https://www.npmjs.com/package/ultrawork-sanguo) · [Superpowers](https://github.com/obra/superpowers). 각 도구의 라이선스/문서를 따르세요.

## 📜 License

MIT — see [LICENSE](LICENSE).

---

## English

**token-saver** is a cross-agent [Agent Skill](https://github.com/anthropics/skills) that orchestrates six token-saving tools — **RTK, Headroom, omo, UltraWork (ulw), lazycodex, Superpowers** — to minimize token/context usage on any task, and appends a footer reporting **how many tokens RTK and Headroom each saved** (measured, never estimated). It also emits a **weekly summary on the first Monday run** of each ISO week — no cron needed.

Works identically in **Claude Code, OpenAI Codex CLI, Google Antigravity, and hermes-agent** (drop-in `SKILL.md`).

**Install:** `git clone https://github.com/formin/token-saver && cd token-saver` then `./install/install.ps1` (Windows) or `bash ./install/install.sh` (macOS/Linux). The installer copies the skill into all four agents' skill folders.

**Use:** `/token-saver` (Claude), `$token-saver` (Codex), `/token_saver` (Antigravity), `token-saver` (hermes) — or just ask to "save tokens" on a heavy task.

Savings come from real measurements: `rtk gain --format json` (RTK) and `headroom perf` (Headroom, once its proxy is routed). When a tool isn't active, the footer honestly says `used=no`. Secrets are never compressed or printed. MIT licensed.
