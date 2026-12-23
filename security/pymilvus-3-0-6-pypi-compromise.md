# PyMilvus 3.0.6 공급망 공격: PyPI 토큰 없이 공식 릴리스 파이프라인으로 배포된 악성코드

> 한 줄 요약: 벡터 DB Milvus의 공식 Python SDK가 12월 22일 약 30분간 악성 버전으로 배포됐다. import만 해도 클라우드 키와 Claude Code·Codex 등의 자격 증명을 모으지만, 악성코드 자체의 버그로 전송은 실패했다.

## 핵심 내용

- **침투 방식**: 공격자가 프로젝트의 CI 봇 계정 `sre-ci-robot`으로 **리뷰 없이 `master`에 직접 푸시**하고 릴리스를 만들었다. 이후 정식 워크플로가 PyPI **Trusted Publishing**으로 배포해 토큰을 훔칠 필요가 없었다. 봇 계정이 어떻게 뚫렸는지는 알려지지 않았다.
- **시간**: 07:24(UTC, 한국 시각 16:24)에 PyPI에 올라갔고 08시 무렵 내려갔다. 커밋은 1분 만에 되돌렸지만 **패키지는 그대로 남아** 있었다.
- **훔치려던 것**: 환경 변수, AWS·Azure·Kubernetes·Vault·Git 자격 증명, 셸 기록, 그리고 `~/.claude`, `~/.codex`, `~/.openai`와 Gemini·OpenCode 인증 정보. 설치가 아니라 **`import pymilvus` 시점**에 백그라운드 스레드로 실행된다.
- **실패한 이유**: 디렉터리 목록에 튜플과 문자열이 섞여 있어 `~/.kube` 차례에서 `ValueError`가 나고, 전송 코드까지 가지 못한다. JFrog와 SafeDep이 각각 재현했으며, 공개된 버전으로는 **유출이 없었을 것**으로 본다.
- **해당 버전**: PyPI `3.0.6`, TestPyPI `3.1.0rc122`. 직전 정상 버전은 `3.0.5`다.

## 왜 중요한가

- Trusted Publishing은 토큰 유출은 막지만 **저장소에 푸시할 수 있는 계정이 뚫리면 소용없다**. 봇 계정에도 브랜치 보호를 적용하고, 배포 전에 사람의 승인을 거치게 해야 한다.
- AI 코딩 도구의 로그인 파일이 **클라우드 키와 나란히 표적**이 됐다. [skills.sh 악성 스킬](skills-sh-leaderboardcoup-malicious-agent-skills-2026-12.md)과 함께 AI 개발 환경을 노린 공격이 이어지고 있다.
- 확인할 것: import하지 말고 `pip show pymilvus`로 버전을 본다. 해당 버전이면 `3.0.5`로 고정하고, 락 파일·컨테이너 이미지·CI 캐시·사내 미러에서도 지운 뒤 다시 빌드한다.
- 네트워크 로그에 `131.162.125.176` 접속이 있으면 침해로 보고 모든 자격 증명을 교체한다. 접속이 없어도 악성 버전을 import한 서버와 CI는 예방 차원의 교체가 권장된다.

## 출처

- [JFrog Security Research: PyMilvus PyPI compromise (2026-12-22)](https://research.jfrog.com/post/pymilvus-pypi-compromise/)
- [SafeDep: pymilvus 3.0.6 Compromised on PyPI (2026-12-22)](https://safedep.io/blog/pymilvus-pypi-compromise)
- [The Hacker News: Hackers Abuse PyMilvus Release Pipeline (2026-12-22)](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html)
