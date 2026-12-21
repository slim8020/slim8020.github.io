# 노른자랩 정적 블로그 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 기존 사이트 소스를 제거하고 문서 01–05의 정적 블로그·글 발행 구조를 구현한다.

**Architecture:** Python 표준 라이브러리로 글 메타데이터와 HTML 본문에서 정적 페이지·목록·사이트맵·RSS를 생성한다. 공개 브라우저에는 HTML·CSS·JS만 전달한다. 운영 산출물 `site/`와 초안 확인용 `preview/`를 분리한다.

**Tech Stack:** Python 3.9+, HTML, CSS, vanilla JavaScript. 외부 런타임·빌드 의존성 없음.

**Spec:** [사이트 구조](04-site-structure.md), [포스팅 템플릿](05-post-template.md)

## Global Constraints

- 브랜드: 노른자랩 / NOLEUNJA LAB, canonical 기준 `https://blog.noleunja.com`.
- 대표 주제 6개, 페이지당 12개, RSS 최대 20개.
- 최초 응답에 본문·목차·정적 탐색 제공. 초안·문서·작업 기록은 배포 제외.
- AI 결과를 사람 검토 완료로 표시하지 않음. 운영용 글은 실제 검토 정보가 있는 published 상태만 사용.
- 글이 없으면 홈 noindex, 빈 목록·허브·작성자 페이지와 링크 생성 안 함.
- 기존 문서와 Git 기록을 보존하고, 기존 공개 URL 목록을 삭제 전에 기록.

## Review Focus

- draft·reviewed·미래 발행 글이 운영 산출물·RSS·사이트맵에 섞이지 않는가.
- 악성 HTML·속성·URL·경로·JSON-LD 입력과 자산 심볼릭 링크를 거부하는가.
- 같은 발행 시각의 정렬, 12/13개 경계와 페이지별 canonical이 정확한가.
- 실패한 빌드가 기존 정상 산출물을 지우지 않는가.
- 운영·미리보기 및 글이 없는 상태에서 정적 링크·출처·작성자 표시가 사실과 일치하는가.

## Task 1: 콘텐츠 발행과 정적 출력

**Files:** `scripts/build.py`, `tests/test_build.py`, `content/site.json`, `templates/article/`

**Interfaces:** `build(source: Path, output: Path, preview: bool = False) -> dict`는 콘텐츠를 검증하고 완전한 산출물을 작성한다. source는 topics·authors 설정과 articles/{slug}/meta.json·body.html을 포함한다.

- [x] 초안 제외·빈 사이트·실제 발행·HTML 검증·페이지 이동·JSON-LD·빌드 실패 보존 테스트 작성.
- [x] `python3 -m unittest discover -s tests -v`를 실행해 구현 전 실패 확인.
- [x] 검증·정렬·템플릿 렌더링·XML·임시 디렉터리 빌드와 교체 구현.
- [x] 같은 테스트를 재실행해 통과 확인.

## Task 2: 브랜드 UI와 편집 흐름

**Files:** `assets/css/site.css`, `assets/js/site.js`, `assets/brand/`, `content/articles/`, `scripts/serve.py`

**Interfaces:** 생성기는 공통 assets만 복사하고, 공개되는 글의 자산만 글별 경로로 복사한다. preview는 초안을 명확히 표시하고 전 페이지 noindex·빈 sitemap/RSS로 생성한다.

- [x] 문서의 색상·홈·목차·글·모바일 스타일을 구현.
- [x] JS는 선택적 목차 강조·코드 복사만 맡기고 기본 읽기를 유지.
- [x] 사람 검토 전 상태를 명시한 콘텐츠 예시와 복사용 글 템플릿 작성.
- [x] 운영·미리보기 빌드, 링크·HTML 검사, HTTP 200/404·초안 제외 검사.
- [x] 최초에는 브라우저 비활성 제한을 기록했고, 이후 사용자 활성화 뒤 실제 데스크톱·모바일 검수와 수정을 완료. [검수 기록](08-ui-review.md) 참고.

## Task 3: 기존 소스 교체와 운영 문서

**Files:** 기존 정적 사이트 파일 전체 삭제, `README.md`, `.gitignore`, `.github/workflows/check.yml`, `docs/07-operations.md`, `docs/legacy-urls.csv`

**Interfaces:** 사용자는 build·preview·serve·test 명령을 표준 Python만으로 실행한다. 자동 검사는 산출물만 검증하고 자동 배포하지 않는다.

- [x] 기존 URL 목록 기록 후 docs·Git을 제외한 기존 소스 삭제.
- [x] 글 추가·검토·발행·배포 대상과 이전 URL 정책을 문서화.
- [x] 전체 테스트·운영/미리보기 빌드·정적 링크·JS 구문·diff 검사.
- [x] 독립 코드 리뷰 후 중요 문제를 재현 테스트와 함께 해결. 배포·사람 검토·화면 검수 제한은 운영 안내와 최종 전달에 기록.

## 실행 기록

- 사용자 요청으로 현재 체크아웃에서 브랜치 `build/noleunja-lab`을 생성해 작업한다.
- 실제 검토된 글이 없어 운영 빌드는 공개 글 0개로 시작한다. 초안 미리보기로 상세 페이지를 검토할 수 있다.
- 생성 도구를 도입하므로 작성 메타데이터는 JSON 한 곳을 원본으로 하고 제목·날짜·목차·구조화 데이터·목록을 함께 생성한다.
- 검증 결과: Python 18개, JavaScript 3개 테스트 통과. 운영 빌드 0개 글·4개 HTML, 미리보기 3개 초안·12개 HTML. 정적 링크와 HTTP 200/404 확인.
- 테스트 보정: 빈 사이트에서는 홈만 noindex이고 소개·편집 원칙은 색인 대상이므로 sitemap이 비어야 한다는 초기 테스트를 두 정보 페이지의 정확한 URL 검증으로 변경했다.
- 독립 리뷰의 중요 문제 2개(특수 HTML 선언을 이용한 검사 우회, 공통 자산 복사의 심볼릭 링크 추적)를 재현한 뒤 차단했다. 본문 선언·주석·처리 명령을 거부하고 공통 자산을 명시 목록으로 제한했다.
- 추가 검증으로 글 원본 루트의 심볼릭 링크도 차단하고 BlogPosting·BreadcrumbList를 같은 JSON-LD graph에 명시했다.
- 이 작업은 로컬 구현이다. 실제 사이트 배포·도메인 연결·검색 색인·사람의 글 검토는 수행하지 않았다. 최초 구현 시 브라우저가 꺼져 있었지만, 후속 작업에서 활성화된 브라우저로 데스크톱·모바일 48개 조합을 검수하고 발견한 문제를 수정했다. 최신 검사 수와 캡처는 [UI 검수 기록](08-ui-review.md)에 정리했다.
