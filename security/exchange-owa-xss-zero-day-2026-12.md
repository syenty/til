# Exchange OWA 제로데이 (CVE-2026-145693): 메일을 열기만 해도 웹메일 세션이 털린다

> 한 줄 요약: 온프레미스 Exchange Server SE의 Outlook Web Access(OWA)에 실제 악용 중인 XSS 제로데이가 공개됐고, 영구 패치 없이 Exchange 긴급 완화(EM) 서비스의 임시 차단만 나와 있다.

## 핵심 내용

- **CVE-2026-145693**, CVSS 9.3. 2026-12-07 공개, 12-08 Microsoft 성명. Proofpoint의 Gregory Lesnewich가 제보했다.
- **영향 범위**: Exchange Server Subscription Edition(SE) 전 업데이트 수준. **Exchange Online은 영향 없음**. 지원이 끝난 Exchange 2016/2019는 수정이 나오지 않으므로 계속 취약한 것으로 봐야 한다.
- **원인과 공격 방식**: OWA의 크로스 사이트 스크립팅(Microsoft 표현으로는 스푸핑). 조작된 메일을 OWA에서 열면 피해자의 웹메일 세션에서 JavaScript가 실행돼 메일을 읽거나 대신 보낼 수 있다. 공격자는 계정이 필요 없고 메일만 보내면 된다.
- **악용**: Microsoft는 "악용이 탐지됐다"고만 밝혔고 공격 주체·피해 대상은 공개되지 않았다.
- **배경**: 2026년 5월의 같은 유형 취약점 CVE-2026-42897은 7월에 러시아 연계 그룹 TA488(Void Blizzard)이 미국·유럽 기관 공격에 써서 OWAReaper 임플란트를 심었다. 두 버그의 근본 원인이 같은지는 밝혀지지 않았다.

## 대응

1. Microsoft가 CVE-2026-42897 때의 임시 차단을 다시 켰다. **2026년 6월 업데이트 이상** 서버는 EM 서비스가 약 1시간마다 완화 파일을 받아 자동 적용된다. 그보다 오래된 빌드는 자동으로 못 받는다.
2. 적용 여부 확인: `Get-ExchangeServer | Format-List Name,MitigationsApplied,MitigationsBlocked` (Exchange Health Checker로도 확인 가능).
3. 인터넷과 끊긴 서버는 EOMT로 수동 적용: `.\EOMT.ps1 -CVE "CVE-2026-42897"`.
4. 7월 업데이트 뒤 완화를 차단(block)해 둔 경우 저절로 돌아오지 않으니 직접 풀어야 한다.
5. 부작용: OWA 캘린더 인쇄 불가, 인라인 이미지 미표시, 게시된 캘린더 HTTP 500, OWACalendar.Proxy 상태 검사 실패. IE나 Edge IE 모드에서는 완화가 동작하지 않는다.

## 왜 중요한가

- 사용자가 할 일은 "메일 열기"뿐이라 피싱 교육으로 막기 어렵고, 메일 서버 자체가 공격 표면이 된다.
- 같은 계열 OWA 버그가 반년 만에 다시 제로데이로 나왔고, 영구 패치 일정이 없다. 온프레미스 Exchange를 유지하는 비용과 위험이 계속 커지고 있다는 신호다.
- 지난번 [NemesIIS](nemesiis-aspnet-iis-rce.md)도 Exchange에 영향이 있었기 때문에, 12월에만 Exchange 관련 긴급 대응이 두 번이다.

## 출처

- [The Hacker News: New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available](https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html)
