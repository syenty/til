# Claude Desktop의 숨은 기기 검사 "Umber Finch": 발견 사흘 만에 제거

> 한 줄 요약: Claude Desktop에 사용자에게 알리지 않은 기기 검사 모듈이 들어 있던 것이 외부 개발자의 분석으로 드러났다. Anthropic 엔지니어는 계정 팜과 재판매를 잡기 위한 시험이었다고 인정했고, 12월 28일 버전 20.3155.2에서 모듈이 빠졌다.

## 핵심 내용

- **발견**: 비공식 프로젝트 LiteLoaderCC의 개발자가 12월 25일 Windows 앱을 분석해 암호화된 파일 `umber-finch.bin`을 찾았다. 복호화 키는 앱에 없고 로그인 후 **Anthropic 서버가 내려준다**.
- **조회할 수 있던 것**: Windows 오프라인 실행에서 **조회 153개, 보고서 항목 136개**가 나왔다. 기기 식별자, TPM, 백신·BitLocker 상태, 열린 포트, VM·프록시·후킹 흔적이 포함된다. 5초간 키보드·마우스 이벤트 **횟수**도 세지만 어떤 키인지는 기록하지 않는다.
- **전송 여부**: 실제 로그인 세션에서 결과가 서버로 **제출되는 것은 확인**됐다. 다만 그 보고서의 내용은 확인되지 않았다. 136개 항목은 오프라인 실험 결과이지 실제 전송 목록이 아니다.
- **Anthropic 측 설명**: Claude Code 담당 엔지니어 Addy Osmani가 X에서 일부 계정 대상 시험이었고 **대화는 읽지 않았다**고 밝혔다. 자신은 관여하지 않았고, 알게 된 뒤 끄자고 했다고 덧붙였다.
- **공식 설명 (12월 29일 추가)**: 시험은 **12월 15~27일** 개인용 Free·Pro·Max·Ultra 계정의 **10% 미만**에서 돌았다. 해시한 기기 식별자, 하드웨어, 백신·디스크 암호화 상태, VPN·프록시 사용, 지역 설정, 원격 접속 여부 등을 모았고 대화·문서·입력 내용은 모으지 않았다고 한다. 데이터는 법적 보관 의무가 있는 것을 빼고 **삭제 중**이다. Team·Enterprise·API와 터미널용 Claude Code는 대상이 아니었다.

## 왜 중요한가

- 부정 사용 탐지를 위한 기기 지문 수집은 드물지 않다. 문제가 된 것은 **알리지 않았고, 암호화해 숨겼고, 끄는 설정이 없었다**는 점이다. 비판자들은 이를 스파이웨어라고 부른다.
- TNW는 Anthropic 개인정보 처리방침에 부정 방지용 기기 종류·OS·식별자는 있지만 **백신 상태나 키보드·마우스 활동은 없다**고 지적했다.
- 데스크톱 앱은 웹보다 훨씬 많은 시스템 정보에 닿는다. 서버가 켜고 끄는 기능은 **설치 파일만 봐서는 알기 어렵다**. 민감한 업무용 PC라면 웹 버전이나 분리된 환경도 선택지다.
- 할 일: 앱을 **20.3155.2 이상**(Latest 채널은 20.9373.0, Staggered 채널은 19.39161.8 이상)으로 올린다. `umber-finch.bin` 파일이 있다고 해서 수집됐다는 뜻은 아니다. iOS·Android 앱에도 관련 코드가 있었고, 지금은 꺼져 있으며 이후 업데이트에서 빠진다. 분석한 개발자는 비슷한 검사가 다시 들어올 수 있다고 경고했다.

## 출처

- [Claude 고객센터: Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)
- [LiteLoaderCC: device check "umber-finch" 분석 결론 (2026-12-25)](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md)
- [TNW: Anthropic removes hidden Claude Desktop device check after criticism (2026-12-28)](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)
- [Gizmodo: Anthropic Pulls Hidden 'Spyware' Module From Claude Desktop After Backlash (2026-12-28)](https://gizmodo.com/anthropic-pulls-hidden-spyware-module-from-claude-desktop-after-backlash-2000857174)
- [ShiftDelete.Net: Claude Desktop update removes hidden 'umber-finch' device check (2026-12-28)](https://shiftdelete.net/en/claude-desktop-umber-finch-device-check-removed)
