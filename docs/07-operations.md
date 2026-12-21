# 노른자랩 블로그 운영·글 발행

작성일: 2026-12-21 / 상태: 구현된 로컬 실행·발행 안내

## 1. 구현 구성

사이트는 기본 HTML·CSS·JS로 제공한다. 작성 도구에는 Python 표준 라이브러리만 사용한다. JavaScript는 목차 현재 위치 표시와 코드 복사만 담당하며, 읽기와 탐색은 정적 HTML로 동작한다.

원본은 `content/`와 `assets/`, 운영 산출물은 `site/`, 초안 미리보기는 `preview/`다. `docs/`·`templates/`·테스트·원본 JSON과 본문 파일을 운영 서버에 올리지 않는다.

메타데이터를 하나의 원본에서 출력하기 위해 [사이트 구조](04-site-structure.md)의 수동 HTML 작성안에서 생성 도구를 도입했다. 글마다 `meta.json`과 `body.html`을 관리하고, 화면·메타 태그·JSON-LD·목록·XML을 함께 만든다. 브라우저에 JSON을 받아 본문을 그리는 구조가 아니다.

## 2. 로컬 실행

```sh
python3 scripts/build.py
python3 scripts/serve.py --port 4174
```

위 주소는 `http://127.0.0.1:4174`다. 로컬 서버는 재빌드 결과가 캐시되지 않도록 `Cache-Control: no-store`를 응답한다. 초안을 보려면 다른 터미널에서 다음을 실행한다.

```sh
python3 scripts/build.py --preview
python3 scripts/serve.py --preview --port 4175
```

초안 미리보기 주소는 `http://127.0.0.1:4175`다. 두 산출물은 서로 덮어쓰지 않는다. 서버를 켠 상태에서 원본을 수정했다면 build 명령을 다시 실행하고 페이지를 새로고침한다. 자동 감시·라이브 리로드는 도입하지 않았다.

## 3. 새 글 만들기

1. `templates/article/`을 `content/articles/{slug}/`로 복사한다.
2. `meta.json`의 slug와 디렉터리명을 같게 맞춘다.
3. [포스팅 템플릿](05-post-template.md)의 작성 카드·유형별 기준에 따라 필드를 채운다.
4. `body.html`에 H2·H3 제목과 고유 ID, 문장·예시·근거를 작성한다.
5. `python3 scripts/build.py --preview`로 오류를 확인한다.
6. 화면·사실·근거·코드·접근성·공개 범위를 실제로 검토한다.

본문에 제목 H1, script, iframe, 폼, 스타일·이벤트 속성, 선언문·처리 명령·HTML 주석을 직접 넣지 않는다. 작업 메모는 공개 본문 밖에서 관리한다. 본문 HTML은 허용한 태그와 속성만 받으며 제목·요약·작성자·날짜·핵심 답변·참고 자료는 생성기가 붙인다.

참고 자료는 `sources`에 자료명·URL·확인일·뒷받침하는 주장을 적고, 필요한 문장 가까이에 본문 링크도 추가한다. QREL 비공개 자료는 일반 독자가 열 수 있는 공개 출처로 취급하지 않는다.

## 4. 필드 형식

대표 카테고리 ID:

```text
quality-strategy         품질 전략·프로세스
test-methods             방법론·기법
automation-api           자동화·API
ai-quality               AI와 품질
non-functional-quality   비기능 품질
qrel                     QREL 개발기
```

실제 검토를 마쳤을 때의 필드 형식은 아래와 같다. 대괄호 설명을 실제 값으로 대체해야 하며 예시 자체를 발행 정보로 쓰지 않는다.

```json
{
  "author": "noleunja-lab",
  "reviewer": {
    "name": "[실제 검토자]",
    "mode": "self",
    "scope": "[실제로 확인한 사실·근거·코드 등의 범위]"
  },
  "reviewedAt": "[검토 시각: 시간대 포함 ISO 8601]",
  "publishedAt": "[실제 발행 시각: 시간대 포함 ISO 8601]",
  "aiAssistance": {
    "used": true,
    "tasks": "[AI가 실제로 맡은 작업]",
    "humanReview": "[사람이 실제 확인한 범위]"
  }
}
```

`self`는 사람의 자체 검토, `peer`는 별도 사람 검토다. 실제 사람이 수행한 범위만 기록한다. 게시 지시에 따라 AI 검토로 발행하는 경우는 `ai`로 구분하고 검토자에 실제 AI 주체와 확인 범위를 적는다. 이때 `aiAssistance.used`는 true, `humanReview`는 null 또는 빈 값이어야 하며 화면에도 사람의 별도 검토 미수행을 표시한다. 생성기의 검증은 필드와 형식의 검증이며 검토의 진실성을 대신 증명하지 않는다.

실제 개인이 작성 책임을 맡으면 `content/site.json`의 authors에 해당 ID·이름·type `Person`·소개를 등록한다. 조직 작성자로 `noleunja-lab`을 선택하면 화면에도 조직 작성자로 표시된다. 필요 없는 작성자 페이지는 생성하지 않는다.

## 5. 상태와 발행

| 상태 | 운영 빌드 | 로컬 미리보기 |
|---|---|---|
| `draft` | 제외 | 검토용 초안 표시 |
| `reviewed` | 제외 | 미발행 상태로 표시 |
| `published`, 발행 시각이 과거 | 검토 정보·본문·자산 검증 후 포함 | 포함. 미리보기 전체는 검색 제외 |
| `published`, 발행 시각이 미래 | 제외 | 발행 전 상태로 표시 |

발행은 자동으로 예약 실행하지 않는다. 미래 시각을 넘겨도 다음 운영 빌드가 실행되어야 산출물에 포함된다.

발행 준비를 마쳤으면 `status`를 `published`로 바꾸고 운영 빌드를 실행한다. 최초 공개 때 발행 시각을 맞추며 slug를 유지한다. 코드 검사에 통과했다고 글이 실제 서비스에 배포되거나 검색엔진에 색인된 것은 아니다.

초기 초안 3편은 2026-12-21 사용자의 게시 지시에 따라 공식 출처를 대조하고 가상 예시·적용 범위를 보강해 공개한다. 작성 주체는 조직인 노른자랩, 검토 방식은 AI 검토로 기록하며 사람의 별도 검토를 받았다고 표시하지 않는다. 공개 글이 생기면 홈의 noindex가 해제되고 목록·해당 주제 허브·작성자·사이트맵·RSS가 함께 생성된다. 미리보기와 404 화면은 검색 제외를 유지한다.

## 6. 이미지·파일과 관련 글

- 공개할 파일을 `content/articles/{slug}/assets/`에 둔다.
- `meta.json`의 `assets` 배열에 파일명을 명시한다. 목록에 없는 파일은 복사하지 않는다.
- 본문에서는 `/assets/articles/{slug}/{파일명}`으로 참조한다.
- 이미지에 실제 width·height와 적절한 alt를 넣는다.
- 허용 형식은 PNG·JPEG·WebP·AVIF·GIF·PDF·TXT·CSV다. 실행 가능한 HTML·JS·SVG 원본은 글 자산으로 받지 않는다.
- 심볼릭 링크와 상위 경로 참조는 허용하지 않는다. 공개할 글의 명시된 자산만 복사한다.
- 공통 자산도 `scripts/build.py`의 `SHARED_ASSETS` 목록에 있는 CSS·JS·파비콘만 복사한다. 공통 자산을 추가할 때 목록을 갱신하고 검증한다. 공통 자산 트리에 심볼릭 링크나 목록 밖 파일이 있으면 빌드가 실패한다.
- `relatedArticles`에는 공개된 관련 글 slug를 최대 3개 넣는다. 미발행·없는 글은 관련 글 화면에 노출하지 않는다.
- 대표 글은 `content/site.json`의 `featured`에 slug를 지정한다. 운영 빌드에 포함된 글일 때만 대표 글로 표시한다.

## 7. 수정·제외

실질적인 내용·근거를 바꿀 때만 `modifiedAt`과 수정 이력을 추가한다.

```json
{
  "modifiedAt": "[시간대가 있는 실제 수정 시각]",
  "changeLog": [
    {"date": "[YYYY-MM-DD]", "summary": "[무엇을 왜 수정했는지]"}
  ]
}
```

수정일은 최초 발행일 이후여야 하며 미래일 수 없다. 발행 순서와 RSS의 최초 발행일은 유지한다. 검토 정보도 실제 변경 검토에 맞게 갱신한다.

발행 글을 draft로 되돌리거나 원본을 제거한 후 다시 빌드하면 이전 산출물·목록·사이트맵·RSS에서 제외된다. 글 삭제 전에는 필요한 안내·대체 URL·이전 정책을 검토한다. 빌드에 실패하면 기존 정상 산출물을 보존한다.

## 8. 검사와 배포

```sh
python3 -m unittest discover -s tests -v
python3 scripts/build.py
python3 scripts/build.py --preview
node --check assets/js/site.js
node --test tests/site.test.cjs
```

Node 명령은 설치된 환경에서 JS 구문을 확인하는 선택 검사다. 사이트 빌드·로컬 서버에는 Node가 필요하지 않다. GitHub Actions는 Ubuntu·Python 3.12에서 테스트와 빌드를 수행하고 master에 반영된 운영 산출물만 GitHub Pages로 배포한다. PR에서는 검사만 수행한다.

실제 화면의 선택적 회귀 검사는 `tests/browser_audit.py`로 실행한다. 활성화된 Orca 브라우저와 로컬 서버가 필요하다. 명령과 실제 검수 결과는 [UI 검수 기록](08-ui-review.md)을 참고한다.

실제 배포 대상은 `site/`의 내용이다. `preview/`, 저장소 루트, `docs/`, `content/`를 배포하지 않는다. GitHub Pages를 사용한다면 이 산출물을 배포하는 방식으로 설정해야 한다. 생성된 `CNAME`은 `blog.noleunja.com`이며 DNS·HTTPS가 구성되었다는 보증은 아니다.

공개 전 확인:

- 실제 작성·검토 정보, 첫 공개 글과 홈 색인 설정.
- 실제 문의·오류 제보 경로와 공식 홈페이지 안내.
- 커스텀 도메인·HTTPS·정상 페이지 200·없는 경로 404.
- sitemap·RSS·canonical·JSON-LD의 배포 URL 일치.
- 모바일·데스크톱·키보드·JS 비활성 상태의 화면과 동작.
- Search Console·서치어드바이저 등록과 배포 후 실제 URL 검사.

## 9. 기존 소스와 URL

기존 추적 소스 296개를 제거했다. 삭제 전 HTML URL 125개를 [legacy-urls.csv](legacy-urls.csv)에 기록했고, 현재 교체안에서는 `retire`로 분류했다. 새 글로의 의미상 이전이 정해지지 않아 무관한 홈으로 리디렉션하지 않는다. 교체 사이트를 배포하면 유지하지 않은 URL은 404 대상이다.

이전 검색 평가가 자동으로 유지된다고 가정하지 않는다. 기존 글을 의미상 이어받는 새 글이 생기면 대응표를 갱신하고, 호스팅에서 지원하는 영구 리디렉션을 별도로 설정한다. 기존 코드는 Git 기록으로 확인할 수 있다.
