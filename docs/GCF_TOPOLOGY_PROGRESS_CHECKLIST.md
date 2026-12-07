# GCF Topology & Remediation — Progress Checklist

> **기준:** 2026-12-07 · 기존 `docs/GCF_VALIDATION_MASTER_STATUS.md` 감사 기록과 현재 대화에서 확인한 작업 결과를 분리해 정리.
>
> **체크 원칙:** `[x]` = 해당 단계의 **명시한 범위** 완료 / `[ ]` = 아직 완료 검증 전. '수정 작성', '테스트', '커밋/통합'은 서로 다른 단계다.
>
> **주의:** 공유된 마스터 문서 텍스트는 중간 부분에서 시작하는 **부분 발췌본**이다. 이 체크리스트를 마스터 원문 전체 대신 덮어쓰지 말 것.

## 1. 전체 진행 현황

| Phase | Topology discovery / audit | Remediation / closure | 다음 관문 |
|---|---|---|---|
| 0 — Core Execution Contract | [x] 1차 감사 | [ ] 전체 검증 종결 확인 | 최신 코드 기준 재확인 |
| 1 — Temporal Integrity / Provenance | [x] 1차 감사 | [ ] 전체 검증 종결 확인 | point-in-time 검증 근거 확인 |
| 2 — Decision Lineage | [x] 발견 감사 종료 | [ ] 재검증 중 | P2-001 재개방, P2-006 미완료 |
| 3 — F18 Allocation | [x] 발견 감사 종료 | [ ] | P3-001 sector cap 수정·테스트 |
| 4 — Signal Semantics | [x] 발견 감사 종료 | [ ] | P4-001 정책 결정, P4-002/003 문서화 |
| 5+ — Architecture/Execution/Backtest 등 | [ ] | [ ] | 선행 무결성 문제 해결 후 착수 |

**중요:** '감사 완료'는 '모든 문제가 해결됨'이라는 뜻이 아님.

## 2. Phase 2 — Findings

### P2-001 — SEW / F15 exposure authority
- [x] 기존 SEW/F15 중복 권한 발견 및 1차 수정 (`03a647ce`, `398e5c71`, `a85fae57`)
- [x] **추가 경로 발견:** 살아 있는 `filters/decision_layer.py`에서 SEW/Event/Tactical/Recovery가 exposure 재계산
- [x] 구 Codespace에서 `FINAL_DECISION["exposure"]`를 upstream `RECOMMENDED_EXPOSURE`에 묶는 **미커밋 패치 작성**
- [x] 최소 regression 테스트 2/2 통과 (`tests/test_final_decision_exposure_authority.py`)
- [ ] downstream `scenario_layer.py`, `pm_final_brief.py`, `generate_report.py` 통합 경로와 action/exposure 표현 일치 검증
- [ ] 최신 `main`과 병합 후 전체 regression, 최종 문서화 및 closure

### P2-002 — Exposure lineage
- [x] F15 raw → Geo adjusted → F18 consumed 구분 (`9bf1fc83`)
- [x] 관련 regression 확인

### P2-003 — SEW_STATUS 의미 충돌
- [x] `SEW_STATUS` vs `FILTER15_EXPOSURE_CONTROL_STATUS` 분리 (`ae3296cc`)
- [x] historical reconstruction 및 관련 regression 확인

### P2-004 — Positioning missingness
- [x] 실패한 positioning retrieval을 0으로 위장하지 않음 (`6dc24eb0`)
- [x] Producer/report attachment 기본 회귀 테스트 통과
- [ ] 모든 downstream 결측 정책의 통합 검증 (P2-006과 연계)

### P2-005 — Flow persistence
- [x] 실행 횟수가 아닌 서로 다른 observation date 기준으로 수정 (`1a8bed59`)
- [x] 4개 회귀 테스트 통과

### P2-006 — Missing-value semantics (**진행 중**)
- [x] 정책: 부가 신호 결측은 `None` + 관련 조건 skip, 필수 F13→F15 `RISK_BUDGET` 결측은 fail-closed
- [x] 구 Codespace에서 F13 / F14 / F15 / Institutional Flow / Pseudo Gamma / FINAL_ACTION 수정 작성
- [x] 구 Codespace에서 `generate_report.py` Gamma/CTA default 수정 작성
- [x] 구 Codespace에서 `executive_layer.py` POS_Z default 수정 작성
- [x] 구 Codespace에서 `decision_layer.py` exposure fallback/authority 수정 작성
- [x] F14 테스트 2/2, Final Decision 테스트 2/2 당시 통과
- [ ] `fetch_positioning_data.py` producer Gamma=1.0 / CTA=0.0 fallback 검사
- [ ] `monitor_sew.py` 결측 fallback/alert 품질 검사
- [ ] `rebuild_positioning_backtest.py` historical-only 여부 및 synthetic history 분리
- [ ] `scenario_layer.py`의 exposure fallback 50 검사
- [ ] 숫자 기본값 잔존 검색 및 Production/Research 분류
- [ ] 통합 regression / end-to-end decision-lineage test
- [ ] `docs/GCF_VALIDATION_MASTER_STATUS.md`에 remediation evidence 추가
- [ ] 변경사항 연구 브랜치 커밋 및 최신 main과 안전하게 통합

## 3. Phase 3 — Allocation

### P3-001 — Residual redistribution can breach sector caps
- [x] cap 적용 후 residual reallocation이 cap을 넘길 수 있다는 경로 확인
- [ ] cap-after-redistribution 정책 결정 (남는 금액은 cash 또는 잔여 capacity로만 배분)
- [ ] 구현 및 sector-cap invariant regression
- [ ] 최신 Rank3D cash recovery와 결합 회귀 테스트

## 4. Phase 4 — Signal Semantics

### P4-001 — Institutional Flow family 중복 가산
- [x] `flow_gamma_tilt`, `flow_continuity_tilt`, `flow_regime_tilt`의 중첩 확인
- [x] SEW를 core flow score에서 제거한 별도 remediation 완료 (`c9a99ea9`)
- [ ] flow-family cap/hierarchy/independence 정책 결정 및 검증

### P4-002 — REAL_RATE / US10Y overlap
- [x] 부분 중복 및 기존 1.0 / 0.5 가중치 확인
- [ ] 독립 기여와 정책 정당화 검증·문서화

### P4-003 — FCI comment/runtime mismatch
- [x] 주석과 실제 점수 구성 불일치 확인
- [ ] 실사용 모델 설명 주석/문서 정정 (FCI를 임의로 추가하지 않음)

## 5. Codespaces 복구·통합 게이트 (**현재 최우선**)

- [x] 구 Codespace 발견: `main` HEAD `1a8bed59`, P2-006 미커밋 변경 및 테스트 2개 보존
- [x] 구 Codespace에서 `research/p2-006-recovery-20261207` 브랜치 생성
- [ ] **구 Codespace의 미커밋 파일을 테스트한 뒤 연구 브랜치에 커밋** (브랜치 생성만으로 백업 완료 아님)
- [x] 신규 Codespace에서 12/03 Rank3D 복구 HEAD `c523fc28` 확인
- [ ] 연구 브랜치 보존 후 원격 최신 `main` 갱신 및 충돌 검사
- [ ] 통합 테스트 (report/portfolio/Rank3D/SEW/decision)
- [ ] 마스터 문서 상태 갱신 및 승인 후 main 반영

## 6. 다음 한 단계

**먼저 구 Codespace에서 연구 작업을 보존한다.** 수정 4개 파일 + 새 회귀 테스트 2개를 검증하고 연구 브랜치에 커밋한다. 그 전에는 `git pull`, `reset`, `clean`, `push main` 금지.

---

### 상태 갱신 규칙

- 수정만 작성: **수정 작성** 칸 `[x]`, **통합 검증/완료** 칸 `[ ]`
- 테스트 통과: 테스트 칸 `[x]` + 테스트 명령/결과를 마스터 로그에 기록
- 최신 `main`에 통합: 별도 통합 칸 `[x]`
- 신규 문제 발견 시 기존 완료를 조용히 뒤집지 말고 **새 발견 + 재개방 이유** 기록
