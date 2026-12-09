# NemesIIS (CVE-2026-142748): HTTP 요청 한 번으로 터지는 IIS·ASP.NET 원격 코드 실행

> 한 줄 요약: 2026년 12월 Patch Tuesday에서 고쳐진 .NET Framework(클래식 ASP.NET) 취약점으로, 기본 설정 IIS에 인증 없이 요청 하나만 보내면 코드 실행이 가능하다. 인터넷에 노출된 서버는 하루 이틀 안에 패치하는 게 권고다.

## 핵심 내용

- **CVE-2026-142748, 별칭 NemesIIS**, CVSS 9.8 (critical). Searchlight Cyber(Assetnote)의 Adam Kues가 OpenAI의 Daybreak 모델 도움을 받아 발견했다.
- **영향 범위**: .NET Framework 3.5, 4.6.2~4.8.1 위의 클래식 ASP.NET 앱 (Windows Server 2016~2025, 일부 Windows 10/11). 같은 런타임 컴파일 파이프라인을 쓰는 **Exchange Server, SharePoint Server**도 포함된다. 연구자는 Server 2012까지 영향이 있다고 하지만 2012/2012 R2용 업데이트는 나오지 않았다.
- **영향 없음**: ASP.NET Core, .NET 5 이상, Linux App Service.
- **원인**: 메모리 손상이 아닌 논리 버그의 연쇄다. URL 경로에 특수 문자를 넣으면 경로 탐색 → cookieless 세션 URL 재작성 → 서버가 생성·컴파일하는 VB.NET 소스에 코드 주입으로 이어진다(Corelight 분석). 코드는 해당 앱의 IIS 워커 프로세스 권한으로 실행된다.
- **Exchange는 인증 없이**, SharePoint는 사이트 콘텐츠 편집 권한이 있는 계정으로 코드 실행이 가능했다(OpenAI 테스트).
- 공개 시점 기준 실제 악용은 확인되지 않았고 CISA KEV에도 없다. 다만 Kevin Beaumont는 안정적이고 요청 한 번이면 되는 버그라 곧 악용될 것으로 본다.

## 대응

1. ASP.NET 앱을 호스팅하는 서버에 최신 .NET Framework 보안 업데이트를 설치하고 **재시작**한다. 안내용 KB만이 아니라 프레임워크 구성요소 패키지까지 실제로 설치됐는지 확인한다.
2. 서드파티 ASP.NET 앱도 수정된 버전으로 올린다.
3. 당장 패치 못 하면 Azure WAF 커스텀 룰(Front Door, Application Gateway)로 임시 차단한다. Akamai Rapid Rule, Corelight의 Zeek/Suricata 탐지 룰도 공개됐다.
4. Azure App Service(Windows)는 자동 적용되지만, 커스텀 Windows 컨테이너는 이미지를 다시 빌드해 배포해야 한다.
5. IIS 서버에서 비정상 자식 프로세스 생성, 웹셸 같은 알림을 지켜본다.

## 같은 달 Patch Tuesday의 다른 포인트

- 이번 달 수정 건수는 1,300건이 넘어 역대 두 번째 규모다(집계처마다 1,323~1,329건으로 다름). Microsoft는 AI 기반 취약점 발견 증가를 원인으로 꼽는다.
- **CVE-2026-145693**: Exchange OWA XSS 제로데이, 실제 악용 중. 악성 메일을 OWA에서 열면 피해자 권한으로 메일을 읽고 보낼 수 있다. 패치는 아직 없고 Exchange Emergency Mitigation Service로 완화한다. **Exchange 2016/2019는 수정이 나오지 않는다.**
- **CVE-2026-139934**: Azure API Management Classic 티어 취약점, 이미 악용됨. 서비스 측에서 고쳤지만 APIM·Key Vault에 저장된 시크릿은 교체가 필요할 수 있다.

## 왜 중요한가

IIS + 클래식 ASP.NET은 사내 레거시, Exchange, SharePoint 등에 여전히 넓게 깔려 있다. 기본 설정에서 인증 없이 요청 하나로 RCE가 되는 경우는 드물어서, 외부에 노출된 서버는 월간 패치 주기를 기다리지 말고 바로 처리해야 한다. 또 AI 모델이 이런 논리 버그 체인을 찾아내기 시작하면서 월간 CVE 수 자체가 급증하고 있다는 점도 눈여겨볼 만하다.

## 출처

- [Help Net Security: Microsoft fixes NemesIIS (2026-12-09)](https://www.helpnetsecurity.com/2026/12/09/nemesiis-cve-2026-142748-december-2026-patch-tuesday/)
- [The Hacker News: Critical Microsoft ASP.NET Flaw Enables Unauthenticated RCE](https://thehackernews.com/2026/12/critical-microsoft-aspnet-flaw-enables.html)
- [Krebs on Security: Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day](https://krebsonsecurity.com/2026/12/microsoft-patches-1300-flaws-warns-of-exchange-zero-day)
- [Qualys: Microsoft Patch Tuesday, December 2026](https://blog.qualys.com/vulnerabilities-threat-research/2026/12/08/microsoft-patch-tuesday-december-2026-security-update-review)
