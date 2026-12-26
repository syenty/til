# PaperCut NG/MF 제로데이 (2026-12): 패치는 29일, 그때까지는 인터넷에서 떼어 놓기

> 한 줄 요약: 인쇄 관리 서버 PaperCut NG/MF의 패치 없는 취약점 여러 개를 엮은 공격이 진행 중이라고 PaperCut이 12월 24일 경고했다. 수정판은 한국 시간 12월 29일 오전 8시에 나올 예정이라, 그 전에는 서버의 인터넷 접근을 막는 것이 핵심 대응이다.

## 핵심 내용

- **상황**: PaperCut은 "AI가 생성한 복잡한 다단계 공격"이 인터넷에 노출된 서버를 노린다고 밝혔다. CVE 번호, 기술 내용, 공격자, 피해 규모는 **아직 공개되지 않았다**.
- **수정판**: **26.0.8과 25.0.15**가 12월 28일 23:00 UTC(한국 시간 29일 08:00)에 나온다. 현재 최신인 26.0.7과 25.0.14도 취약하고, 24 이하는 패치가 나오지 않아 상위 버전으로 올려야 한다.
- **발견 경로**: Anthropic의 보안 연구팀이 이상 활동을 포착하고 Claude로 익스플로잇 후보를 찾아 실험실에서 재현한 뒤 PaperCut에 알렸다. 다른 보안 정보 조직도 제보했다.
- **침해 흔적**: 모르는 관리자 계정이나 권한 변경, `server/lib-ext/`의 낯선 플러그인, 잘리거나 사라진 `server.log`, 이유 없는 재시작, 낯선 외부 연결을 확인한다.
- **영향 없는 제품**: PaperCut Hive, Pocket, Mobility Print, Print Deploy.

## 왜 중요한가

- **지금 할 일**은 포트 포워딩과 리버스 프록시까지 포함해 인터넷 접근을 막는 것이다. eSentire는 노출된 적이 있는 서버라면 점검이 끝날 때까지 **침해된 것으로 간주**하라고 권한다.
- PaperCut은 패치가 나오면 자동화된 봇이 **24~48시간 안에** 역분석할 수 있다고 본다. 연휴라도 29일에 바로 적용할 사람을 정해 두어야 한다.
- 두 번째 물결이다. 8월 말에는 AI 에이전트 수백 개가 다른 취약점 2개로 48개국에서 최소 **440대**를 뚫었고, 한 곳은 침입부터 도메인 관리자 권한까지 **7분**이 걸렸다. 두 공격이 같은 공격자의 것인지는 확인되지 않았다.

## 출처

- [PaperCut: Advance notice, NG/MF security update scheduled for 29 December 2026](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)
- [eSentire: PaperCut NG/MF Zero-Day Vulnerabilities Exploited in AI-Assisted Attacks (2026-12-24)](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)
- [The Hacker News: PaperCut Warns of Active Exploitation of Multiple Unpatched Flaws (2026-12-24)](https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html)
- [BleepingComputer: PaperCut NG, MF servers targeted in AI-assisted zero-day attacks (2026-12-24)](https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/)
- [GreyNoise: AI-orchestrated campaign against PaperCut NG/MF (2026-09-09)](https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf)
