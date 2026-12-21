# SEO·GEO 및 AI 콘텐츠 발행 기준

작성일·공식 자료 확인일: 2026-12-21 / 상태: 구현 전 제안 v0.1

페이지·URL·공개 파일의 구체적인 구조는 [사이트 구조](04-site-structure.md), 작성 필드·본문·HTML 출력은 [포스팅 템플릿](05-post-template.md)에서 명세한다. 이 문서는 공통 검색·검증 원칙을 다룬다.

## 1. 목표와 근거의 구분

SEO는 검색엔진이 글을 발견하고 이해해 관련 검색에 노출할 기반을 만드는 일이다. 이 문서에서 GEO는 생성형 검색·답변 서비스가 글을 발견하고 근거로 활용하기 쉽게 만드는 작업을 뜻한다.

Google은 생성형 검색에서도 기존 SEO 기반과 유용한 콘텐츠가 중요하다고 설명한다. 따라서 공개 HTML, 명확한 정보 구조, 근거 있는 글을 우선한다. 아래의 요약·비교표·적용 조건 설계는 독자 이해와 인용 편의를 위한 **노른자랩의 편집 제안**이며, AI 인용을 보장하는 공식 순위 공식은 아니다. [Google 생성형 검색 가이드](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

검색 색인·순위·AI 인용은 보장하지 않는다. `llms.txt`를 초기 필수 요건으로 잡지 않는다. 확인한 공식 가이드에 근거하지 않은 GEO 점수나 인용 보장 상품을 목표로 삼지 않는다.

## 2. HTML·CSS·JS 원칙

- 글마다 고정된 독립 URL과 완성된 HTML 파일을 둔다. 예: `/articles/test-automation-priorities/`.
- 본문·제목·목차·내부 링크·메타데이터는 최초 HTML 응답에 포함한다. JSON을 받은 뒤 JS가 본문을 그리는 방식을 발행의 기본으로 삼지 않는다.
- JS는 검색 보조, 목차 강조, 코드 복사 같은 편의 기능만 맡는다. JS가 꺼져도 글 전체를 읽고 링크를 이동할 수 있어야 한다.
- 각 글에 고유한 title, description, 절대 URL canonical을 둔다. canonical은 실제 배포 URL과 일치해야 한다.
- `lang="ko"`, 의미 있는 header/nav/main/article/aside/footer, 하나의 H1과 계층적인 제목을 사용한다.
- 이미지에는 설명에 맞는 alt, width, height를 지정한다. 의미 없는 장식은 빈 alt 또는 접근성 트리에서 제외한다.
- CSS·JS는 공통 파일로 분리하고 JS는 defer로 로드한다. 시스템 글꼴을 우선하며 외부 스크립트를 최소화한다.
- 목표 성능: 실제 이용자 데이터 75번째 백분위에서 LCP ≤ 2.5초, INP ≤ 200ms, CLS ≤ 0.1. Lighthouse는 진단 도구로 사용하고 점수를 검색 순위·AI 인용의 보증으로 해석하지 않는다. [Core Web Vitals 기준](https://web.dev/articles/vitals)

## 3. 발견·색인·이전

운영 사이트 구현 단계에서 아래를 반영한다. 이번 디자인 보드는 이 설정을 배포하지 않는다.

| 항목 | 기준 |
|---|---|
| 도메인 | canonical, 내부 링크, sitemap, 구조화 데이터는 `https://blog.noleunja.com`으로 통일 |
| sitemap.xml | 공개 canonical URL만 수록. lastmod는 실제 유의미한 수정 시 갱신 |
| robots.txt | 공개 글의 검색 크롤링 허용. 차단 설정과 noindex의 차이를 구분 |
| 응답 | 실제 글은 200, 없는 글은 올바른 404. 오류 페이지를 200으로 응답하지 않음 |
| 미발행 자료 | 시안·초안은 운영 공개 대상에서 제외. 공개 시 noindex, sitemap에서 제외 |
| 내부 링크 | 홈 → 주제 허브 → 글. 실제 a href 링크로 탐색 가능 |
| 운영 등록 | 배포 후 Google Search Console·네이버 서치어드바이저에 소유권 확인·사이트맵 제출 |
| 공유 | 실제 이미지가 있을 때 OG·공유 메타데이터를 구성하고 URL·이미지 응답 확인 |

기존 사이트를 지우기 전, 기존 공개 URL과 새 글의 대응표를 만든다. 같은 주제를 이전한 경우에만 의미상 대응하는 페이지로 이동시킨다. 관련 없는 URL을 모두 홈으로 보내지 않는다. 호스팅이 지원하는 영구 리디렉션을 검토하며, GitHub Pages에서 경로별 서버 리디렉션이 필요한 경우 호스팅·엣지 계층을 별도로 결정한다. 이번 문서는 기존 검색 평가가 자동 승계된다고 가정하지 않는다.

## 4. 구조화 데이터

글에는 `BlogPosting`, 경로에는 `BreadcrumbList`, 사이트에는 실제 정보에 맞는 `WebSite`·`Organization`을 검토한다. 핵심 속성은 headline, description, URL, author, publisher, datePublished, dateModified, inLanguage다. 작성자는 실제 기여 주체에 맞춰 Person 또는 Organization으로 표현한다.

작성자·날짜·이미지·발행자 정보는 화면과 일치해야 한다. 존재하지 않는 검토자·실험·경력을 마크업하지 않는다. FAQ가 필요하면 독자에게 필요한 질문에 답하되, 모든 글에 FAQ나 FAQPage를 강제하지 않는다. 구조화 데이터는 검색 결과 표시나 AI 인용을 보장하지 않는다. [Article 가이드](https://developers.google.com/search/docs/appearance/structured-data/article), [구조화 데이터 정책](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

최종 구현 시 JSON-LD는 화면 콘텐츠와 동일한 메타데이터에서 생성하고, JSON 구문 검증·Rich Results Test·배포 URL 검사를 수행한다. 미발행 디자인 예시에는 운영용 BlogPosting을 넣지 않는다.

## 5. GEO를 고려한 글 구조 — 편집 제안

1. 독자의 질문이 드러나는 구체적인 제목.
2. 도입부에서 핵심 답변 2–4문장과 적용 범위.
3. 독자·선행 지식·제품 버전·실험 환경 등 필요한 조건.
4. 독립적으로 이해되는 절: 정의 → 판단 기준 → 실행 방법 → 예시.
5. 비교가 필요할 때 표, 절차가 있을 때 순서 목록. 코드에는 언어·실행 조건.
6. 결과의 한계와 적용하지 말아야 할 조건.
7. 주장 가까이 공식 문서·원문 링크. 자체 실험은 방법·원자료·일자를 연결.
8. 실제 작성 주체, 검토 여부, 발행·수정일, AI 활용 범위, 관련 글.

한 문단을 떼어 읽어도 대상과 조건을 알 수 있게 쓴다. 약어는 처음에 풀어 쓴다. 질문마다 비슷한 페이지를 양산하지 않고 같은 검색 의도는 하나의 충실한 문서로 다룬다. 브랜드명·용어를 일관되게 사용하고, 의미 있는 관련 글끼리 연결한다.

## 6. AI 콘텐츠 발행 흐름

**주제·독자·질문 정의 → 근거 자료 확보 → AI 초안 → 사실·코드 검증 → 편집 검토 → HTML 생성 → 검증 → 발행**

Google은 AI를 활용한 콘텐츠에도 정확성과 품질을 요구하며 발행 전 사실 확인을 강조한다. 가치를 더하지 않는 대량 생성은 스팸 정책 위반이 될 수 있다. AI 사용 여부보다 독자에게 주는 가치와 검증을 발행 기준으로 삼는다. [Google AI 콘텐츠 지침](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)

각 글에 준비할 데이터:

| 필드 | 기준 |
|---|---|
| slug / title / description | 중복되지 않고 내용과 일치 |
| category / topics / platforms | 대표 카테고리 하나, 세부 주제·대상 플랫폼. [분류 기준](03-content-strategy.md) 참고 |
| audience / question | 독자·해결 질문 명시 |
| summary / scope | 핵심 답변과 적용 조건 |
| author | 실제 작성 책임 주체. 사람 이름·이력 임의 생성 금지 |
| reviewer / reviewedAt | 실제 검토가 있을 때만 기록·노출 |
| publishedAt / modifiedAt | 실제 발행·내용 수정에 맞는 날짜와 시간대 |
| sources | 원문 URL, 확인일, 뒷받침하는 주장 |
| evidence | 실험·코드 실행 결과가 있으면 재현 조건과 자료 |
| aiAssistance | AI 사용 범위와 사람 검토 사실을 정확히 설명 |
| status | draft → reviewed → published. 실제 검토 근거가 있어야 상태 변경 |

초기에 별도 CMS·런타임 프레임워크를 도입하지 않는다. 콘텐츠 메타데이터와 HTML을 관리하며, 반복 작성이 부담이 되는 시점에 간단한 발행 스크립트를 검토한다. 향후 자동 생성 시 텍스트·속성·JSON-LD를 문맥에 맞게 이스케이프하고, AI 출력의 임의 script·이벤트 속성을 실행 가능한 HTML로 삽입하지 않는다. AI API 키는 공개 저장소·브라우저 JS에 넣지 않는다.

발행 보류 조건: 확인되지 않은 출처, 근거 없는 수치, 실행하지 않은 코드를 검증 완료로 표시, 다른 글을 재서술한 것 외에 추가 가치가 없음, 제목과 본문의 불일치, 허위 작성·검토 정보.

## 7. 구현 후 검증·측정

- 최초 응답 HTML에 제목·본문·링크가 있는지 확인하고 JS 비활성 상태에서 읽기를 확인한다.
- 모바일 390px와 데스크톱에서 본문·표·코드·목차·키보드 포커스를 점검한다.
- canonical·sitemap·robots·JSON-LD·실제 응답 상태·404·내부 링크를 확인한다.
- Search Console URL 검사와 Rich Results Test를 실행한다. 색인은 배포 후 별도로 관찰한다.
- SEO: 색인된 글, 관련 질의 노출·클릭, 유입 글, 주제별 탐색을 확인한다.
- GEO: 고정된 소수의 실제 질문에 대한 출처 링크·브랜드 언급을 날짜·서비스와 함께 기록한다. 동일 질문도 답이 달라질 수 있어 추세로 해석한다.
- AI 검색 유입은 식별 가능한 referrer에 한해 측정한다. referrer가 없거나 변형되는 유입을 전부 식별할 수 있다고 가정하지 않는다.
- 사업 성과는 공식 홈페이지로의 이동과 실제 상담 전환으로 검토한다. 조회수만으로 성공을 판단하지 않는다.

이 문서의 체크 항목은 앞으로 수행할 구현·배포 검증이다. 이번 시안 작성으로 완료된 항목이 아니다.
