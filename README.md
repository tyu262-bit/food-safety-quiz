# 식품안전기사 필기 문제집

식품안전기사 필기 **400문항(과목당 100문항)** · 보기별 해설 1,600개 · 이론 해설집 23주제 · 용어사전 255개(영단어·약어 196개 영문 풀네임·발음 포함)를 오프라인에서도 풀 수 있게 만든 앱입니다.

- **🎲 랜덤 실전 모의고사 (80문항)**: **제1과목 20 → 제2과목 20 → 제3과목 20 → 제4과목 20 순서를 엄격히 유지**하고, 각 과목 100문항 풀 안에서만 무작위 추출(과목 내 순서만 셔플) → 매번 새 모의고사, 과락 40점·평균 60점 실전 기준 채점 (세션 답안은 `sessionStorage` `fsq.v1.rand.session`에만 격리 — 기존 `fsq.v1.answer.*` 기록은 그대로 보존)
- **⚡ 랜덤 20문항 빠르게**: 제1→2→3→4과목 각 5문항(과목 순서 유지) 미니 모의고사
- **📕 영구 오답노트 (`fsq.v1.wrong.<n>`)**: 일반 풀이든 랜덤 모의고사든 틀리는 순간 즉시 영구 저장(횟수 누적, `{"c": 횟수, "last": 시각}`). 새로고침·새 모의고사·세션 초기화 후에도 유지되며, 틀린 횟수 많은 순 정렬 · **오답 정확히 다시 풀기** · 문항별 **지우기** · 맞힌 문제 **극복함** 표시 · **맞히면 오답노트에서 자동 제외** 토글 · 기존 것 정답 기록의 일반 오답도 자동 집계(로드 시 쓰기 0)
- **🔄 오답 유사 유형 풀기**: 오답노트의 `topicTag`(세부 유형)를 수집해 ① 같은 유형의 다른 문항 → ② 같은 이론(theoryId) 문항 → ③ 같은 과목 순으로 최대 20문항 집중 출제. 헤더에 `유사 유형 · <topicTag> (01 / 20)` 표시, 안 푼 문항 → 틀린 적 있는 문항 → 맞힌 문항 우선순위
- **🧹 홈 기록 리셋 (2단계 안전 확인)**: `진행 중인 모의고사만 리셋`(`sessionStorage` 세션만) / `오답노트만 리셋`(`fsq.v1.wrong.*`만) / `전체 기록 리셋`(답안·북마크·오답노트·세션 모두, 풀이 모드는 유지)
- **문제·보기 안 용어 밑줄**: 질문과 보기 ①~④ 안의 어려운 한글 용어·영단어/약어를 밑줄 탭 → 쉬운 뜻·영문 풀네임·발음 팝업(정답 스포일러 없음, 보기 탭과 분리)
- **📖 용어사전**: 전체·과목별·`영단어·약어` 필터, 풀이 중 상단 `용어` 검색

- **PWA (GitHub Pages)**: https://tyu262-bit.github.io/food-safety-quiz/
- **미서명 IPA (AltStore / Sideloadly용)**: https://github.com/tyu262-bit/food-safety-quiz/releases/latest/download/FoodSafetyQuiz.ipa

## 구성

| 경로 | 설명 |
| --- | --- |
| `web/` | GitHub Pages로 배포되는 PWA (`index.html`, `manifest.json`, `sw.js`, 도해 이미지, 아이콘) — **400문항·과목 순서 유지 랜덤·영구 오답노트·유사 유형 풀기·홈 3종 리셋·영단어 팝업** 수록. 문제·보기·해설·이론 본문의 어려운 용어는 점선 밑줄을 누르면 쉬운 뜻·영문·발음 팝업이 열리고, `📖 용어사전`에서 검색·과목별·영단어·약어 필터로 찾을 수 있습니다 (서비스워커 캐시 `fsq-pwa-v4`) |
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

- PWA: 사파리/홈 화면 앱의 `localStorage` (`fsq.v1.*` 키 — 기존 1~80번·81~240번 기록 그대로 보존)
- 영구 오답노트: `localStorage`의 `fsq.v1.wrong.<n>` — 일반 풀이·랜덤 모의고사 모두 틀리는 순간 즉시 저장(`{"c": 횟수, "last": 시각}`). `fsq.v1.wrongAuto`는 정답 시 자동 제외 설정, `fsq.v1.wrongCleared`는 오답노트 리셋·수동 삭제로 숨긴 기존 일반 오답 목록
- 랜덤 모의고사 진행 중 답안: 같은 탭 세션의 `sessionStorage`(`fsq.v1.rand.session`)만 사용 → `localStorage`의 `fsq.v1.answer.*`를 덮어쓰지 않음 (단, 틀린 문항은 위 영구 오답노트에 누적)
- 유사 유형 풀기 답안: `sessionStorage`(`fsq.v1.similar.session`)
- iOS 앱: 앱 번들 `web/index.html`을 `loadFileURL`로 로드, `WKWebsiteDataStore.default()` 사용 → 앱 재실행 후에도 기록 유지
