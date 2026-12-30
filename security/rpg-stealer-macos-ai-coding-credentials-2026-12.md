# RPG Stealer: Chrome 업데이트로 위장해 AI 코딩 도구 계정까지 훔치는 macOS 악성코드

> 한 줄 요약: 터미널에 명령을 붙여 넣게 속여 설치되는 macOS 정보 탈취 악성코드다. 브라우저 비밀번호와 암호화폐 지갑은 물론 Claude Code, Codex, Cursor 같은 AI 코딩 도구의 자격 증명까지 노린다.

## 핵심 내용

- **설치 경로**: 터미널에 `curl` 명령을 붙여 넣게 하는 **ClickFix** 수법이다. `curl`로 받은 파일에는 격리 표시가 붙지 않아 **Gatekeeper가 검사하지 않는다**.
- **정식 서명**: 로더는 유효한 **Apple 개발자 ID**로 서명돼 있었다. Apple은 이 인증서를 폐기했다.
- **속임수**: "Chrome 보안 업데이트가 필요하다"는 가짜 창으로 **전체 디스크 접근 권한**을 요구하고, 로그인 비밀번호와 하드웨어 지갑 복구 문구도 묻는다.
- **훔치는 것**: 브라우저 쿠키와 비밀번호, 키체인, 비밀번호 관리자, `~/.ssh`, 클라우드 토큰, `.env`, 그리고 **Claude Code·Codex·Gemini·Cursor·GitHub Copilot**의 자격 증명.
- **원격 조종**: 셸 실행과 파일 전송은 물론, 복제한 브라우저 프로필에 훔친 쿠키를 넣어 **피해자 몰래 브라우저를 조작**한다.

## 왜 중요한가

- AI 코딩 도구의 로그인 정보가 SSH 키나 클라우드 토큰과 **같은 급의 표적**이 됐다. 유출되면 사용료뿐 아니라 연결된 코드와 서비스까지 위험해진다.
- 웹페이지가 시키는 명령을 터미널에 붙여 넣지 않는다. Chrome은 **앱 안에서** 업데이트하며, 업데이트에 전체 디스크 접근 권한은 필요 없다.
- 의심되면 `~/Library/LaunchAgents`에서 `com.apple.systemservices.launcher`를 찾아본다. Apple 것처럼 보이지만 악성코드가 만든 이름이다. 감염됐다면 **깨끗한 다른 기기에서** 비밀번호, 토큰, SSH 키를 모두 교체한다.

## 출처

- [Jamf Threat Labs: RPG Stealer 분석 (2026-12-29)](https://www.jamf.com/blog/rpg-stealer-signed-macos-stealer/)
- [The Hacker News: New macOS RPG Stealer Poses as Chrome (2026-12-30)](https://thehackernews.com/2026/12/new-macos-rpg-stealer-poses-as-chrome.html)
