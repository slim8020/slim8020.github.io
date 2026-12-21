# 공식 홈페이지와 QREL 소개

## 설계와 공개 범위

사용자 요구: noleunja.com은 한 페이지로 구현하고 QREL 저장소를 참고해 제품을 설명한다. 소스는 이 리포지토리에서 관리하고 Cloudflare Pages를 사용한다. blog.noleunja.com은 기존 GitHub Pages 배포를 유지한다.

HTML·CSS만으로 주요 내용과 탐색을 제공한다. 기존 브랜드의 노른자 `#F5B800`, 남색 `#172B4D`, 흰색 `#FFFFFF`, 보조색 `#526174`·`#F4F6F8`을 사용한다. 시스템 한글 글꼴과 왼쪽 정렬을 유지한다. 큰 제목과 QA 흐름 도식에 시각적 비중을 두고 반복 카드·장식 애니메이션은 쓰지 않는다.

```text
브랜드                          QREL / 개발 현황 / FAQ / 기술 블로그
품질의 근거를                   자료 → 요구사항 → TC
하나의 흐름으로.                판정 → 이슈 후보 → 회귀
브랜드 설명 / 제품 보기 / 블로그
QREL 정의와 대상 독자
현재 가능한 일                  Tower / Cockpit 역할
10단계 QA 흐름
구현 범위 / 개발 예정 범위
자주 묻는 질문
기술 블로그 / 브랜드
```

브랜드는 웹·모바일·앱의 Software Quality Engineering을 다룬다. QREL은 개발 중인 통합 AI QA 플랫폼으로 소개한다. 제품을 정식 출시했거나 누구나 가입·다운로드할 수 있다고 표현하지 않는다. 고객·수익·성능 개선 수치를 만들지 않는다. 연락처와 데모 주소는 제공되지 않아 임의로 만들지 않는다.

QREL `main`의 README와 PRD·PLAN을 2026-12-21 확인했다. README blob `193637e1bf0254318dc4e523b02f3d2dade57477`, 조회 시 main tree `4bdbc12cc08eee6562a0dd13d7b3c7a8865bad1f`. 원본 저장소는 비공개이므로 코드·스크린샷·운영 정보는 복제하지 않고 사용자 지시에 따라 제품 수준 설명만 작성한다. 독자가 접근할 수 없는 저장소를 공개 CTA로 쓰지 않는다.

- 구현 범위: 프로젝트·차수, 요구사항·검증 계획·준비사항·리뷰, TC 작성·버전·근거·Excel, Tower 수동 판정·이력, 내부 이슈 후보, 회귀 대상·이전 차수 비교.
- 개발 예정: 실제 AI 실행기 연동, Cockpit의 TC 실행, 실제 Jira 등록·동기화, 결과서 생성·확정. PRD의 목표 기능을 현재 제공 기능과 혼동하지 않는다.
- Cockpit은 Windows·macOS용 테스터 PC 앱이며, 실기기 실행 계획은 USB Android·iOS다. 웹·데스크톱 앱까지 자동 실행한다고 설명하지 않는다.

## 구현 계획

1. `homepage/index.html`, `styles.css`, `404.html`, 검색·Cloudflare 설정 파일을 작성한다. FAQ는 네이티브 details를 쓴다. 제목·설명·canonical·Open Graph·Organization/WebSite/SoftwareApplication JSON-LD와 sitemap을 제공한다.
2. `scripts/build_homepage.py`에서 명시한 공개 파일과 공통 favicon만 `homepage-site/`로 복사하고 기존 링크 검사를 재사용한다. 생성기·원고·문서·블로그 산출물은 배포하지 않는다. 출력은 임시 디렉터리에서 검증한 뒤 교체한다.
3. 빌드의 배포 경계·실패 시 보존·검색 메타데이터를 테스트하고, 기존 블로그 테스트를 함께 실행한다. 320·390·768·1440px에서 실제 브라우저로 검수한다.
4. Cloudflare Pages의 Git 연동은 리포지토리 루트 / 빌드 `python3 scripts/build_homepage.py` / 출력 `homepage-site` / production branch `master`로 설정한다. 계정 연결 후 Custom domains에서 noleunja.com을 추가한다. 기존 blog DNS와 GitHub Pages 설정은 변경하지 않는다.

## 운영과 검증

```sh
python3 scripts/build_homepage.py
python3 scripts/serve.py --homepage --port 4176
python3 -m unittest discover -s tests -v
```

Cloudflare 대시보드에서 **Workers & Pages → Create application → Pages → Import an existing Git repository**로 이 리포지토리를 연결한다. Framework preset은 None, Root directory는 기본값, 위 빌드 명령·출력 경로를 입력한다. Python 3.12 이상을 사용한다. 배포 후 Custom domains에서 noleunja.com을 연결한다. apex 도메인의 CNAME은 대시보드 연결 과정에서 생성한다. DNS만 먼저 추가하지 않는다.

Cloudflare 미리보기와 pages.dev 보조 주소에는 `_headers`로 noindex를 적용한다. 운영 HTML의 canonical은 항상 https://noleunja.com/이며 운영 커스텀 도메인은 색인을 허용한다. 404는 noindex다. 실제 검색 색인 여부는 별도로 확인한다.

호스팅 계정의 인증 상태와 도메인 활성화는 실제로 확인한 결과만 보고한다. 로컬 구현 완료와 공개 배포 완료를 구분한다.

참고: [Pages 빌드 설정](https://developers.cloudflare.com/pages/configuration/build-configuration/), [커스텀 도메인](https://developers.cloudflare.com/pages/configuration/custom-domains/).

## 구현 검수 기록

- Python 26개·JavaScript 3개 테스트 통과. 블로그 운영 빌드 3편·HTML 13개와 미리보기 빌드 정상.
- 홈페이지 배포 파일은 HTML 2개를 포함해 7개로 제한. 기존 출력 보존·덮어쓰기 경계와 검색 메타데이터 검사 통과.
- 실제 브라우저 320·390·768·1440px에서 가로 넘침·고유 H1·앵커·44px 조작 영역 확인. 태블릿의 짧은 메뉴 링크를 44px로 보완 후 재검사 통과.
- FAQ 펼치기와 키보드 본문 건너뛰기 통과. [모바일 화면](qa/homepage-390.png), [데스크톱 화면](qa/homepage-1440.png), [검수 결과](qa/homepage-browser.json).
- 별도 코드 검토에서도 수정이 필요한 사항이 발견되지 않았다. 제품 자체의 실행·외부 연동을 테스트했다는 의미는 아니다.

## 배포 기록

- 2026-12-21 Cloudflare Pages 프로젝트 `noleunja`를 slim8020 GitHub 계정의 이 리포지토리에 연결했다. 빌드 `python3 scripts/build_homepage.py`, 출력 `homepage-site`, production branch `master`.
- 첫 배포 커밋 `ac37b64`. https://noleunja.com/ 200, canonical 일치, 색인 허용. noleunja.pages.dev는 noindex. 리포지토리 소스 파일은 배포되지 않았고, 없는 경로는 404, blog.noleunja.com은 200으로 유지된다.
- www.noleunja.com도 같은 프로젝트에 연결했다(CNAME www → noleunja.pages.dev, 200). 리디렉션 없이 같은 페이지를 제공하며 canonical은 https://noleunja.com/이다.

## 방문 분석과 검색

- Cloudflare Web Analytics(쿠키 없음): noleunja.com은 Pages 프로젝트 설정에서 자동 삽입, blog.noleunja.com은 `content/site.json`의 `analyticsToken`으로 운영 빌드에만 비콘을 넣는다. 로컬 미리보기는 집계하지 않는다.
- Google Search Console: `sc-domain:noleunja.com` 도메인 속성(Cloudflare DNS TXT로 인증, 레코드 삭제 금지). 두 사이트의 sitemap.xml을 제출했다.
