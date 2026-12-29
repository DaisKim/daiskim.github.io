# DaisKim 보안·AI 노트

`https://daiskim.github.io` — 정보보안 취약점·해킹 사고와 온프레미스 AI 인프라 동향을 정리한 정적 블로그입니다.
GitHub Pages(무료 호스팅)에서 별도 빌드 없이 그대로 서빙되는 **정적 HTML 사이트**입니다.

## 사이트 구성

| 경로 | 설명 |
| --- | --- |
| `index.html` | 홈 (히어로, 카테고리 탭, 실시간 검색, 카드형 글 목록) |
| `posts/<slug>/index.html` | 개별 글 페이지 (목차, 본문, 태그, 이전/다음 글) |
| `category/security/`, `category/ai/` | 카테고리별 글 목록 |
| `404.html` | 없는 페이지 안내 |
| `feed.xml` | RSS 2.0 피드 (전문 포함) |
| `sitemap.xml` | 사이트맵 |
| `robots.txt` | 크롤링 허용 + 사이트맵 위치 |
| `search.json` | 전체 글 검색 인덱스 (제목·태그·요약·본문) |
| `assets/css/style.css` | 테마 (라이트/다크, Pretendard CDN + 시스템 폰트 폴백) |
| `assets/js/site.js` | 다크/라이트 토글, 카테고리 필터, 클라이언트 검색 |
| `assets/images/...` | 글에 쓰이는 이미지 |
| `assets/img/favicon.svg`, `og-default.png` | 파비콘, 기본 Open Graph 이미지 |
| `content/posts/*.md` | 글 원본 (YAML front matter + 마크다운) — 사이트 빌드 입력 |
| `build.py` | 정적 사이트 생성기 (Python) |
| `.nojekyll` | Jekyll 처리 없이 정적 파일을 그대로 서빙 |

## 새 글 추가하기

1. `content/posts/<slug>.md` 파일을 만듭니다. (slug는 영문 소문자·숫자·하이픈, 예: `2026-12-30-example-post`)

   ```markdown
   ---
   title: 글 제목
   date: '2026-12-30'
   updated: '2026-12-30'
   category: 보안            # 보안 또는 AI
   slug: 2026-12-30-example-post
   tags: [태그1, 태그2]
   excerpt: 홈 카드와 검색·RSS에 쓰일 한두 문장 요약.
   # thumbnail: /assets/images/2026-12-30-example-post/hero.png   (선택)
   ---

   본문 마크다운 (제목은 front matter의 title 사용, `##` 소제목부터 시작)
   ```

2. 이미지가 있으면 `assets/images/<slug>/`에 넣고 본문에서 `/assets/images/<slug>/파일명.png`처럼 절대 경로로 참조합니다.
3. 저장소 루트에서 빌드합니다.

   ```bash
   pip install pyyaml markdown
   python3 build.py
   ```

   `index.html`, `posts/`, `category/`, `feed.xml`, `sitemap.xml`, `robots.txt`, `search.json`이 다시 생성됩니다.
4. 커밋하고 `main` 브랜치에 push하면 GitHub Pages가 1~2분 안에 자동 배포합니다.

## 테마·기능 메모

- **다크/라이트 모드**: 헤더 오른쪽 버튼. 첫 방문 시 OS 설정을 따르고, 선택은 `localStorage`(`daiskim-theme`)에 저장됩니다.
- **검색**: 홈의 검색창 또는 헤더의 "검색"(단축키 `/`). 제목·요약·태그·본문 전체를 클라이언트에서 즉시 필터링합니다. `/?q=키워드`로도 진입할 수 있습니다.
- **카테고리**: `보안` / `AI` 두 가지. 카테고리를 늘리려면 `build.py`의 `CATEGORIES` 목록에 항목을 추가하세요.
- **SEO**: 모든 페이지에 `<title>`, `description`, canonical, Open Graph, Twitter 카드, JSON-LD(WebSite / BlogPosting / CollectionPage)가 들어갑니다.
- **RSS**: `/feed.xml` (RSS 2.0, `content:encoded`에 본문 HTML 포함).
- **광고·도메인 준비**: 애드센스 스크립트나 `CNAME`은 아직 넣지 않았습니다.
  - 커스텀 도메인: 저장소 루트에 도메인이 적힌 `CNAME` 파일을 추가하고 DNS를 연결하면 됩니다(Pages 설정에서도 도메인 등록).
  - 애드센스: 승인 후 `<head>`에 스크립트를, 광고를 넣을 위치(예: 글 하단 `post-footer` 위)에 광고 코드를 추가하면 됩니다.

## 주의

- 이 저장소는 **공개**입니다. 글에 개인정보·내부 메모를 넣지 마세요.
- `content/posts/`의 글은 구글 드라이브 `보안 블로그 콘텐츠` / `블로그 콘텐츠 AI` 폴더에서 가져온 원고입니다. front matter의 `source`에 원본 드라이브 경로·파일 ID를 기록해 두었습니다.
- AI 브리핑 글의 이미지는 원본 `_완성본.png` 파일을 ASCII 파일명으로 복사해 `assets/images/2026-12-28-llm-briefing/`에 두었습니다.
