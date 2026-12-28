# Mistral Vibe 샌드박스 침입 (2026-11): 고객 통지까지 50일

> 한 줄 요약: Mistral AI의 코딩 에이전트 Vibe에서 11월 3~4일에 만든 일부 클라우드 샌드박스에 침입자가 접근했다. Mistral은 12월 24일부터 해당 고객에게 알리며 샌드박스에 있던 비밀값을 모두 교체하라고 권했다.

## 핵심 내용

- **범위**: **11월 3일과 4일에 생성**되어 공격 당시 켜져 있던 샌드박스만 해당한다. Mistral은 몇 시간 안에 차단하고, 도난당한 시스템 자격 증명을 폐기했으며, 해당 샌드박스를 모두 없앴다고 밝혔다.
- **노출됐을 수 있는 것**: GitHub 저장소의 소스 코드, Vibe에 올린 파일, 세션 내용과 기록, 샌드박스 안의 **API 키와 토큰**. Mistral은 무엇이 실제로 복사됐는지 확정할 수 없다고 했다.
- **밝히지 않은 것**: 침입 경로, 발견 시점, 영향받은 고객 수. 12월 28일 기준 Mistral의 보안 권고 페이지에도 이 사고가 올라와 있지 않았다. 악용 보고도 아직 없다.
- **할 일**: 그 이틀 동안 돌린 작업과 연결한 저장소를 추리고, 거기서 쓴 비밀값을 모두 교체한다. Mistral GitHub 앱의 저장소 권한도 줄인다.

## 왜 중요한가

- 클라우드 코딩 에이전트의 샌드박스에는 **코드, 토큰, 대화 기록이 한곳에** 모인다. 세션이 끝나면 지워지는 환경이라도 켜져 있는 동안은 가치 있는 표적이다.
- **통지가 늦으면 로그가 먼저 사라진다.** GitHub의 Git 이벤트(clone, push) 로그는 7일만 보관되어, 통지를 받은 시점에는 11월 초 기록이 이미 없다. 감사 로그를 따로 내보내 두어야 하는 이유다.
- 이미 복제된 코드를 샌드박스 안에서 읽으면 **GitHub에는 흔적이 남지 않는다**. 로그가 깨끗하다고 안전하다고 볼 수 없다.
- 에이전트에게는 작업에 필요한 저장소만 열어 주고, 수명이 짧고 권한이 좁은 키를 주는 것이 피해를 줄이는 방법이다. 다른 클라우드 코딩 에이전트에도 똑같이 적용된다.

## 출처

- [The Hacker News: Intruder Breached Mistral AI's Vibe Sandboxes (2026-12-28)](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html)
- [TechRadar: Mistral reveals security incident hit AI 'vibe' sandboxes (2026-12-28)](https://www.techradar.com/pro/security/we-cannot-confirm-precisely-what-data-was-present-mistral-reveals-security-incident-hit-ai-vibe-sandboxes)
