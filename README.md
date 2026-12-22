# 노른자랩 공식 홈페이지·기술 블로그

**NOLEUNJA LAB · Software Quality Engineering**

HTML·CSS·JavaScript로 제공하는 정적 블로그입니다. Python 표준 라이브러리로 글·주제 허브·작성자·목차·검색 메타데이터·사이트맵·RSS를 함께 생성합니다. npm 설치나 브라우저에서 실행되는 프레임워크가 필요하지 않습니다.

공식 홈페이지 `noleunja.com`도 이 저장소의 `homepage/`에서 관리합니다. QREL 제품 소개를 담은 한 페이지이며 Cloudflare Pages용 산출물은 `homepage-site/`입니다. 블로그의 `site/`와 별도로 빌드·배포합니다.

```sh
python3 scripts/build_homepage.py
python3 scripts/serve.py --homepage --port 4176
```

홈페이지의 공개 범위·QREL 설명 근거·Cloudflare Pages 설정은 [공식 홈페이지 안내](docs/10-homepage.md)를 참고합니다.

## 실행

Python 3.9 이상에서 실행합니다. 새 환경에는 Python 3.12 이상을 권장합니다.

```sh
# 운영 산출물: 검토·발행한 글만 포함
python3 scripts/build.py
python3 scripts/serve.py

# 별도 터미널: 초안을 포함한 로컬 미리보기
python3 scripts/build.py --preview
python3 scripts/serve.py --preview --port 4175

# 자동 검사
python3 -m unittest discover -s tests -v

# Node가 있는 환경에서 선택적으로 JS 동작 검사
node --test tests/site.test.cjs
```

운영 산출물은 `http://127.0.0.1:4174`, 위 명령의 초안 미리보기는 `http://127.0.0.1:4175`에서 확인합니다. 로컬 서버는 외부 인터페이스에 노출하지 않습니다. 기존 서버를 종료할 때는 해당 터미널에서 `Ctrl+C`를 누릅니다.

현재 운영 사이트에는 사용자의 게시 지시에 따라 출처를 대조하고 보강한 개념·설계 안내 글 138편이 공개되어 있습니다. AI 검토와 사람 검토를 구분해 표시하며 사람의 별도 검토를 받았다고 기록하지 않습니다. 홈·공개 글·목록은 검색 색인을 허용하고 사이트맵·RSS에 포함합니다. 미리보기는 계속 모든 페이지가 `noindex`이고 sitemap·RSS에 글을 내보내지 않습니다.

## 글 추가

```sh
cp -R templates/article content/articles/my-article-slug
```

`meta.json`의 slug를 폴더명과 맞추고 제목·분류·요약·조건·근거를 채운 뒤 `body.html`을 작성합니다. 첫 작성은 `draft`를 유지합니다. 미리보기에서 검토하고 실제 작성·검토 주체, 검토 방식과 날짜를 기록한 뒤 게시 지시에 따라 `published`로 전환합니다. AI 단독 검토는 `reviewer.mode: ai`, `aiAssistance.humanReview: null`로 기록하며 사람 검토 완료로 표현하지 않습니다. 날짜가 미래이면 운영 빌드에서 제외됩니다.

`meta.json`이 제목·작성자·날짜·구조화 데이터·목록의 원본입니다. `site/`·`preview/`의 생성된 HTML을 직접 수정하지 않습니다. 글 이미지는 해당 글의 `assets/`에 두고 `meta.json`의 `assets` 목록에 공개할 파일명만 명시합니다.

## 구성

| 경로 | 역할 |
|---|---|
| `content/site.json` | 브랜드·주제·작성자·대표 글 설정 |
| `content/articles/{slug}/meta.json` | 글 메타데이터·상태·근거 |
| `content/articles/{slug}/body.html` | 본문 HTML 원본 |
| `templates/article/` | 복사용 새 글 골격 |
| `assets/` | 공통 CSS·JS·브랜드 자산 |
| `scripts/` | 생성기와 로컬 정적 서버 |
| `tests/` | 발행·출력·HTTP 검증 |
| `site/` | 운영 산출물. 배포는 이 폴더의 내용만 사용 |
| `preview/` | 초안 확인용 산출물. 배포 제외 |
| `docs/` | 브랜드·설계·운영 문서. 배포 제외 |

GitHub Actions는 테스트와 두 빌드를 검사하고, `master`에 반영된 운영 산출물 `site/`만 GitHub Pages로 배포합니다. PR에서는 배포하지 않습니다. 수동 workflow_dispatch 실행도 master에서 지원합니다. 도메인은 `blog.noleunja.com`이며 저장소 루트·초안 미리보기·문서는 배포에 포함하지 않습니다.

## 문서

- [문서 목차](docs/README.md)
- [사이트 구조](docs/04-site-structure.md)
- [포스팅 템플릿](docs/05-post-template.md)
- [운영·글 발행 안내](docs/07-operations.md)
- [데스크톱·모바일 UI 검수](docs/08-ui-review.md)

기존 사이트의 코드·글·라이브러리는 제거했습니다. 삭제 전 HTML URL 125개는 [URL 목록](docs/legacy-urls.csv)에 남겼으며 자동 홈 리디렉션은 만들지 않았습니다. Git 기록과 새 문서는 보존했습니다.
