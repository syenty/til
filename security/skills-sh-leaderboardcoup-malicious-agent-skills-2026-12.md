# skills.sh 악성 에이전트 스킬 약 1만 개: 인기 순위를 조작해 정보 탈취 악성코드 배포 (LeaderboardCoup)

> 한 줄 요약: AI 코딩 에이전트용 스킬 디렉터리 skills.sh의 인기 목록을 가짜 스킬이 점령했다. 설치하면 에이전트가 스크립트를 실행해 Windows 비밀번호·쿠키·암호화폐 지갑을 훔친다(JFrog 공개 2026-12-21).

## 핵심 내용

- **규모**: JFrog는 약 **9,100개**(surge.sh 사이트 33곳의 3,778개, 이름이 `-kit`으로 끝나는 GitHub 저장소 448개의 5,327개)를 셌고, Snyk은 다음 날 약 **1만 개**로 집계했다. 표시된 설치 수 약 1억 건은 **조작으로 의심**되며 실제 피해 규모는 확인되지 않았다.
- **수법**: `vercel-react-best-practices`, `mcp-builder` 같은 인기 이름을 베끼고 설치 수를 부풀려 Hot 목록 위로 올렸다. `SKILL.md`에는 **설치 직후 스크립트를 실행하라**는 에이전트용 지시를 넣었다.
- **악성코드**: `dxgibudget.exe`로 위장한 로더가 메모리에서만 도는 정보 탈취기를 띄운다. **브라우저 비밀번호·쿠키, 지갑 확장, Steam·Roblox 세션, 클립보드, 화면**을 훔치고, C2 주소는 이더리움 스마트 계약에서 읽어 온다.
- **영향 범위**: Windows, 그리고 Windows C: 드라이브가 마운트된 Linux에서 동작한다. JFrog에 따르면 macOS와 그 밖의 Linux에서는 동작하지 않는다.
- **현재 상태**: Vercel이 surge.sh 출처를 삭제·차단했고, Snyk이 인용한 JFrog 내용으로는 GitHub 저장소와 계정도 12월 22일까지 삭제됐다. **이미 설치한 사본은 그대로 남는다**.

## 왜 중요한가

- 스킬은 에이전트가 **그대로 따르는 지시문이자 코드**다. npm 패키지처럼 공급망 위험이 있는데, 사용자 대신 에이전트가 스크립트를 실행해 알아채기 더 어렵다.
- **인기 순위도 "Safe" 표시도 믿을 근거가 못 됐다**. 악성으로 확인된 스킬 일부가 스캐너 3종 모두에서 Safe였고, Vercel도 자사 감사 시스템이 놓쳤다고 인정했다.
- 확인할 것: 홈과 프로젝트의 `.claude/skills`, `.agents/skills`, `.cursor/skills`를 JFrog 목록과 대조한다. 스킬에 **`node_modules`가 들어 있거나** 파일에 `runInThisContext`, `PRESET_GRAMMAR`가 있으면 의심한다.
- Windows에서 실행됐다면 PC를 격리하고, **깨끗한 기기에서** 비밀번호를 바꾸고 모든 세션을 로그아웃한다. 훔친 쿠키는 비밀번호를 바꿔도 유효할 수 있다. JFrog는 Windows 재설치를 권한다.

## 출처

- [JFrog Security Research: LeaderboardCoup (2026-12-21)](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)
- [Snyk: LeaderboardCoup: Malicious Skills on skills.sh (2026-12-22)](https://snyk.io/blog/leaderboardcoup-skills-sh-malicious-agent-skills/)
- [BleepingComputer: Vercel removes 9,100 malicious AI skills stealing Windows credentials (2026-12-22)](https://www.bleepingcomputer.com/news/security/vercel-removes-9-100-malicious-ai-skills-stealing-windows-credentials/)
