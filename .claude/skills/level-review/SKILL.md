---
name: level-review
description: (스텁) 퀀트 학습 자료를 학습자·실무자 두 페르소나로 교차 검토하는 워크플로. 한 편 또는 여러 편을 받아 두 에이전트의 발견을 종합해 우선순위 패치 가이드를 산출한다. network의 level-review 스킬을 퀀트 도메인 경로(content/, lab/notebooks/)로 각색할 자리.
---

# Level Review (스텁)

> 🟡 골격. `personal/network/.claude/skills/level-review/SKILL.md`를 이 도메인 레이아웃으로 각색해 구체화한다.

## 작동 모드 (의도)

| 모드 | 호출 |
|---|---|
| 단일 | `/level-review statistics/01_가설검정` |
| 다수 | `/level-review trading/04_백테스트 statistics/04_시계열` |
| 자동 | `/level-review` (최근 수정분 자동 탐지) |

## 이 도메인에 맞게 바꿀 것 (network 대비 차이)

- 입력 매핑: network의 `content/<slug>.mdx`(플랫) 대신 **`content/{statistics,trading}/<slug>.md` + 짝 `lab/notebooks/.../<slug>.ipynb`**.
- 추출: mdx의 JSX placeholder 처리 대신, **노트북은 마크다운 셀 + 코드 셀 분리 추출**(코드는 placeholder).
- 페르소나: `quant-learner-reviewer`, `quant-senior-reviewer`.
- 산출물: `_workspace/<run_id>/review_<slug>.md`, `patch_guide.md`.

## Phase (network 구조 재사용)

1. 입력 정규화 (slug → content/ + lab/notebooks/ 경로)
2. 페르소나 × 편 병렬 발사
3. 교차 종합 (P0: 학습자 막힘 + 실무자 결함 / P1: 실무자만 / P2: 학습자만)
4. 사용자 보고

> 구체화 전까지는 `Agent` 도구로 두 stub 에이전트를 직접 호출하거나, 수동으로 두 관점 검토를 돌린다.
