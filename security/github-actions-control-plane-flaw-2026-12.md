# GitHub Actions 제어부 취약점 (2026-12): 급히 막느라 러너 배정이 멈췄다

> 한 줄 요약: GitHub가 일부 Actions 워크플로를 장악당할 수 있는 취약점을 급히 고치면서 12월 30일 작업 시작이 크게 늦어졌다. GitHub는 사용자가 할 일은 없다고 했지만, 원인은 아직 공개하지 않았다.

## 핵심 내용

- **문제 위치**: 사용자의 워크플로 파일이 아니라 작업을 러너에 나눠 주는 GitHub 쪽 **제어부(control plane)**다. 기술적 세부 내용과 CVE는 아직 없다.
- **장애로 이어진 이유**: CTO에 따르면 패치가 끝날 때까지 **러너 배정 방식을 제한**했고, 주로 셀프 호스티드 러너의 작업이 멈췄다. 상태 페이지는 앞선 완화 조치로 러너 갱신 이벤트가 급증해 처리가 밀렸다고 설명한다.
- **시간**: 상태 페이지 기준 12월 31일 05:05에 조사를 시작해 09:19에 해결됐다(한국 시간). 대형 러너와 표준 러너도 늦어졌다.
- **피해 범위**: CTO는 영향이 "극히 제한적"이며, 따로 통지한 **고객 한 곳을 빼면 토큰은 노출되지 않아** 교체할 필요가 없다고 답했다.
- **남은 의문**: 포착된 활동이 보안 연구자의 것이었다는 주장이 있다. GitHub는 사후 보고서에서 사실 여부를 밝히겠다고 했고, 공개 날짜는 정하지 않았다.

## 왜 중요한가

- CI/CD는 배포 권한과 비밀 값이 모이는 곳이다. 플랫폼 쪽이 뚫리면 **워크플로를 아무리 잘 짜도** 막기 어렵다.
- 그래서 피해를 줄이는 설계가 중요하다. 오래 사는 비밀 값 대신 **OIDC 단기 자격 증명**을 쓰고, `GITHUB_TOKEN` 권한을 최소로 두고, 운영 배포에는 별도 승인을 둔다.
- 그날 작업이 멈췄다면 셀프 호스티드 러너 설정을 뒤지기 전에 이 장애부터 의심할 만하다. 급한 배포를 위해 **Actions 없이 배포하는 절차**도 하나쯤 필요하다.

## 출처

- [The Hacker News: GitHub Rushes to Fix Flaw That Could Compromise CI/CD Workflows (2026-12-31)](https://thehackernews.com/2026/12/github-rushes-to-fix-flaw-that-could.html)
- [GitHub Status: Actions 실행 시작 지연 (2026-12-30)](https://www.githubstatus.com/incidents/7tc25rmr251l)
- [HOL: GitHub patches Actions control plane flaw, no user action needed (CTO 답변 정리)](https://hol.org/blog/github-actions-control-plane-flaw)
