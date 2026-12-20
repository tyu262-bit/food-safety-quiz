# 식품안전기사 필기 문제집

식품안전기사 필기 80문항 · 보기별 해설 · 이론 해설집 · 용어사전(어려운 용어 쉬운 풀이)을 오프라인에서도 풀 수 있게 만든 앱입니다.

- **PWA (GitHub Pages)**: https://tyu262-bit.github.io/food-safety-quiz/
- **미서명 IPA (AltStore / Sideloadly용)**: https://github.com/tyu262-bit/food-safety-quiz/releases/latest/download/FoodSafetyQuiz.ipa

## 구성

| 경로 | 설명 |
| --- | --- |
| `web/` | GitHub Pages로 배포되는 PWA (`index.html`, `manifest.json`, `sw.js`, 도해 이미지, 아이콘) — 해설·이론 본문의 어려운 용어는 점선 밑줄을 누르면 쉬운 뜻 팝업이 열리고, 홈·이론 상단의 `📖 용어사전`에서 검색·과목 필터로 찾을 수 있습니다 |
| `ios/` | SwiftUI + WKWebView 네이티브 래퍼 (XcodeGen `project.yml`, `Sources/`, `Assets.xcassets`) |
| `.github/workflows/pages.yml` | `web/` → GitHub Pages 자동 배포 |
| `.github/workflows/build-ipa.yml` | `macos-latest`에서 미서명 `FoodSafetyQuiz.ipa` 빌드 → Actions Artifact + `latest` Release 업로드 |
| `tools/make_icons.py` | 앱 아이콘 생성 스크립트 (Pillow) |

## 아이폰 사파리에서 홈 화면에 추가 (PWA)

1. 사파리에서 https://tyu262-bit.github.io/food-safety-quiz/ 열기
2. 하단 **공유** 버튼 → **홈 화면에 추가**
3. 이름 `식품안전기사` 확인 후 **추가**
4. 홈 화면 아이콘으로 실행하면 주소창 없는 독립 앱처럼 동작하고, 한 번 연 뒤에는 오프라인에서도 풀 수 있습니다.

## .ipa 설치 (무료 Apple ID)

- **AltStore**: AltStore에 `FoodSafetyQuiz.ipa`를 넘기면 서명 후 설치됩니다.
- **Sideloadly**: Apple ID와 `.ipa`를 넣고 Start.
- 무료 계정 서명은 **7일마다 재서명**이 필요합니다. (앱을 한 번 열지 않으면 7일 후 실행 불가)

## 기록 저장 위치

- PWA: 사파리/홈 화면 앱의 `localStorage` (`fsq.v1.*` 키)
- iOS 앱: 앱 번들 `web/index.html`을 `loadFileURL`로 로드, `WKWebsiteDataStore.default()` 사용 → 앱 재실행 후에도 기록 유지
