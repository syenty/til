# Discord Phoenix: Electron을 버리고 Rust + GPUI로 다시 만든 클라이언트

> 한 줄 요약: Discord가 Electron 기반 앱을 Zed 에디터 팀의 GPU 가속 Rust UI 프레임워크 GPUI로 다시 쓴 새 클라이언트 "Phoenix"를 Nitro 구독자 대상으로 조기 공개했다(2026-12-11).

## 핵심 내용

- **무엇**: Discord가 Rust로 작성한 새 클라이언트 **Discord Phoenix**의 점진적 얼리 액세스를 시작했다. 우선 Nitro 구독자 대상이고 Nitro Basic은 제외다. 비-Nitro 사용자 일부에게도 소규모 A/B 테스트를 할 계획이다.
- **기술**: UI는 **GPUI** 위에서 돈다. GPUI는 Zed 코드 에디터 제작진이 만든 GPU 가속 Rust UI 프레임워크로, 내장 Chromium 없이 직접 렌더링한다.
- **플랫폼**: Windows, macOS, Linux, iOS, Android 모두 테스트 대상. 데스크톱뿐 아니라 모바일까지 한 코드베이스로 가져가는 그림이다.
- **전환**: 테스트 사용자는 설정·메시지 손실 없이 기존 클라이언트와 Phoenix를 오갈 수 있다. 최종적으로는 무료 업데이트로 Electron 앱을 대체한다.
- **성과(초기)**: Android에서 메모리 사용량이 약 **28% 감소**했다는 초기 보고가 있다. 참고로 Discord는 이전에 RAM이 4GB를 넘으면 앱을 재시작하는 실험까지 했었다.
- **리스크**: GPUI는 Electron보다 훨씬 덜 성숙한 프레임워크라, 공개 테스트에서 큰 문제들이 드러날 수 있다고 Ars Technica는 지적한다.

## 왜 중요한가

- Electron은 "웹 기술로 빠르게 크로스플랫폼 앱 만들기"의 사실상 표준이었고, Discord는 VS Code·Slack과 함께 대표적인 Electron 앱이었다. 그런 대형 앱이 **메모리·CPU 비용 때문에 네이티브(Rust)로 돌아서는** 건 상징적인 사례다.
- GPUI가 Zed 바깥의 대형 소비자 앱에 채택된 것도 의미가 있다. Tauri(시스템 WebView), Flutter 같은 대안과 달리 **웹뷰 자체를 없애는** 방향이라, 성공하면 데스크톱 앱 UI 스택 선택지에 "Rust + GPU 즉시 렌더링"이 현실적인 옵션으로 올라온다.
- 반대로 Electron이 주던 웹 생태계(React 컴포넌트, DevTools, 확장성)를 포기하는 비용도 크다. 대규모 리라이트가 실제로 안정화되는지 지켜볼 가치가 있다.

## 출처

- [Ars Technica: Discord is ditching Electron for a new Rust-based client (2026-12-11)](https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client/)
- [TechPowerUp: Discord Phoenix Rust client enters early access for Nitro (headlinesbriefing 요약)](https://headlinesbriefing.com/tech/techpowerup-news/discord-phoenix-rust-client-nitro-early-access-bb6acd28)
