# 배포 (Cloudflare Pages)

2026-12-22부터 블로그도 Cloudflare Pages로 배포한다. 아래 GitHub Pages 절차는 이전 기록이다.

- 블로그: Pages 프로젝트 `noleunja-blog`, 빌드 `python3 scripts/build.py && rm site/.build-output`, 출력 `site`, production branch `master`, 도메인 blog.noleunja.com(CNAME → noleunja-blog.pages.dev, 프록시).
- 홈페이지: Pages 프로젝트 `noleunja`, 빌드 `python3 scripts/build_homepage.py`, 출력 `homepage-site`, 도메인 noleunja.com·www.noleunja.com.
- 두 프로젝트 모두 저장소 루트의 `functions/_middleware.js`(국가별 언어 분기)를 쓰고, 빌드 출력의 `_routes.json`으로 `/`에서만 실행한다.
- GitHub Actions(`check.yml`)는 테스트와 빌드 검사만 하고 배포하지 않는다.
- 배포 후 확인: `/?lang=en`이 302 → `/en/`과 `lang` 쿠키, `/en/` 200, 커스텀 도메인 응답에 noindex가 없음, `*.pages.dev`는 noindex.

## (이전) GitHub Pages 배포

대상 저장소: `slim8020/slim8020.github.io`

운영 주소: `https://blog.noleunja.com`

## 배포 경로

`.github/workflows/check.yml`이 Python·JavaScript 테스트와 운영·미리보기 빌드를 검사한 뒤, master의 `site/`만 Pages 아티팩트로 업로드한다. deploy 작업은 github-pages 환경과 Pages 전용 권한을 사용한다. PR과 다른 브랜치는 운영 사이트를 배포하지 않는다.

GitHub Pages의 Build and deployment Source는 GitHub Actions로 설정한다. 저장소 루트를 Jekyll로 배포하는 이전 branch 방식은 사용하지 않는다. `preview/`, `content/`, `docs/`, `templates/`는 업로드하지 않는다.

## 도메인

- DNS CNAME: `blog.noleunja.com` → `slim8020.github.io`.
- GitHub Pages custom domain: `blog.noleunja.com`.
- HTTPS 인증서가 발급된 상태에서 HTTPS 강제를 활성화한다.
- 생성되는 canonical·RSS·사이트맵·CNAME의 도메인은 `content/site.json`에서 정한 운영 주소와 일치한다.

위 설정은 실제 API 상태와 배포 URL 응답을 확인해야 완료로 판단한다. DNS 설정은 이번 배포 준비 확인 시 이미 GitHub Pages를 가리키고 있었다.

## 공개 글

초기 배포는 공개 글 0개로 시작했으며, 이후 사용자 지시에 따라 개념 안내 3편을 출처 대조·보강 후 게시한다. AI 검토 방식과 사람의 별도 검토 미수행을 정확히 안내한다. 공개 글이 있는 운영 빌드는 홈·글·목록의 검색 색인을 허용하고 사이트맵·RSS에 포함한다. 미리보기·404 페이지는 noindex를 유지한다. 실제 검색 색인 여부는 배포 성공과 별도로 확인해야 한다.

## 배포 후 확인

1. Actions의 check·deploy 작업이 성공했는지 확인한다.
2. https://blog.noleunja.com/ 및 소개·편집 원칙·CSS·JS 응답과 내용을 확인한다.
3. 없는 글과 초안·원본·문서 경로는 404인지 확인한다.
4. canonical·robots·sitemap·RSS와 첫 발행 상태를 확인한다.
5. 실제 도메인에서 모바일·데스크톱 화면을 다시 열어 본다.

새 배포 실패 시 마지막 성공 배포는 유지된다. 원격 master가 바뀌었으면 강제 푸시하지 않고 최신 변경을 확인·통합한다. 이전 URL 목록은 [legacy-urls.csv](legacy-urls.csv)에 있으며, 현재 교체안은 의미상 대응 글 없이 홈으로 리디렉션하지 않는다.
