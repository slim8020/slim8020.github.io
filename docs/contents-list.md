# 노른자랩 블로그 콘텐츠 목차

- 대상: [blog.noleunja.com](https://blog.noleunja.com)
- 작성일: 2026-12-22
- 상태: 138편 전체 발행 · 개념·설계 안내 (실제 구현·실험 결과와 구분)
- 발행 기록: 2026-12-22 · 138편 게시. 우선순위 후속 11편을 먼저 발행하고 나머지는 카테고리·번호 순서로 진행한다. 공식 출처를 대조한 개념·설계 안내이며 가상 사례·적용 제안을 포함한다.
- 구성: 6개 카테고리, 총 138개 포스트 (게시 138개, 미발행 기획 0개; 기존 120개 유지 및 18개 추가)
- ✅: 발행한 글. 제목 링크로 공개 페이지를 확인할 수 있다.
- 각 포스트 옆 경험·대화 근거: 실제 경험, 관찰, 결정, 고민, 가상 훈련, 관련 검토를 구분한다. 날짜는 2026년 대화 기준이며, 직접 경험이 확인되지 않은 주제는 명시한다. 과거 대화의 요지이며 직접 인용이 아니다. 관련 고민은 직접 수행 실적이 아니므로 집필 시 구분한다.

## 기획 방향

소프트웨어 품질 엔지니어링 전문 지식 플랫폼을 지향한다. 기본 개념부터 실무 적용과 조직의 품질 문제 해결까지 단계적으로 다룬다.

## 1. 품질 전략·프로세스

기업의 품질 체계 구축과 의사결정에 관한 영역.

| 번호 | 포스트 제목 | 집필에 포함할 경험·대화 근거 |
|---|---|---|
| 1.01 | [소프트웨어 품질은 누구의 어떤 필요로 판단할까?](https://blog.noleunja.com/articles/software-quality-as-stakeholder-needs/) ✅ | 경험 (11/01): QA 체계가 없던 웹 에이전시에서 테스트 계획·설계·수행 프로세스를 만들고 교육했다. 제품의 품질과 검증 활동의 차이를 자신의 경력 전환 경험으로 설명. |
| 1.02 | [QA·QC·Testing·QE를 업무와 책임으로 구분하기](https://blog.noleunja.com/articles/qa-qc-testing-qe-responsibilities/) ✅ | 경험 (11/01): 개발실 리드 이후 QA 업무로 전환하여 직접 프로세스를 구축했다. 개발, 관리, 테스트 수행, 품질 체계 설계의 역할 차이를 비교. |
| 1.03 | [SDLC 단계마다 품질 질문과 증거를 연결하는 방법](https://blog.noleunja.com/articles/quality-across-software-lifecycle/) ✅ | 결정 (12/04): 전체 구현 계획→단계별 구현→개발자 검증→QA→결함 수정→재검증을 반복하고 핵심 단계는 직접 승인하도록 요구했다. 실제 모든 단계의 운영 성과는 미확인. |
| 1.04 | [품질 목표는 어떻게 테스트 전략이 되는가?](https://blog.noleunja.com/articles/quality-starts-with-risk/) ✅ | 경험 (11/01): QA가 없던 조직에서 계획·설계·수행 시점과 절차를 정했다. 품질 목표를 정량화한 실제 프로젝트 사례는 추가 확인. |
| 1.05 | [소프트웨어 품질 비용을 의사결정에 사용하는 방법](https://blog.noleunja.com/articles/cost-of-quality-decision-model/) ✅ | 가상 훈련 (10/29): 반복 수동 테스트와 자동화 구축 비용을 비교하는 도입 협상을 연습했다. 당시 숫자는 가상 조건이며 실제 비용 절감 실적은 미확인. |
| 1.06 | [리스크 기반 품질 관리](https://blog.noleunja.com/articles/risk-based-quality-management/) ✅ | 경험 (11/16): Jira 사용을 유도하고 이슈 데이터를 기반으로 프로젝트 위험을 분석하는 사이트를 제작 중이었다. 위험 지표의 예측력은 미검증. |
| 1.07 | [요구사항의 품질을 검토하는 질문과 예시](https://blog.noleunja.com/articles/reviewing-requirement-quality/) ✅ | 관찰·고민 (12/16, 12/18): 도메인 이해가 품질에 중요하다고 보았고 AI 개발에서 Validation 수요가 많다고 관찰했다. 요구사항 자체의 적합성을 검토하는 관점으로 연결. |
| 1.08 | [Verification과 Validation은 무엇을 다르게 묻는가?](https://blog.noleunja.com/articles/verification-and-validation-in-context/) ✅ | 관찰 (12/18): AI 개발 현장에서 코드 버그 탐색보다 Validation을 요구하는 경우가 많다고 말했다. 산업 전체 추세로 일반화하지 말 것. |
| 1.09 | [테스트 전략과 계획을 연결하는 최소 문서](https://blog.noleunja.com/articles/test-strategy-and-plan-design/) ✅ | 경험·결정 (11/01, 12/04): QA 기본 프로세스 구축 및 단계별 테스트 계획·승인·중간 확인을 요구했다. 실제 산출물의 상세 내용은 공개 전 확인. |
| 1.10 | [품질 게이트를 통과 조건과 예외 절차로 설계하기](https://blog.noleunja.com/articles/designing-quality-gates/) ✅ | 결정 (12/04): 단계별 구현 결과와 문서를 직접 확인하고 핵심 단계는 승인하도록 요구했다. 자동 배포 차단 기준이나 실측 통과율은 미확인. |
| 1.11 | [결함을 발견부터 재확인까지 관리하는 흐름](https://blog.noleunja.com/articles/defect-management-workflow/) ✅ | 관련 경험 (11/01, 12/04): QA 프로세스를 구축하고 개발자 검증→QA→수정→재검증의 반복을 요구했다. 특정 결함 관리 체계의 운영 수치는 미확인. |
| 1.12 | [품질 지표와 KPI를 분모·행동·한계로 설계하기](https://blog.noleunja.com/articles/quality-metrics-and-kpi-definition/) ✅ | 경험 (11/16): Jira 기반 분석 사이트로 데이터 활용 가치를 결과로 보여주려 했다. KPI별 정의·측정 결과는 미확인. |
| 1.13 | [Shift Left와 Shift Right를 하나의 피드백 흐름으로 설계하기](https://blog.noleunja.com/articles/shift-left-and-shift-right-quality/) ✅ | 결정 (12/04): 최종 테스트에만 의존하지 않고 구현 중간부터 QA와 확인을 반복하도록 요구했다. 운영 이후 Shift Right 실무 적용 경험은 미확인. |
| 1.14 | [애자일 팀에서 품질을 반복 안에 포함하는 방법](https://blog.noleunja.com/articles/quality-management-in-agile-teams/) ✅ | 관련 결정 (12/04): 구현 계획을 단계화하고 중간 검증·재검증을 반복하는 방식을 원했다. Scrum 등 특정 애자일 프레임워크 운영 사례는 미확인. |
| 1.15 | [프로젝트 도메인을 빠르게 이해하는 방법](https://blog.noleunja.com/articles/understand-project-domain/) ✅ | 고민 (12/16): 초음파 진단기·SI·건설 등 낯선 산업을 최대 1~2주 내 깊게 이해하려는 방법을 질문했다. 기간은 목표이지 달성 실적이 아니다. |
| 1.16 | [QA 조직의 역할과 책임을 빈칸 없이 설계하기](https://blog.noleunja.com/articles/quality-team-roles-and-accountability/) ✅ | 경험 (11/01): 최대 약 20명 규모 개발실 리드 경험이 있고 QA 전환 후 품질 프로세스 수립·교육을 수행했다. 조직별 권한·책임 설계 세부 사례는 추가 확인. |
| 1.17 | [TMMi를 품질 성숙도 개선에 참고하는 방법](https://blog.noleunja.com/articles/understanding-tmmi-for-improvement/) ✅ | 고민 (12/18): TMMi와 ISTQB 필요성 및 AI 시대 자격증 가치 변화를 질문했다. TMMi 도입·심사 경험은 미확인. |
| 1.18 | [소프트웨어 품질 감사와 정보시스템 감리의 범위 구분](https://blog.noleunja.com/articles/quality-audit-and-information-systems-audit/) ✅ | 고민 (12/18, 12/21): 정보시스템 감리 및 기술사 자격이 품질 전문성과 사업에 도움이 될지 검토했다. 감리 수행 경험은 미확인. |
| 1.19 | [QA 프로세스가 없는 조직의 품질 체계 구축](https://blog.noleunja.com/articles/establish-qa-process/) ✅ | 경험 (11/01): QA와 기본 프로세스가 없던 조직에서 직접 공부하면서 계획·설계·실행 프로세스를 만들고 담당자를 교육했다. 문서 누락 개선 성과는 별도 확인. |
| 1.20 | [경영진에게 품질 활동의 가치를 설명하는 근거](https://blog.noleunja.com/articles/communicating-quality-value-to-leaders/) ✅ | 경험 (11/16): Jira 기반 위험 분석 작업에 대한 부정적 의견을 들었고 결과로 유용성을 증명하려 했다. 설득 성공이나 경제적 효과는 미확인. |
| 1.21 | [Jira 사용 정착: 품질 데이터 수집 전에 확인할 업무 가치](https://blog.noleunja.com/articles/jira-adoption-and-quality-data/) ✅ | 경험 (11/16): Jira 사용을 유도하며 데이터 기반 분석 사이트를 제작했다. 입력 부담과 활용 가치의 관계를 고민하되 제목의 실패 인과는 가설로 취급. |
| 1.22 | [테스트 문서 누락을 줄이기 위한 작은 개선 실험](https://blog.noleunja.com/articles/reducing-missing-test-documentation/) ✅ | 관련 경험 (11/01): QA 프로세스를 직접 만들고 교육했다. 반복 문서 누락의 구체적 사례·빈도·개선 효과는 추가 확인 후 사용. |
| 1.23 | [AI 시대 QA 역량을 자격·도메인·판단으로 나누어 보기](https://blog.noleunja.com/articles/qa-skills-in-ai-era/) ✅ | 경험·고민 (11/01, 12/18, 12/21): 개발·관리·QA 프로세스 구축을 경험하고 TMMi·ISTQB·감리·기술사의 실무 및 사업적 가치를 고민했다. |

### 대화 기반 집필 기획

#### 1.03 · 1.08 · 4.03 — 집필 기획

- **대화에서 나온 문제·관찰:** SDLC 전체에서 품질을 다뤄야 한다는 논의 (12/21), Validation 수요 관찰 (12/18)
- **본문 소목차:** 1) 테스트 단계에 갇힌 QA / 2) 단계별 품질 책임 / 3) Verification/Validation 비교 / 4) 단계별 산출물과 승인 기준
- **사례·검증 계획:** 가상 제품의 SDLC를 따라 놓친 요구사항을 추적

#### 1.15 — 집필 기획

- **대화에서 나온 문제·관찰:** 도메인 이해가 품질의 핵심이며 최대 1~2주 내 파악하고 싶다는 질문 (12/16)
- **본문 소목차:** 1) 도메인 이해가 필요한 이유 / 2) 5~10일 Discovery Sprint / 3) 역할·권한·상태·규칙·예외 모델 / 4) 위험 기반 테스트로 전환
- **사례·검증 계획:** 익명 가상 산업 사례로 도메인 모델 및 리스크 매트릭스 작성; 1~2주는 목표이지 입증된 기간이 아님

#### 1.06 · 1.12 · 6.16 — 집필 기획

- **대화에서 나온 문제·관찰:** Jira 데이터 기반 프로젝트 위험 분석 사이트 구축 (11/16, 12/15)
- **본문 소목차:** 1) 품질 위험과 일정 위험 구분 / 2) 장기 미해결·업무 집중·검증 누락 신호 / 3) 데이터 품질 / 4) 위험 점수와 사람의 판단
- **사례·검증 계획:** 합성 이슈 데이터로 지표 계산; 위험 예측 성능은 실제 검증 필요

#### 1.19 · 1.22 — 집필 기획

- **대화에서 나온 문제·관찰:** 계획·설계·수행·결과 보고의 문서화를 기본 프로세스로 보고 누락 반복을 고민 (11/01)
- **본문 소목차:** 1) 왜 템플릿만 배포하면 실패하는가 / 2) 최소 필수 산출물 / 3) 검토·승인·추적성 / 4) 반복 누락 개선 실험
- **사례·검증 계획:** 익명화한 표준 템플릿과 단계별 완료 조건; 조직 성과 개선 단정 금지

#### 1.21 — 집필 기획

- **대화에서 나온 문제·관찰:** Jira 사용 유도와 분석 결과의 효용을 먼저 증명하려는 논의 (11/16)
- **본문 소목차:** 1) 입력 부담과 데이터 품질 / 2) 도구 사용 강제의 한계 / 3) 필수 데이터 최소화 / 4) 분석 결과를 팀에 환류
- **사례·검증 계획:** 도입 전후 입력 누락률·활용률을 측정하는 설계

#### 1.16 · 1.17 · 1.18 · 1.23 — 집필 기획

- **대화에서 나온 문제·관찰:** QA 조직 리드, ISTQB/TMMi, 감리·기술사 가치 고민 (11/01, 12/18, 12/21)
- **본문 소목차:** 1) 테스터와 품질 엔지니어 역할 / 2) 조직 성숙도와 역량 / 3) 자격과 실무 능력 구분 / 4) 채용·교육 평가 기준
- **사례·검증 계획:** 역량 매트릭스와 모의 과제; 채용·시장 효과는 별도 조사

## 2. 방법론·기법

소프트웨어를 체계적으로 검증하기 위한 이론과 실무 기술.

| 번호 | 포스트 제목 | 집필에 포함할 경험·대화 근거 |
|---|---|---|
| 2.01 | [소프트웨어 테스트 기본 원칙을 계획에 적용하기](https://blog.noleunja.com/articles/principles-of-software-testing/) ✅ | 관련 경험 (11/01): QA 프로세스를 새로 구축하고 담당자를 교육했다. 테스트 기본 원칙별 적용 사례는 추가 확인. |
| 2.02 | [테스트 레벨과 유형을 두 축으로 구분하기](https://blog.noleunja.com/articles/test-levels-and-types/) ✅ | 관련 결정 (12/04): 구현 단계별 개발자 검증과 QA, 수정 후 재검증을 요구했다. 단위·통합·시스템·인수 테스트별 직접 사례는 미확인. |
| 2.03 | [테스트 분석과 설계: 무엇을 볼지와 어떻게 볼지](https://blog.noleunja.com/articles/test-analysis-versus-test-design/) ✅ | 경험·결정 (11/01, 12/04): 계획·설계 프로세스를 구축하고 단계별 테스트 산출물의 확인·승인을 요구했다. |
| 2.04 | [테스트 시나리오와 케이스를 목적에 맞게 나누기](https://blog.noleunja.com/articles/test-scenarios-and-test-cases/) ✅ | 가상 훈련 (10/29): 100개 케이스 중 반복 30개와 우선 자동화 10개를 가정해 도입을 논의했다. 실제 테스트 케이스와 수치는 별개. |
| 2.05 | [동등 분할: 같은 처리를 기대하는 입력을 나누기](https://blog.noleunja.com/articles/equivalence-partitioning-with-business-rules/) ✅ | 직접 경험 미확인. 관련 고민 (12/16): 도메인 규칙을 빠르게 파악하고 싶었다. 동등 분할 적용 사례는 추가 확인하고 없으면 가상 규칙으로 설명. |
| 2.06 | [경계값 분석: 포함 여부와 바로 옆 값을 확인하기](https://blog.noleunja.com/articles/boundary-value-analysis-for-integer-rules/) ✅ | 직접 경험 미확인. 관련 고민 (12/16): 산업별 도메인 이해와 품질을 연결했다. 실제 경계값 결함 발견 사례를 추가 확인. |
| 2.07 | [결정 테이블로 조건 조합과 결과를 검토하기](https://blog.noleunja.com/articles/decision-table-testing-for-rules/) ✅ | 직접 경험 미확인. 관련 고민 (12/16): 도메인 지식 습득 방법을 탐색했다. 결정 테이블 적용 사례는 별도 확보. |
| 2.08 | [상태 전이 테스트로 순서와 금지 행동을 확인하기](https://blog.noleunja.com/articles/state-transition-testing/) ✅ | 직접 경험 미확인. 관련 결정 (12/10): 에이전트 업무를 사용자 흐름 단위로 바꿨다. 상태 전이 모델을 실제로 적용했다는 뜻은 아님. |
| 2.09 | [페어와이즈 테스트: 줄인 조합이 무엇을 포함하는가?](https://blog.noleunja.com/articles/pairwise-testing-and-combination-coverage/) ✅ | 직접 경험 미확인. 페어와이즈를 사용한 대화 사례는 찾지 못했다. 가상 기기·OS 조합으로 기법을 설명하거나 실제 적용 후 기록. |
| 2.10 | [유스케이스 기반 테스트에서 기본·대안 흐름을 찾기](https://blog.noleunja.com/articles/use-case-based-testing/) ✅ | 관련 결정 (12/10): 담당 에이전트별 순차 작업에서 사용자 흐름 단위 일괄 작업으로 운영을 바꿨다. 이를 유스케이스 중심 테스트 설계의 동기로 연결. |
| 2.11 | [탐색적 테스트 세션을 질문과 기록으로 설계하기](https://blog.noleunja.com/articles/exploratory-testing-session-design/) ✅ | 직접 경험 미확인. 탐색적 테스트 세션을 실제 수행한 구체적 대화 근거는 없다. 기존 테스트 프로세스 구축 경험에서 탐색의 필요성을 논의할 수 있다. |
| 2.12 | [모델 기반 테스트를 도입하기 전에 정할 것](https://blog.noleunja.com/articles/model-based-testing-planning/) ✅ | 직접 경험 미확인. 도메인 이해 고민 (12/16)과 온톨로지 모델링 질문 (12/21)을 배경으로 활용하되 모델 기반 테스트 실적은 주장하지 않는다. |
| 2.13 | [오류 추정과 체크리스트를 함께 사용하는 방법](https://blog.noleunja.com/articles/error-guessing-and-checklist-testing/) ✅ | 관련 경험 (11/01): QA 담당자를 교육하고 테스트 계획·설계·실행 체계를 구축했다. 오류 추정·체크리스트로 발견한 결함은 추가 확인. |
| 2.14 | [테스트 오라클: 기대 결과의 근거를 어디에서 찾을까?](https://blog.noleunja.com/articles/test-oracles-and-expected-results/) ✅ | 관련 결정 (12/04, 12/18): 단계별 결과 직접 확인·승인 요구와 Validation 수요 관찰. 정답 기준과 실제 결과를 독립적으로 확인하는 이유를 설명. |
| 2.15 | [테스트 커버리지의 분모를 먼저 정의해야 하는 이유](https://blog.noleunja.com/articles/test-coverage-and-denominators/) ✅ | 가상 훈련 (10/29): 100개 중 반복 30개와 자동화 10개를 가정해 논의했다. 이 비율은 커버리지 측정 결과가 아님. |
| 2.16 | [테스트 데이터의 조건·재현·수명주기를 설계하기](https://blog.noleunja.com/articles/test-data-design-and-lifecycle/) ✅ | 직접 경험 미확인. 테스트 데이터 준비·마스킹·생성에 대한 직접 대화 사례는 추가 확인. 가상 데이터는 가상이라고 명시. |
| 2.17 | [회귀 테스트 범위를 변경과 위험으로 줄이는 방법](https://blog.noleunja.com/articles/risk-based-regression-selection/) ✅ | 가상 훈련 (10/29): 반복 수행 항목의 자동화 우선순위를 논의했다. 실제 회귀 테스트 최적화 수치는 미확인. |
| 2.18 | [웹 애플리케이션 테스트를 업무·브라우저·접근성으로 나누기](https://blog.noleunja.com/articles/web-application-test-design/) ✅ | 관련 개발 경험 (11/19): 웹·모바일 검증 수행 자동화 시스템 개발 논의. 특정 브라우저별 실측 결과와 실제 웹 결함 사례는 추가 확인. |
| 2.19 | [모바일 앱 테스트에서 생명주기와 실기기 조건을 다루기](https://blog.noleunja.com/articles/mobile-application-test-design/) ✅ | 개발 경험 (11/18, 12/16): Midscene.js 기반 실기기 제어를 다루고 QREL Cockpit 미러링 화면의 측정 가능성을 질문했다. OS별 커버리지 미확인. |
| 2.20 | [테스트 케이스의 품질을 근거·재현·판정으로 평가하기](https://blog.noleunja.com/articles/reviewing-test-case-quality/) ✅ | 결정 (12/04): 단계별 문서·구현 결과를 수시 확인하고 핵심 단계는 직접 승인하려 했다. 테스트 케이스 리뷰 기준 및 효과는 추가 확인. |
| 2.21 | [기능 목록을 핵심 사용자 흐름 테스트로 연결하기](https://blog.noleunja.com/articles/designing-tests-around-user-journeys/) ✅ | 운영 결정 (12/10): 역할별 순차 처리 대신 사용자 흐름 단위로 하나의 에이전트가 일괄 담당하도록 변경했다. 이를 사용자 흐름 테스트 설계의 동기로 활용; 효과 미측정. |
| 2.22 | [시간이 부족할 때 생략할 테스트를 결정하는 기준](https://blog.noleunja.com/articles/choosing-tests-under-time-constraints/) ✅ | 가상 훈련 (10/29): 제한된 자원에서 반복 30개 중 10개를 먼저 자동화하는 도입 협상을 했다. 실제 생략한 테스트와 결함 결과는 미확인. |
| 2.23 | [PASS·FAIL·차단·미수행·판단 대기를 구분하는 테스트 증거](https://blog.noleunja.com/articles/test-evidence-and-result-status/) ✅ | 경험·결정 (12/04, 12/20): 단계별 실행 결과를 직접 확인하고 싶다고 했고, 자동 기록 파일이 실제 저장 공간에 보이지 않아 존재 여부를 반복 확인했다. 완료 주장과 검증 증거의 차이로 연결. |

### 대화 기반 집필 기획

#### 2.03 · 2.04 · 2.10 · 2.21 — 집필 기획

- **대화에서 나온 문제·관찰:** 세부 작업 대신 사용자 흐름 중심으로 에이전트 업무를 배정하는 방향 (12/10)
- **본문 소목차:** 1) 기능 단위와 사용자 목표 단위 비교 / 2) 정상·예외 흐름 / 3) 수용 기준 / 4) 테스트와 요구사항 연결
- **사례·검증 계획:** 가상 주문 또는 로그인 흐름의 테스트 명세

#### 2.05 · 2.06 · 2.07 · 2.08 — 집필 기획

- **대화에서 나온 문제·관찰:** 도메인 규칙·상태·예외를 짧은 기간에 파악하려는 질문 (12/16)
- **본문 소목차:** 1) 업무 규칙 추출 / 2) 동등 분할·경계값 / 3) 권한/조건 결정표 / 4) 상태 전이와 예외
- **사례·검증 계획:** 가상 예약 서비스의 규칙표와 테스트 케이스

#### 2.11 · 2.13 · 2.22 — 집필 기획

- **대화에서 나온 문제·관찰:** 제한된 테스트 시간에서 상상력과 우선순위의 역할 논의 (11/13)
- **본문 소목차:** 1) 제한된 시간과 리스크 / 2) 비정상 사용자 행동 상상 / 3) 탐색 세션 설계 / 4) 누락 위험 명시
- **사례·검증 계획:** 동일 시간으로 체크리스트와 탐색 세션 결과를 비교하는 실험

#### 2.14 · 2.20 · 2.23 — 집필 기획

- **대화에서 나온 문제·관찰:** AI가 생성한 테스트·결과물을 독립적으로 검토해야 한다는 논의 (11/18, 12/18)
- **본문 소목차:** 1) 테스트 오라클 / 2) 수용 기준과 기대 결과 / 3) 실행 증거 / 4) 실패·차단·미수행·검토 필요 분리
- **사례·검증 계획:** 판정표와 의도적으로 모호한 케이스의 검토 예시

#### 2.15 · 2.17 — 집필 기획

- **대화에서 나온 문제·관찰:** 반복 테스트 후보를 핵심 흐름 중심으로 선정한 가상 역할극 (10/29)
- **본문 소목차:** 1) 커버리지의 분모 / 2) 위험과 변경 영향 / 3) 회귀 범위 선정 / 4) 생략 근거 문서화
- **사례·검증 계획:** 가상 100개 테스트 중 반복 30개를 대상으로 위험 기반 선정; 실적이 아님

#### 2.18 · 2.19 — 집필 기획

- **대화에서 나온 문제·관찰:** 웹·모바일을 지원하는 검증 도구 개발 논의 (11/19)
- **본문 소목차:** 1) 공통 비즈니스 규칙 / 2) 브라우저·OS별 차이 / 3) 입력·권한·네트워크 예외 / 4) 재현 가능한 증거
- **사례·검증 계획:** 동일 가상 사용자 흐름의 웹/모바일 테스트 비교

## 3. 자동화·API

검증의 효율성과 재현성을 높이는 기술 엔지니어링 영역.

| 번호 | 포스트 제목 | 집필에 포함할 경험·대화 근거 |
|---|---|---|
| 3.01 | [테스트 자동화, 무엇부터 시작할까?](https://blog.noleunja.com/articles/test-automation-priorities/) ✅ | 개발 경험·가상 훈련 (11/18~19, 10/29): Midscene.js 기반 실기기 자동화 구조를 검토·개발하고 반복 항목의 자동화 우선순위 협상을 연습했다. |
| 3.02 | [테스트 자동화 ROI: 구축비와 유지비를 함께 계산하는 설계안](https://blog.noleunja.com/articles/test-automation-roi-model/) ✅ | 가상 훈련 (10/29): 2주·100케이스·반복 30개·우선 자동화 10개 조건으로 도입 협상을 했다. 실제 절감시간과 ROI는 측정되지 않았다. |
| 3.03 | [테스트 자동화 피라미드: 비율보다 위험을 배치하는 방법](https://blog.noleunja.com/articles/test-pyramid-risk-allocation/) ✅ | 관련 결정 (12/04): 개발자 검증과 QA를 단계적으로 반복하도록 요구했다. 테스트 피라미드의 실제 도입 비율은 미확인. |
| 3.04 | [테스트 자동화 아키텍처: 실행과 증거 판정의 경계 설계](https://blog.noleunja.com/articles/automation-architecture-evidence-boundaries/) ✅ | 개발 경험·검토 (11/18): Claude Code MCP/Skill과 Midscene.js 실기기 실행 구조를 설계했다. 정적 분석에서 실행 골격이 확인됐으나 Jira 요구사항 조회 및 종단간 검증은 미완료였다. |
| 3.05 | [Unit Test와 Integration Test: 의존성 경계로 구분하기](https://blog.noleunja.com/articles/unit-integration-test-boundaries/) ✅ | 관련 결정 (12/04): 개발자 검증 후 QA와 수정·재검증을 반복하도록 요구했다. 단위·통합 테스트의 구체 실측 사례는 미확인. |
| 3.06 | [E2E 테스트의 가치와 한계: 사용자 흐름의 마지막 결과 보기](https://blog.noleunja.com/articles/e2e-tests-value-and-limits/) ✅ | 가상 훈련 (10/29) 및 운영 결정 (12/10): 반복 자동화 우선순위와 사용자 흐름 중심 작업 배정을 고민했다. E2E 테스트 유지 비용은 미측정. |
| 3.07 | [웹 UI 자동화: Playwright와 Selenium 선택 가이드](https://blog.noleunja.com/articles/playwright-selenium-selection-guide/) ✅ | 직접 경험 미확인. 웹 검증 자동화 개발 맥락은 있으나 Playwright와 Selenium의 직접 비교·운영 사례는 추가 확인. |
| 3.08 | [모바일 자동화: Appium과 ADB의 역할을 나누는 방법](https://blog.noleunja.com/articles/appium-adb-mobile-automation-boundaries/) ✅ | 관련 개발 경험 (11/18, 12/16): Midscene.js 기반 실기기 제어와 Cockpit 화면 미러링을 다뤘다. Appium·ADB의 직접 사용 범위는 별도 확인. |
| 3.09 | [이미지 기반 UI 테스트: 좌표와 의미를 함께 검증하는 설계](https://blog.noleunja.com/articles/image-ui-testing-coordinate-design/) ✅ | 검토 (12/16): 미러링 화면을 이용해 UI 컴포넌트 크기와 간격, 폰트를 측정할 수 있는지 질문했다. 이미지 분석 정확도는 미측정. |
| 3.10 | [Visual Regression Testing: 기준 이미지와 변경 승인 설계](https://blog.noleunja.com/articles/visual-regression-baseline-governance/) ✅ | 관련 검토 (12/16): 화면 크기·간격·폰트 정보 측정의 정확도를 고민했다. 실제 기준 이미지 비교 시스템 운영 사례는 미확인. |
| 3.11 | [API 테스트의 기본 원리: 응답과 상태 변화를 함께 확인하기](https://blog.noleunja.com/articles/api-testing-observation-basics/) ✅ | 직접 경험 미확인. API 검증의 구체적 직접 수행 사례를 대화에서 확보하지 못했다. 공개 API 예제로 보완. |
| 3.12 | [REST API 테스트 설계: 자원과 상태 전이에서 출발하기](https://blog.noleunja.com/articles/rest-api-state-transition-design/) ✅ | 직접 경험 미확인. REST 요청·응답 및 업무 상태 변화의 검증 경험은 별도 확인. 가상 주문 API로 설명 가능. |
| 3.13 | [API 스키마 검증: 판본과 업무 규칙의 경계를 정하기](https://blog.noleunja.com/articles/api-schema-dialect-validation/) ✅ | 직접 경험 미확인. API 스키마 검증 적용 경험은 별도 확인. 가상 계약과 응답으로 설명. |
| 3.14 | [Contract Testing: 소비자와 제공자의 계약을 검증하는 설계](https://blog.noleunja.com/articles/contract-testing-consumer-provider-guide/) ✅ | 직접 경험 미확인. Contract Testing 도구 도입·성과 사례는 별도 확인. (12/18) Validation에 대한 문제의식과 연결할 수 있다. |
| 3.15 | [Mock과 Stub: 테스트 대역이 증명하는 범위 정하기](https://blog.noleunja.com/articles/mock-stub-test-double-boundaries/) ✅ | 직접 경험 미확인. Mock·Stub을 이용한 검증 사례는 별도 확인. 모의 연동과 실제 연동 합격의 차이를 예시로 설명. |
| 3.16 | [CI/CD와 테스트 자동화: 실패와 미실행을 구분하는 게이트 설계](https://blog.noleunja.com/articles/ci-cd-test-gate-design/) ✅ | 관련 결정 (12/04): GitHub 문서 및 프리뷰 실행 결과를 직접 확인할 수 있도록 요구했다. CI/CD 자동 품질 게이트 적용 실적은 미확인. |
| 3.17 | [Flaky Test: 재시도보다 원인 분리를 먼저 설계하기](https://blog.noleunja.com/articles/flaky-test-diagnosis-retry-policy/) ✅ | 관련 검토 (11/18): 모바일 AI 실행 도구의 대안을 비교했다. 반복 실행 중 Flaky Test의 원인 분석·해결 사례는 미확인. |
| 3.18 | [테스트 자동화 코드 유지보수: 변경 원인에 맞춰 경계 정하기](https://blog.noleunja.com/articles/automation-code-maintenance-design/) ✅ | 관련 고민 (10/29): 반복 항목을 자동화하는 도입 협상을 연습했다. 스크립트 유지보수 비용과 실제 수정 이력은 추가 확인. |
| 3.19 | [테스트 환경과 인프라: 재현 가능한 실행 명세 만들기](https://blog.noleunja.com/articles/test-environment-reproducibility-design/) ✅ | 관련 경험·검토 (11/18, 12/08, 12/16): 실기기 제어, 데스크톱 앱 프레임워크, 미러링 측정 정확도를 검토했다. 환경별 지원과 재현성은 별도 확인. |
| 3.20 | [자동 테스트 결과를 품질 판단에 활용하는 방법](https://blog.noleunja.com/articles/automated-results-release-evidence/) ✅ | 결정·관찰 (12/04, 12/18): 구현 결과 직접 확인과 핵심 단계 승인, AI 개발에서 Validation 수요 관찰을 연결한다. 자동 결과를 활용한 실제 배포 의사결정 사례는 미확인. |
| 3.21 | [반복 테스트 30개 중 어떤 10개를 먼저 자동화할까?](https://blog.noleunja.com/articles/choose-first-ten-automations/) ✅ | 가상 훈련 (10/29): 100개 중 반복 30개와 우선 자동화 10개를 가정해 설득 연습을 했다. 실제 프로젝트의 자동화 비율로 쓰지 않는다. |
| 3.22 | [AI 모바일 자동화 도구 비교: Midscene.js·Mobile MCP·agent-device 평가 설계](https://blog.noleunja.com/articles/ai-mobile-automation-tool-comparison-protocol/) ✅ | 개발 경험·검토 (11/18): Midscene.js 기반 실기기 제어를 바탕으로 agent-device·Mobile MCP·Claude Code 연동을 비교 검토했다. 동등 조건 성능 실측 없음. |
| 3.23 | [자동화 성공률과 실제 검증 성공률이 다른 이유](https://blog.noleunja.com/articles/automation-success-validation-success/) ✅ | 관련 결정·경험 (12/04, 12/20): 중간 산출물 직접 확인을 원했고 일상 자동 기록의 실제 저장 여부를 확인했다. 자동 명령의 성공과 제품 검증의 성공을 분리한 실측 사례는 미확인. |

### 대화 기반 집필 기획

#### 3.01 · 3.02 · 3.21 — 집필 기획

- **대화에서 나온 문제·관찰:** 10/29 자동화 도입 협상 역할극: 100개 중 반복 30개, 수동 6시간, 10개 자동화에 1명 2일이라는 가상 조건
- **본문 소목차:** 1) 자동화 후보 선정 / 2) 구축·유지 비용 / 3) 실행 빈도와 회수 기간 / 4) 단계적 PoC와 팀 합의
- **사례·검증 계획:** 가상 수치로 ROI 계산식을 제시하고 유지비·실패율 민감도 분석; 실제 프로젝트 성과로 소개하지 않음

#### 3.04 · 3.08 · 3.22 — 집필 기획

- **대화에서 나온 문제·관찰:** Claude Code의 MCP/Skill과 Midscene.js의 모바일 실행·검증을 결합하는 방향 및 도구 비교 논의 (11/18)
- **본문 소목차:** 1) 요구 분석 에이전트 / 2) 구조화 테스트 명세 / 3) 기기 제어 / 4) 증거와 독립 판정 / 5) 도구 선택 기준
- **사례·검증 계획:** 동일 사용자 흐름으로 기기 지원·성공률·지연·비용·재현성을 측정; 현재 버전과 지원 범위 확인 필요

#### 3.09 · 3.10 · 6.11 — 집필 기획

- **대화에서 나온 문제·관찰:** 미러링 화면의 UI 크기·간격 및 폰트 측정 정확도 질문 (12/16)
- **본문 소목차:** 1) 원본 해상도와 미러링 배율 / 2) 좌표 변환 / 3) 이미지 기반 판단과 UI 계층 비교 / 4) 오차 허용 기준
- **사례·검증 계획:** 알려진 크기의 합성 화면을 다양한 배율로 비교

#### 3.11 · 3.12 · 3.13 · 3.14 — 집필 기획

- **대화에서 나온 문제·관찰:** 요구사항을 읽어 테스트를 설계하고 별도 실행 도구로 검증하는 구조 논의 (11/18)
- **본문 소목차:** 1) API 계약과 비즈니스 규칙 / 2) 정상/오류 응답 / 3) 스키마·상태 변화 / 4) UI와 API 결과 대조
- **사례·검증 계획:** 가상 주문 API에 대한 계약·검증 예시

#### 3.17 · 3.18 · 3.19 — 집필 기획

- **대화에서 나온 문제·관찰:** AI 실행 도구의 성능 비교 및 모바일 실제 환경의 제약 논의 (11/18, 12/08)
- **본문 소목차:** 1) 환경 문제와 제품 결함 구분 / 2) 재실행 정책 / 3) 로그·스크린샷 / 4) 유지보수 비용
- **사례·검증 계획:** 동일 시나리오 반복 실행과 환경별 성공률 분리

#### 3.20 · 3.23 — 집필 기획

- **대화에서 나온 문제·관찰:** AI 테스트 실행과 독립 검증 분리 제안 (11/18)
- **본문 소목차:** 1) 명령 수행 성공과 기대 결과 충족 구분 / 2) 오탐/미탐 / 3) 증거 부족 처리 / 4) 결과 보고 및 배포 판단
- **사례·검증 계획:** 의도적으로 실패를 삽입한 가상 환경에서 검출률·오탐률 측정

## 4. AI와 품질

QA에 AI를 활용하는 것과 AI 자체의 품질을 검증하는 것을 모두 다루는 핵심 차별화 영역.

| 번호 | 포스트 제목 | 집필에 포함할 경험·대화 근거 |
|---|---|---|
| 4.01 | [AI 시대에 소프트웨어 품질은 어떻게 달라지는가?](https://blog.noleunja.com/articles/software-quality-in-ai-era/) ✅ | 관찰 (12/18): AI 개발에서 코드 버그 찾기보다 Validation을 요구하는 경우가 많다고 직접 말했다. 현장 관찰로 제시하고 시장 전체의 사실로 단정하지 않는다. |
| 4.02 | [AI는 QA 엔지니어를 대체할 수 있는가? 판단할 일을 나누는 방법](https://blog.noleunja.com/articles/qa-engineer-role-with-ai/) ✅ | 경험·고민 (11/01, 12/17~18): 개발·관리에서 QA 프로세스 수립으로 역할을 전환했고, AI가 대체하기 어려운 책임과 사람의 역할 및 자격증 가치를 고민했다. |
| 4.03 | [AI 기반 개발에서 Validation이 중요해지는 이유](https://blog.noleunja.com/articles/validation-in-ai-development/) ✅ | 관찰·고민 (12/18, 12/16): Validation 수요가 늘었다는 현장 관찰과 품질에서 도메인 이해가 중요하다는 문제의식을 연결한다. |
| 4.04 | [AI를 활용한 요구사항 분석: 원문과 해석을 분리하는 방법](https://blog.noleunja.com/articles/ai-requirements-analysis-method/) ✅ | 설계 경험 (11/18): Claude Code의 MCP와 Skill로 Jira 내용을 다루고 Midscene.js에 전달하는 구조를 설계했다. 요구사항 추출 경로의 구현 완료는 미확인. |
| 4.05 | [AI가 만든 테스트 케이스, 무엇을 검토해야 할까?](https://blog.noleunja.com/articles/review-ai-test-cases/) ✅ | 결정 (12/04): 단계별 산출물과 구현 계획, 테스트 결과를 수시 확인하고 핵심 단계는 직접 승인하도록 요구했다. AI 생성 케이스 리뷰의 실제 사례는 추가 확인. |
| 4.06 | [AI를 활용한 테스트 데이터 생성: 제약과 정답을 먼저 설계하기](https://blog.noleunja.com/articles/ai-test-data-generation-design/) ✅ | 직접 경험 미확인. AI가 생성한 테스트 데이터를 실제로 검증한 대화 사례는 확보되지 않았다. 예시와 검증 기준을 제안하거나 실험 후 기록. |
| 4.07 | [AI를 활용한 결함 분석: 원인 후보를 증거로 좁히기](https://blog.noleunja.com/articles/ai-defect-analysis-evidence/) ✅ | 관련 경험 (11/16): Jira 이슈 데이터로 프로젝트 위험 분석 사이트를 만들고자 했다. AI의 개별 결함 분석 성과는 미확인. |
| 4.08 | [멀티모달 AI를 활용한 UI 검증: 시각 판단과 측정을 나누기](https://blog.noleunja.com/articles/multimodal-ai-ui-validation-plan/) ✅ | 검토 (12/16): Cockpit 미러링 화면에서 컴포넌트 크기·간격·폰트를 추정할 수 있는지 질문했다. 시각 AI 정확도 실험은 미확인. |
| 4.09 | [AI 기반 테스트 자동화: 실행과 판정을 연결하는 설계](https://blog.noleunja.com/articles/ai-test-automation-evidence-design/) ✅ | 개발 경험 (11/18~19): Claude Code와 자체 MCP, Midscene.js를 연결한 실기기 검증 구조를 검토·개발했다. 종단간 검증 및 성능 실측은 별도 확인. |
| 4.10 | [AI 에이전트 기반 탐색적 테스트: 탐색 차터와 관찰 기록 설계](https://blog.noleunja.com/articles/ai-agent-exploratory-testing-charter/) ✅ | 관련 검토 (11/18): AI 기기 제어 도구를 비교했다. AI 탐색적 테스트로 미지 결함을 발견한 구체 사례는 미확인. |
| 4.11 | [멀티 에이전트 기반 QA 프로세스: 역할보다 전달 계약을 설계하기](https://blog.noleunja.com/articles/multi-agent-qa-process-contracts/) ✅ | 운영 경험·결정 (12/05~10): Orca 이벤트 기반 에이전트 운영을 구성하고 역할별 순차 처리에서 사용자 흐름 단위 일괄 담당으로 변경했다. 변경 효과는 미측정. |
| 4.12 | [RAG를 활용한 품질 지식 시스템: 검색과 답변을 따로 평가하기](https://blog.noleunja.com/articles/rag-quality-knowledge-system-design/) ✅ | 경험·검토 (12/18): Google Chat 데이터를 수집하고 질문 시 연관 대화만 검색하도록 AutoRAG와 데이터 구성을 검토했다. 검색 정확도 실측은 미확인. |
| 4.13 | [온톨로지를 활용한 소프트웨어 품질 관리: 관계와 규칙의 경계](https://blog.noleunja.com/articles/ontology-software-quality-management/) ✅ | 경험·고민 (12/21): 채팅·회의록·지식문서를 DB와 저장소에 모았고 온톨로지화의 시작점, RAG와의 차이 및 예측 가능성을 질문했다. |
| 4.14 | [프로젝트 데이터 기반 품질 리스크 예측: 누출 없는 평가 계획](https://blog.noleunja.com/articles/project-quality-risk-prediction-plan/) ✅ | 경험·고민 (11/16, 12/21): Jira 프로젝트 위험 분석을 진행하고 온톨로지로 예측할 수 있는지 질문했다. 예측 성능과 데이터셋 검증은 별도 필요. |
| 4.15 | [LLM 애플리케이션의 품질 특성: 답변 밖의 조건까지 평가하기](https://blog.noleunja.com/articles/llm-application-quality-characteristics/) ✅ | 관련 경험 (12/18~21): 사내 지식 검색·답변을 위한 AutoRAG와 온톨로지를 검토했다. LLM 품질 특성별 평가 결과는 미확인. |
| 4.16 | [AI 응답의 정확성과 일관성을 평가하는 방법](https://blog.noleunja.com/articles/ai-response-accuracy-consistency-evaluation/) ✅ | 관련 경험 (12/20): 자동 생성 기록 파일이 저장 공간에 없다고 지적하고 실제 저장 여부 확인을 요구했다. 답변과 외부 상태 불일치 문제로 소개; 정량 평가 결과는 아님. |
| 4.17 | [LLM Evaluation 프레임워크 설계: 데이터·실행·판정을 분리하기](https://blog.noleunja.com/articles/llm-evaluation-framework-design/) ✅ | 관련 결정·경험 (12/04, 12/20): 핵심 단계 직접 승인 및 자동 기록의 실제 저장 검증을 요구했다. LLM Evaluation 프레임워크의 구현·실측 경험은 미확인. |
| 4.18 | [AI 에이전트의 신뢰성 검증: 상태 전이와 복구를 평가하기](https://blog.noleunja.com/articles/ai-agent-reliability-verification-plan/) ✅ | 운영 경험 (12/05~10, 12/20): 에이전트 운영 방식을 변경했고 자동 기록 파일의 존재 여부를 확인하지 못하는 상황을 지적했다. 신뢰성 개선 효과와 원인은 미확인. |
| 4.19 | [AI 레드팀과 안전성 평가: 방어 검토의 범위와 증거 설계](https://blog.noleunja.com/articles/ai-safety-evaluation-governance/) ✅ | 고민 (11/18, 12/18): AI를 활용한 취약점 검증과 pentest·보안 학습 방법을 질문했다. 실제 레드팀 수행 및 발견 실적은 미확인. |
| 4.20 | [AI 시대의 소프트웨어 품질 엔지니어링 전망: 검증할 가설로 정리하기](https://blog.noleunja.com/articles/software-quality-engineering-ai-outlook/) ✅ | 관찰·고민 (12/18, 12/21): Validation 수요 변화, 자격증 가치 및 QA 전문 브랜드 방향을 논의했다. 미래 전망은 가설로 구분. |
| 4.21 | [AI가 요구사항과 코드와 테스트를 함께 만들 때 생기는 자기검증의 함정](https://blog.noleunja.com/articles/ai-self-verification-trap/) ✅ | 관찰·결정 (12/18, 12/04): Validation 수요 관찰과 핵심 산출물 직접 승인 요구를 연결한다. AI가 같은 오류를 공유하는 자기검증 실패는 검증할 가설이며 직접 목격 사례는 미확인. |
| 4.22 | [사내 RAG와 온톨로지는 품질 질문에 어떻게 다르게 답하는가?](https://blog.noleunja.com/articles/rag-and-ontology-quality-questions/) ✅ | 경험·고민 (12/18, 12/21): 사내 채팅 수집과 AutoRAG 검토 후 채팅·회의록·지식문서를 연결한 온톨로지가 RAG와 어떻게 다른 답을 내는지 질문했다. |
| 4.23 | [에이전트의 작업 완료 보고를 신뢰할 수 있는 조건](https://blog.noleunja.com/articles/trust-agent-completion-reports/) ✅ | 운영 경험 (12/20~22): 일상 기록 자동화 결과 파일이 보이지 않아 존재 여부와 처리 실패 원인을 반복 확인하려 했다. 실제 실패 원인은 미확인; 완료 주장과 외부 증거를 구별. |

### 대화 기반 집필 기획

#### 4.01 · 4.02 · 4.03 · 4.21 — 집필 기획

- **대화에서 나온 문제·관찰:** AI 개발 현장에서 코드 버그 탐색보다 Validation 요청이 많다고 관찰 (12/18)
- **본문 소목차:** 1) 현장 관찰과 시장 전체 가설 구분 / 2) 구현 검증과 목적 적합성 / 3) 같은 모델의 공통 오해 / 4) 독립 평가·인간 승인
- **사례·검증 계획:** 가상 요구사항의 동일 오해를 코드와 테스트가 공유하는 예시; 시장 전반은 별도 검증

#### 4.04 · 4.05 · 4.06 — 집필 기획

- **대화에서 나온 문제·관찰:** Jira 요구사항을 AI가 읽고 설계하는 구조 선호 (11/18)
- **본문 소목차:** 1) 명세의 누락·모순 / 2) 구조화된 입력 / 3) 생성 테스트/데이터 / 4) 사람이 검토할 기준
- **사례·검증 계획:** 합성 요구사항으로 테스트 생성 결과의 누락·오탐을 비교

#### 4.08 · 4.09 · 4.10 — 집필 기획

- **대화에서 나온 문제·관찰:** 모바일 화면 기반 AI 실행과 검증 논의 (11/18, 12/16)
- **본문 소목차:** 1) 시각적 인식과 기기 제어 / 2) 실행 증거 / 3) 비결정성 / 4) 독립 검증
- **사례·검증 계획:** 정답이 있는 화면 샘플로 시각 검증 정확도와 실행 성공률 분리

#### 4.11 · 4.18 · 4.23 — 집필 기획

- **대화에서 나온 문제·관찰:** Orca의 이벤트 기반 운영 및 순차 담당봇에서 사용자 흐름 단위 일괄 담당으로 변경 (12/05~12/10)
- **본문 소목차:** 1) 단계별 역할 분담과 사용자 흐름 단위 비교 / 2) 완료 정의 / 3) 전달 오류·중복 실행 / 4) 검증·승인·실패 복구
- **사례·검증 계획:** 같은 가상 작업에 두 방식 적용; 완료율·재작업·비용 측정, 개선 여부 미확인

#### 4.12 · 4.13 · 4.22 — 집필 기획

- **대화에서 나온 문제·관찰:** 사내 채팅·회의록·지식문서 수집, AutoRAG, 온톨로지와 RAG의 차이 질문 (12/18, 12/21)
- **본문 소목차:** 1) 문서 검색과 관계 모델 구분 / 2) 요구사항·테스트·결함·컴포넌트 연결 / 3) 위험 전파 규칙 / 4) 근거와 권한
- **사례·검증 계획:** 동일 합성 데이터·질문으로 RAG와 지식그래프 기반 응답 비교; 추론은 규칙에 따른 것이며 예측 성능 보장 아님

#### 4.14 · 4.16 · 4.17 · 4.19 — 집필 기획

- **대화에서 나온 문제·관찰:** 프로젝트 리스크 예측 및 AI 보안 테스트에 대한 관심 (11/16, 12/18)
- **본문 소목차:** 1) 예측과 설명 구분 / 2) 정답 데이터·평가셋 / 3) 정확도·일관성·오탐·비용 / 4) 안전성 테스트와 검증 경계
- **사례·검증 계획:** Noleunja AI Quality Benchmark 기획안: 검출률·오탐률·요구 충족률·실행 성공률·시간·비용; 실측 결과는 별도 발행

## 5. 비기능 품질

기능의 정상 동작을 넘어 실제 서비스의 가치를 결정하는 품질 영역.

| 번호 | 포스트 제목 | 집필에 포함할 경험·대화 근거 |
|---|---|---|
| 5.01 | [기능 품질과 비기능 품질의 차이: 같은 흐름을 다른 조건으로 보기](https://blog.noleunja.com/articles/functional-nonfunctional-quality-difference/) ✅ | 관련 관찰·요구 (12/15~18): 이관 무결성, 미러링 화면 측정 정확도, Validation 수요를 고민했다. 정상 동작만으로 충분하지 않은 품질 요구의 예로 사용. |
| 5.02 | [ISO/IEC 25010:2023 소프트웨어 품질 모델을 요구사항에 활용하기](https://blog.noleunja.com/articles/iso-25010-quality-model-application/) ✅ | 직접 경험 미확인. ISO/IEC 25010을 적용한 평가 사례는 찾지 못했다. (12/15~16) 이관 무결성·UI 정확도 요구와 품질 모델을 연결할 수 있다. |
| 5.03 | [비기능 요구사항을 정의하는 방법: 조건·측정·책임을 한 문장에](https://blog.noleunja.com/articles/define-nonfunctional-requirements/) ✅ | 요구 (12/15): 문서 관리 대안을 찾으며 대용량·다수 사용자·이관 무결성·에이전트 활용 등의 조건을 제시했다. 내부 수치 및 구성은 공개하지 않는다. |
| 5.04 | [성능 테스트의 기본 원리: 측정 전에 질문을 정하기](https://blog.noleunja.com/articles/performance-testing-principles-plan/) ✅ | 관련 검토 (11/18, 12/08): 모바일 자동화 도구와 데스크톱 앱 프레임워크를 비교 검토했다. 정량 성능 시험 결과는 미확인. |
| 5.05 | [부하·스트레스·내구성 테스트: 목적에 따라 부하 곡선을 고르기](https://blog.noleunja.com/articles/load-stress-soak-testing-design/) ✅ | 직접 경험 미확인. 부하·스트레스·내구성 테스트 수행 사례는 찾지 못했다. (12/15) 다수 사용자 환경 요구를 배경으로 가상 시험 설계 가능. |
| 5.06 | [성능 테스트 시나리오 설계: 사용자 흐름을 부하 모델로 바꾸기](https://blog.noleunja.com/articles/performance-test-scenario-design/) ✅ | 직접 경험 미확인. 성능 테스트 시나리오를 실제 작성·수행한 대화 근거는 부족하다. (12/15) 규모 요구를 일반화한 가상 사례로 설명. |
| 5.07 | [응답 시간·처리량·동시 사용자: 단위가 다른 지표를 함께 읽기](https://blog.noleunja.com/articles/latency-throughput-concurrency-explained/) ✅ | 관련 검토 (12/15): 다수 사용자 및 대용량 문서 지원이 필요한 시스템을 검토했다. 실제 응답시간·처리량·동시 사용자 한계 측정값은 미확인. |
| 5.08 | [웹 성능과 Core Web Vitals: LCP·INP·CLS 측정 계획](https://blog.noleunja.com/articles/core-web-vitals-measurement-plan/) ✅ | 직접 경험 미확인. Core Web Vitals 측정·개선 사례를 찾지 못했다. 공개 웹 샘플의 재현 가능한 측정 후 기록. |
| 5.09 | [모바일 앱 성능과 리소스 사용량: 실기기 측정 계획](https://blog.noleunja.com/articles/mobile-app-performance-resource-plan/) ✅ | 관련 검토 (12/08, 12/16): 경량 데스크톱 앱 프레임워크 및 모바일 화면 미러링을 검토했다. 모바일 CPU·메모리·배터리 성능의 직접 실측은 미확인. |
| 5.10 | [소프트웨어 보안 테스트의 기본: 허가된 방어 점검 계획](https://blog.noleunja.com/articles/defensive-software-security-testing-basics/) ✅ | 고민 (12/17~18): AI 발전으로 보안 사고가 많아지는 상황에서 개인정보·재산 보호 및 AI 보안 테스트 방법을 질문했다. 실제 보안 진단 성과는 미확인. |
| 5.11 | [OWASP Top 10:2025 기반 보안 검토 계획](https://blog.noleunja.com/articles/owasp-top-ten-defensive-verification-plan/) ✅ | 직접 경험 미확인. OWASP Top 10을 사용한 직접 진단 사례는 확보되지 않았다. (12/18) 보안 학습 질문을 계기로 허가된 실습 환경에서 검증 후 기록. |
| 5.12 | [취약점 분석과 침투 테스트: 발주·허가·결과 검토의 기준](https://blog.noleunja.com/articles/authorized-security-assessment-governance/) ✅ | 고민 (12/18): AI로 pentest를 수행하는 방법과 보안 학습 방법을 질문했다. 실제 침투 테스트 수행·취약점 발견 경험은 미확인. |
| 5.13 | [개인정보 보호와 데이터 품질: 덜 모으고도 검증 가능한 구조](https://blog.noleunja.com/articles/privacy-data-quality-design/) ✅ | 관련 경험·고민 (12/17~21): 개인정보 보호 방법을 질문했고 사내 채팅·회의록 등 데이터를 수집했다. 권한·민감 정보 보호 요구를 연결하되 실제 유출 사례는 주장하지 않는다. |
| 5.14 | [사용성 테스트: 화면 취향을 업무 성공의 관찰로 바꾸기](https://blog.noleunja.com/articles/usability-testing-task-design/) ✅ | 관련 요구 (12/15~16): 간결한 문서 편집 UI를 원했고 모바일 컴포넌트 크기·간격을 측정하려 했다. 실제 사용자 조사 및 사용성 테스트 실적은 미확인. |
| 5.15 | [웹·모바일 접근성 테스트: WCAG 2.2와 실제 사용 조건 연결하기](https://blog.noleunja.com/articles/web-mobile-accessibility-testing-plan/) ✅ | 직접 경험 미확인. 접근성 표준을 적용하거나 보조기기로 시험한 대화 사례는 없다. (12/16) 글꼴·크기 측정 고민과 구별해 설명. |
| 5.16 | [호환성 테스트: 환경 조합을 위험으로 줄이는 방법](https://blog.noleunja.com/articles/compatibility-testing-environment-matrix/) ✅ | 관련 개발·검토 (11/18~19, 12/08): 웹·모바일 검증 시스템과 PC 앱 프레임워크를 검토했다. OS·브라우저 조합별 테스트 성과는 미확인. |
| 5.17 | [장애 복구와 회복탄력성 테스트: 다시 켜지는 것 이상의 조건](https://blog.noleunja.com/articles/resilience-recovery-testing-plan/) ✅ | 관련 운영 경험 (12/20): 자동 기록 결과가 저장 공간에 나타나지 않아 실제 존재와 실패 여부를 확인했다. 장애 복구 시험 및 복구 시간 실적은 미확인. |
| 5.18 | [신뢰성과 가용성 평가: 성공 사건과 관찰 기간을 정의하기](https://blog.noleunja.com/articles/reliability-availability-evaluation-design/) ✅ | 관련 운영 경험 (12/20): 기록 생성과 실제 저장이 일치하는지 확인할 수 없는 문제를 지적했다. 신뢰성·가용성 정량 측정은 미확인. |
| 5.19 | [소프트웨어 유지보수성 평가: 코드 점수를 변경 과제로 확인하기](https://blog.noleunja.com/articles/software-maintainability-evaluation-plan/) ✅ | 관련 검토 (12/04, 12/08): 런타임 및 Rust PC 앱 프레임워크 전환을 고민했다. 유지보수성 비교 실험과 코드 품질 지표는 미확인. |
| 5.20 | [비기능 품질 평가 체계 구축: 요구·증거·출시 기준 연결하기](https://blog.noleunja.com/articles/nonfunctional-quality-evaluation-system/) ✅ | 관련 요구 (12/15~16): 문서 시스템 이관 무결성, 대규모 사용 환경, 화면 측정 정확도를 요구했다. 이를 비기능 품질 평가의 동기로 활용; 종합 평가 체계 적용 사례는 미확인. |
| 5.21 | [문서·이슈 관리 시스템 이관의 데이터 무결성을 검증하는 방법](https://blog.noleunja.com/articles/verify-document-issue-migration/) ✅ | 경험·요구 (12/15): Confluence/Jira 대안과 문서 이전·백업을 검토하면서 이관 무결성을 명시적 조건으로 제시했다. 실제 이관 완료 및 검증 수치는 미확인; 내부 환경 정보 제외. |
| 5.22 | [화면 미러링에서 해상도·배율·폰트가 UI 검증에 미치는 영향](https://blog.noleunja.com/articles/screen-mirroring-ui-measurement-conditions/) ✅ | 검토 (12/16): 미러링된 모바일 화면에서 컴포넌트 간격·크기·폰트 정보를 정확히 얻을 수 있는지 질문했다. 배율별 오차나 글꼴 식별 성공률은 미측정. |
| 5.23 | [AI 보안 테스트의 발견 주장과 확인된 문제를 구분하는 방법](https://blog.noleunja.com/articles/ai-security-findings-evidence-review/) ✅ | 고민 (11/18, 12/18): AI 기반 취약점 분석과 보안 테스트 방법을 논의했다. 발견 주장·재현 증거·해결 가능성을 구분하는 기준을 제안하되 실제 취약점 발견 실적은 미확인. |

### 대화 기반 집필 기획

#### 5.02 · 5.03 · 5.20 — 집필 기획

- **대화에서 나온 문제·관찰:** 품질 목표를 테스트 전략으로 바꾸고 도메인을 빠르게 파악하려는 논의 (12/16, 12/21)
- **본문 소목차:** 1) 품질 특성 / 2) 도메인별 비기능 위험 / 3) 측정 가능한 목표 / 4) 출시 기준
- **사례·검증 계획:** 가상 서비스의 비기능 요구사항과 측정 기준표; 표준 최신 판 확인

#### 5.04 · 5.07 · 5.09 — 집필 기획

- **대화에서 나온 문제·관찰:** 모바일 자동화 도구의 속도·지원 범위 및 데스크톱 앱 경량화 고민 (11/18, 12/08)
- **본문 소목차:** 1) 기기 응답·AI 추론·렌더링·실행 비용 분리 / 2) 병목 측정 / 3) 사용자 체감 / 4) 최적화 효과
- **사례·검증 계획:** 동일 시나리오에서 CPU·메모리·응답시간·반복 실행 시간 비교

#### 5.10 · 5.11 · 5.12 · 5.23 — 집필 기획

- **대화에서 나온 문제·관찰:** AI로 pentest 및 보안 테스트를 수행하는 방법, 보안 학습 방향 질문 (12/18)
- **본문 소목차:** 1) 허가된 검증 범위 / 2) 자동 탐지와 수동 재현 / 3) 오탐·위험 분류 / 4) 수정 후 회귀 검증
- **사례·검증 계획:** 의도적으로 취약한 로컬 실습 환경에서 근거 기반 평가; 외부 시스템 공격·실제 민감 정보 제외

#### 5.13 · 5.21 — 집필 기획

- **대화에서 나온 문제·관찰:** Confluence 이관·중앙화와 Jira 대안 검토, 이관 무결성 요구 (12/15)
- **본문 소목차:** 1) 건수·본문·첨부 해시 / 2) 권한과 링크·댓글·이력 / 3) 예외 대조 / 4) 롤백·증적
- **사례·검증 계획:** 합성 문서 및 이슈 샘플로 이관 전후 검증표; 사내 용량·파일·권한 정보 비공개

#### 5.14 · 5.15 · 5.22 — 집필 기획

- **대화에서 나온 문제·관찰:** 모바일 UI 컴포넌트 크기·간격·폰트 측정 질문 (12/16)
- **본문 소목차:** 1) 시각 명세와 사용성 구분 / 2) dp/pt/px 변환 / 3) 폰트·배율·접근성 / 4) 허용 오차
- **사례·검증 계획:** 합성 디자인 명세와 원본/미러링 화면 비교; 이미지에서 글꼴 정보를 확정할 수 없는 조건 설명

#### 5.16 · 5.17 · 5.18 — 집필 기획

- **대화에서 나온 문제·관찰:** 웹·모바일과 AI 도구 운영에서 환경 제약을 고려한 논의 (11/18, 12/15)
- **본문 소목차:** 1) 환경 조합 / 2) 연결 실패와 재연결 / 3) 데이터 보존·복구 / 4) 장애 후 서비스 일관성
- **사례·검증 계획:** 가상 테스트 환경의 연결 중단 및 복구 시나리오; 실제 서비스 결과 아님

## 6. QREL 개발기

품질 엔지니어링 이론을 실제 제품으로 구현하고 검증하는 독자적인 콘텐츠 영역.

| 번호 | 포스트 제목 | 집필에 포함할 경험·대화 근거 |
|---|---|---|
| 6.01 | [QREL을 개발하는 이유: 품질 판단의 근거를 연결하는 설계](https://blog.noleunja.com/articles/why-qrel-quality-evidence-design/) ✅ | 경험 (11/01, 12/17~21): QA 프로세스가 없던 조직에서 체계를 구축한 경험을 갖고 QA 솔루션 사업과 전문 브랜드를 고민했다. 이를 제품 개발 동기로 연결. |
| 6.02 | [기존 QA 도구의 한계와 QREL: 불편을 요구로 바꾸는 검토안](https://blog.noleunja.com/articles/qrel-existing-tool-gaps-evaluation/) ✅ | 경험·고민 (11/16, 12/15): Jira 사용 정착과 데이터 위험 분석 사이트, 문서·이슈 도구 대안을 검토했다. 기존 도구의 불편을 실제 요구로 정리하되 타 제품의 일반적 한계로 단정하지 않는다. |
| 6.03 | [통합 AI QA 플랫폼 QREL: 판단 근거를 보존하는 설계 원칙](https://blog.noleunja.com/articles/qrel-integrated-platform-design-principles/) ✅ | 설계 경험 (11/18, 12/04): 요구사항 처리와 실행 도구를 연결하는 구조 및 단계별 산출물·승인·검증 반복을 요구했다. 통합 플랫폼 전체가 완성됐다는 뜻은 아니다. |
| 6.04 | [QREL 시스템 아키텍처: 설계안과 검증 경계](https://blog.noleunja.com/articles/qrel-system-architecture-design-boundaries/) ✅ | 개발 경험 (11/18): Claude Code CLI→자체 MCP→Midscene.js 실기기 제어 골격을 설계·개발했다. Jira 추출 경로는 당시 미확인, 현재 구현 상태는 재확인. |
| 6.05 | [QREL QA 데이터 모델: 버전과 실행 이력을 분리하는 설계](https://blog.noleunja.com/articles/qrel-quality-data-model-design/) ✅ | 관련 고민 (12/18, 12/21): 사내 채팅 등 데이터 수집과 저장 구조, 관련 데이터 검색 및 온톨로지를 질문했다. QREL 데이터 모델의 실제 스키마는 별도 확인. |
| 6.06 | [QREL 요구사항·테스트 추적성: 링크보다 버전과 근거를 연결하기](https://blog.noleunja.com/articles/qrel-requirement-test-traceability-design/) ✅ | 관련 결정 (12/04): 단계별 담당자·산출물과 직접 확인 경로를 정리하도록 요구했다. 요구사항-테스트 추적성의 구현 완료 여부는 미확인. |
| 6.07 | [QREL AI 테스트 케이스 생성기: 입력 계약과 검토 기준 설계](https://blog.noleunja.com/articles/qrel-ai-test-case-generator-design/) ✅ | 설계 경험 (11/18): Claude Code MCP/Skill로 Jira 요구사항을 읽어 Midscene.js로 넘기려 했다. Jira 링크부터 자동 테스트 생성까지 전체 흐름은 당시 미완성·미검증. |
| 6.08 | [QREL 테스트 케이스 품질 평가: 점수보다 결함 유형을 드러내는 설계](https://blog.noleunja.com/articles/qrel-test-case-quality-rubric-design/) ✅ | 관련 결정 (12/04): 단계별 산출물을 직접 확인하고 핵심 단계 승인·재검증을 요구했다. 테스트 케이스 자동 품질 평가 시스템의 구현 상태는 미확인. |
| 6.09 | [QREL Cockpit: 모바일 검증 환경의 관찰·실행 경계 설계](https://blog.noleunja.com/articles/qrel-cockpit-mobile-environment-design/) ✅ | 검토 (12/16): QREL Cockpit에서 모바일 앱 화면을 미러링하고 UI 구성 요소 간격·크기를 측정하려 했다. 지원 환경과 측정 기능 구현 여부는 재확인. |
| 6.10 | [모바일 디바이스 제어와 미러링: 입력·프레임·증거의 연결 설계](https://blog.noleunja.com/articles/qrel-device-control-mirroring-design/) ✅ | 개발 경험·검토 (11/18, 12/16): Midscene.js 실기기 제어 경험 및 Cockpit 미러링 화면 검증을 논의했다. 기기별 지연·미러링 정확도는 미측정. |
| 6.11 | [UI 컴포넌트의 크기와 간격 측정: QREL Cockpit 검증 설계](https://blog.noleunja.com/articles/qrel-ui-size-spacing-measurement/) ✅ | 검토 (12/16): 미러링 화면으로 실제 UI 컴포넌트 간격·크기·폰트 정보를 정확히 얻을 수 있는지 질문했다. 측정 기능 완성·실측 정확도는 미확인. |
| 6.12 | [디자인 명세와 실제 화면 비교: QREL의 검증 입력 설계](https://blog.noleunja.com/articles/qrel-design-spec-screen-comparison-design/) ✅ | 관련 검토 (12/16): 모바일 화면의 구성 요소 크기·간격·폰트 정보를 얻으려 했다. 디자인 명세와 자동 비교하는 기능은 당시 직접 구현 확인 없음. |
| 6.13 | [QREL 멀티모달 화면 분석: 관찰과 추론을 분리하는 설계](https://blog.noleunja.com/articles/qrel-multimodal-screen-analysis-design/) ✅ | 관련 검토 (11/18, 12/16): Midscene.js 실기기 제어 및 미러링 이미지 측정 질문. 멀티모달 모델의 화면 분석 성능은 별도 측정. |
| 6.14 | [QREL API 자동 검증 시스템: 계약·상태·증거를 연결하는 설계안](https://blog.noleunja.com/articles/qrel-api-validation-system-design/) ✅ | 직접 경험 미확인. API 자동 검증 시스템의 구현 및 실행 증거는 대화에서 확보하지 못했다. 공개 가능한 PoC 또는 구현 확인 후 작성. |
| 6.15 | [프로젝트 관리 도구와 QREL: 원문·권한·변경을 보존하는 연동 설계](https://blog.noleunja.com/articles/qrel-project-tool-integration-design/) ✅ | 설계 경험 (11/18, 11/16): Jira 요구사항을 Claude Code MCP/Skill로 처리하는 구조와 Jira 위험 분석을 진행했다. 실제 Jira 종단간 연동은 당시 미검증. |
| 6.16 | [QREL 품질 리스크 분석: 신호와 판단을 구분하는 설계](https://blog.noleunja.com/articles/qrel-quality-risk-analysis-design/) ✅ | 경험 (11/16): Jira 활용을 유도하고 프로젝트 위험 분석 사이트를 제작 중이었다. QREL과의 통합 및 실제 위험 예측 결과는 별도 확인. |
| 6.17 | [QREL 품질 대시보드: 지표를 다음 판단에 연결하는 설계](https://blog.noleunja.com/articles/qrel-quality-dashboard-decision-design/) ✅ | 관련 경험 (11/16): Jira 데이터 기반 분석 사이트를 진행했다. 대시보드 구현·배포 상태, 지표 정확도와 사용자 효과는 별도 확인. |
| 6.18 | [자율적인 QA 에이전트 설계: QREL의 권한·종료·증거 계약](https://blog.noleunja.com/articles/qrel-autonomous-qa-agent-design/) ✅ | 운영 경험·결정 (12/05~10): Orca 이벤트 기반 멀티 에이전트 운영을 구성하고 사용자 흐름 단위 담당으로 전환했다. QREL 자체의 자율 QA 에이전트 구현 여부는 미확인. |
| 6.19 | [QREL 자체의 품질을 검증하는 방법: 검증 도구의 판정을 시험하기](https://blog.noleunja.com/articles/verify-qrel-quality-design/) ✅ | 관련 결정 (12/04): 단계별 구현→개발자 검증→QA→수정→재검증, GitHub 문서·프리뷰 직접 확인을 요구했다. QREL 전체의 독립 검증 실적은 별도 확인. |
| 6.20 | [QREL 개발의 미검증 경계와 다음 검증: 한계를 기록하는 방법](https://blog.noleunja.com/articles/qrel-unverified-boundaries-next-tests/) ✅ | 개발 경험 (11/18): 실행 골격을 설계했으나 당시 Jira 요구사항 조회와 종단간 실행은 미검증이었다. (12/16) 화면 측정 정확도에 대한 질문도 남아 있었다. 완료 사례로 포장하지 않는다. |
| 6.21 | [QREL의 요구사항 분석·테스트 설계·실행·판정 분리 아키텍처](https://blog.noleunja.com/articles/qrel-analysis-design-execution-verdict/) ✅ | 설계 경험 (11/18, 12/04): Claude Code MCP/Skill로 Jira 내용을 처리하고 Midscene.js로 실행하도록 설계했으며 단계별 검증·승인을 요구했다. 독립 판정의 실제 구현 완료 여부는 확인 필요. |
| 6.22 | [Electron에서 Rust로 전환하면 QA 자동화 앱은 얼마나 빨라질까? 비교 실험 설계](https://blog.noleunja.com/articles/electron-rust-qa-app-benchmark-plan/) ✅ | 검토 (11/18, 12/04, 12/08): 기존 Electron 기반 앱 구조에서 Rust 전환 및 PC 앱 프레임워크를 검토했다. 전환 완료 여부와 성능 이점은 미측정. |
| 6.23 | [QREL을 Software Validation Platform으로 발전시킬 수 있을까? 제품 가설과 검증 기준](https://blog.noleunja.com/articles/qrel-software-validation-platform-hypothesis/) ✅ | 관찰·사업 고민 (12/18, 12/21): AI 개발에서 Validation 수요가 많다고 관찰했고 QA 전문 브랜드와 솔루션 사업 방향을 결정·검토했다. Software Validation Platform은 제품 발전 가설로 제시; 사업성과 구현 여부는 미검증. |

### 대화 기반 집필 기획

#### 6.01 · 6.02 · 6.03 — 집필 기획

- **대화에서 나온 문제·관찰:** 검증 프로세스 점검·관리 시스템 및 검증 수행 자동화 앱을 개발하고 웹·모바일을 지원한다고 설명 (11/19)
- **본문 소목차:** 1) 도구 개발의 배경 / 2) 분절된 검증 흐름 / 3) 품질 관리와 실행의 연결 / 4) 목표 고객 문제
- **사례·검증 계획:** 공개 가능한 기능·샘플 화면으로 설명; 고객 효과·사업성은 미확인

#### 6.04 · 6.07 · 6.08 · 6.21 — 집필 기획

- **대화에서 나온 문제·관찰:** Claude Code MCP/Skill 기반 요구 분석과 Midscene.js 실행을 선택하는 설계 논의 (11/18)
- **본문 소목차:** 1) 요구사항 조회 / 2) 구조화된 테스트 명세 / 3) 실행 도구 / 4) 증거 수집 / 5) 독립 검토와 보고
- **사례·검증 계획:** 아키텍처 다이어그램 및 합성 요구사항; 당시 Jira 조회 경로는 미구현으로 논의되었고 현재 상태 재확인 필요

#### 6.09 · 6.10 · 6.11 · 6.12 · 6.13 — 집필 기획

- **대화에서 나온 문제·관찰:** Cockpit 미러링 화면의 크기·간격·폰트 측정 가능성 질문 (12/16)
- **본문 소목차:** 1) 기기 연결과 미러링 / 2) 해상도·배율 변환 / 3) 컴포넌트 측정 / 4) 시각 AI 판정 / 5) 실기기 실험
- **사례·검증 계획:** 합성 화면과 실기기 테스트 결과를 분리; 기능 구현 및 정확도 확인 후 발행

#### 6.15 · 6.16 · 6.17 — 집필 기획

- **대화에서 나온 문제·관찰:** Jira 데이터 기반 리스크 분석과 문서 중앙화 진행 (11/16, 12/15)
- **본문 소목차:** 1) 이슈 데이터 수집 / 2) 정규화·추적성 / 3) 리스크 지표 / 4) 보고·대시보드 / 5) 거짓 경보 검토
- **사례·검증 계획:** 공개 샘플 데이터의 대시보드; 사내 데이터는 공개하지 않음

#### 6.18 · 6.19 · 6.20 · 6.22 — 집필 기획

- **대화에서 나온 문제·관찰:** 오케스트레이션 방식 변경 및 Rust 앱 프레임워크 검토 (12/04~12/10)
- **본문 소목차:** 1) 에이전트 완료 검증 / 2) 실패 증거와 회귀 테스트 / 3) 데스크톱 구조·병목 / 4) Rust 전환 비용 대비 이점
- **사례·검증 계획:** 동일 작업의 Electron/Rust 벤치마크 설계; 경량화 및 성능 효과 미측정

#### 6.23 — 집필 기획

- **대화에서 나온 문제·관찰:** Validation 수요에 대한 현장 관찰 및 독립 제품 평가 플랫폼 방향 제안 (12/18)
- **본문 소목차:** 1) 버그 탐지 도구의 한계 / 2) 요구·의도·도메인 적합성 평가 / 3) 품질 위험 및 출시 근거 / 4) 검증 가능한 제품 가설
- **사례·검증 계획:** 기능 로드맵과 PoC의 검증 기준; 시장 지불 의사·제품 효과 미검증

## 우선 집필·발행 순서

아래 12개 주제를 먼저 집필·발행하고, 나머지 주제는 카테고리·번호 순서로 발행했다. 개발·측정 근거가 없는 항목은 설계·검증 계획으로 작성했으며 구현 완료나 실측 성과를 뜻하지 않는다.

| 순위 | 번호 | 주제 | 우선 이유 |
|---|---|---|---|
| 1 | 4.03 | [AI 기반 개발에서 Validation이 중요해지는 이유](https://blog.noleunja.com/articles/validation-in-ai-development/) | 노른자랩의 차별화된 현장 문제의식 |
| 2 | 1.15 | [프로젝트 도메인을 빠르게 이해하는 방법](https://blog.noleunja.com/articles/understand-project-domain/) | 품질 전략과 직접 연결되는 질문 |
| 3 | 1.19 | [QA 프로세스가 없는 조직의 품질 체계 구축](https://blog.noleunja.com/articles/establish-qa-process/) | 실무 문제와 개선 경험 |
| 4 | 1.06 | [리스크 기반 품질 관리](https://blog.noleunja.com/articles/risk-based-quality-management/) | Jira 데이터 분석과 연결 |
| 5 | 1.21 | [Jira 사용 정착: 품질 데이터 수집 전에 확인할 업무 가치](https://blog.noleunja.com/articles/jira-adoption-and-quality-data/) | 도구 도입의 현실적인 문제 |
| 6 | 3.21 | [반복 테스트 30개 중 어떤 10개를 먼저 자동화할까?](https://blog.noleunja.com/articles/choose-first-ten-automations/) | 구체적 가상 사례로 설명 가능 |
| 7 | 4.21 | [AI가 요구사항과 코드와 테스트를 함께 만들 때 생기는 자기검증의 함정](https://blog.noleunja.com/articles/ai-self-verification-trap/) | 독립 Validation 필요성 |
| 8 | 4.22 | [사내 RAG와 온톨로지는 품질 질문에 어떻게 다르게 답하는가?](https://blog.noleunja.com/articles/rag-and-ontology-quality-questions/) | 품질 데이터의 관계와 추론 |
| 9 | 6.11 | [UI 컴포넌트의 크기와 간격 측정: QREL Cockpit 검증 설계](https://blog.noleunja.com/articles/qrel-ui-size-spacing-measurement/) | QREL Cockpit 기술 실험 |
| 10 | 6.21 | [QREL의 요구사항 분석·테스트 설계·실행·판정 분리 아키텍처](https://blog.noleunja.com/articles/qrel-analysis-design-execution-verdict/) | QREL의 설계 방향 |
| 11 | 4.23 | [에이전트의 작업 완료 보고를 신뢰할 수 있는 조건](https://blog.noleunja.com/articles/trust-agent-completion-reports/) | 오케스트레이션 운영 고민 |
| 12 | 5.21 | [문서·이슈 관리 시스템 이관의 데이터 무결성을 검증하는 방법](https://blog.noleunja.com/articles/verify-document-issue-migration/) | 비기능 품질의 실제 적용 |

## 공통 집필 기준

1. **문제 제기:** 실제 대화에서 나온 질문이나 문제의식부터 시작한다.
2. **기존 접근의 한계:** 단순 개념 설명 대신 어떤 상황에서 왜 부족한지 설명한다.
3. **실제 관찰·결정과 제안 구분:** 개인적 관찰을 산업 전체의 사실로 일반화하지 않는다. 설계 방향은 구현 사실이 아니다.
4. **사례와 검증:** 사례는 실제 확인된 사실, 익명화한 경험, 가상 예시, 실험 가설로 구별한다. 비교 실험은 환경·표본·측정 기준·미수행 조건을 명시한다.
5. **실무 적용:** 독자가 활용할 체크리스트, 템플릿, 결정 기준, 재현 가능한 실험 중 하나 이상으로 마무리한다.
6. **발행 검토:** 현재 기술 버전, 표준, 인용 출처, 실제 QREL 구현·실측 상태를 별도 확인한다. 사내 고객명·개인정보·비공개 데이터·보안 구성·인증정보는 게시하지 않는다.

### 대화 기반 근거 범위

- 2026-10-29: 자동화 도입 협상 역할극 (가상 수치).
- 2026-11-01~11-19: QA 프로세스 문서화·조직 역량, Jira 활용·위험 분석, 모바일 AI 자동화 아키텍처, 웹·모바일 QA 시스템.
- 2026-12-04~12-10: Rust 전환 검토, Orca 이벤트 기반 오케스트레이션 및 사용자 흐름 단위 작업 운영.
- 2026-12-15~12-16: 문서·이슈 이관, 도메인 이해, 미러링 UI 측정.
- 2026-12-18~12-21: Validation 수요 관찰, AI 보안 검증, AutoRAG·온톨로지, SDLC, 노른자랩 전문 브랜드 방향.

접근 가능한 이전 대화의 질문·요지를 기반으로 한 기획이며 전체 대화의 완전한 축어 기록이 아니다. 일부 날짜는 대화 요약의 한국시간 기준이며 세부 사실은 본문 집필 시 재확인한다. 회사 내부 메일·티켓의 세부 정보는 이 공개 문서의 근거로 사용하지 않았다.

## 콘텐츠 구성 전략

| 카테고리 | 콘텐츠의 역할 | 사업적 가치 |
|---|---|---|
| 품질 전략·프로세스 | 전문성과 방법론 확립 | 컨설팅·품질 진단 |
| 방법론·기법 | 체계적인 지식 축적 | 교육·검색 유입 |
| 자동화·API | 기술적 역량 증명 | 기술 용역·자동화 구축 |
| AI와 품질 | 미래 시장 선점 | 브랜드 차별화 |
| 비기능 품질 | 전문 영역 확장 | 품질 평가·검증 사업 |
| QREL 개발기 | 독자적인 기술 자산 증명 | 솔루션 판매 |

일반 QA 지식으로 검색 유입을 확보하고, AI와 품질, 품질 전략·프로세스, QREL 개발기를 중심으로 독자적인 전문성을 구축한다. 장기적으로 소프트웨어 품질 엔지니어링 지식 체계(Body of Knowledge)로 발전시키고 기술 서적, 교육, 컨설팅, QREL 기능에 재활용하는 것을 제안한다.

> 기존 카테고리별 20편을 유지하고 대화 기반 주제 3편씩을 추가했다. 집필 기획은 관련 포스트를 묶어 구체화한 것이며 QREL 개발기 항목은 구현 완료를 의미하지 않는다. 발행 상태와 공개 URL은 각 항목에 반영했다. 실제 제품 구현·실험 상태가 확인되지 않은 글은 그 범위를 본문에 명시했다.
