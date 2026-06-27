# 콘텐츠 생성 워크플로 (골격)

퀀트(통계+트레이딩) 학습 자료를 만들고 검증하는 흐름. `personal/network/WORKFLOW.md`의 축약 골격이며, 콘텐츠가 쌓이면 점진적으로 살을 붙인다.

> 상태: 🟡 골격. agents/skills/hooks는 스텁이다. 실제 콘텐츠 몇 편이 쌓인 뒤 network 수준으로 구체화한다.

## 자산 맵

| 위치 | 역할 |
|---|---|
| `content/{statistics,trading}/NN_*.md` | 이론 원본 (마크다운) |
| `lab/notebooks/{statistics,trading}/NN_*.ipynb` | 실습 (주피터, 위→아래 실행) |
| `lab/shared/data.py` | 가격 데이터 로더 (캐시 포함) |
| `_templates/` | 새 노트/노트북 시작 템플릿 |
| `.claude/agents/quant-learner-reviewer.md` | 중급 학습자 1인칭 막힘 진단 (스텁) |
| `.claude/agents/quant-senior-reviewer.md` | 퀀트 실무자 사실·함정 검증 (스텁) |
| `.claude/skills/level-review/SKILL.md` | `/level-review`: 페이지 교차 검토 (스텁) |
| `.claude/hooks/forbid-em-dash.py` | PreToolUse: 산문 내 ` — ` 차단 (가동) |
| `_workspace/<run_id>/` | 리뷰·추출본·patch_guide (gitignored) |

## 페이지 단위 사이클 (의도)

```
1. 작성    _templates/ 복사 → content/ 이론 + lab/notebooks/ 실습 짝으로
2. 자체검증 노트북 Run-All 통과 (셀 순서 의존 없음), 함정 체크리스트 점검
3. 교차검토 /level-review <slug> → 학습자·실무자 두 페르소나 (구체화 예정)
4. 패치    _workspace/<run_id>/patch_guide.md 우선순위대로 반영
```

## 퀀트 도메인 특화 검증 포인트 (network에는 없는 것)

콘텐츠 리뷰 시 반드시 본다:

- **룩어헤드 바이어스**: 미래 정보가 신호 생성에 샜는가
- **과최적화**: 파라미터를 테스트셋에 맞췄는가 (walk-forward 했는가)
- **생존 편향**: 상장폐지 종목이 표본에서 빠졌는가
- **거래비용·슬리피지**: 수익률에서 빠졌는가
- **다중검정**: 여러 전략·파라미터를 돌리고 best만 보고하는가
- **통계 전제**: 정규성·정상성 가정을 검정 없이 썼는가

## TODO (network 수준으로 올릴 때)

- [ ] agents 페르소나 구체화 (학습자가 아는 것/모르는 것 목록)
- [ ] level-review 스킬에 실제 추출·병렬발사·종합 로직
- [ ] em-dash-audit / review-reminder Stop hook (content/ + lab/ 경로 기준)
- [ ] 노트북 Run-All CI 검증 hook
