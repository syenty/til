# GCPU: AI 에이전트와 도구를 통째로 GPU 메모리 안에서 돌리는 오픈소스 OS

> 한 줄 요약: Generated Computers가 공개한 GCPU는 모델, 에이전트 파일, Bash·Python·Git 같은 도구까지 전부 GPU 메모리에 두고 CPU 왕복 없이 에이전트 루프를 돌린다. "130배 빠르다"는 수치는 주로 샌드박스 시작 비용 차이라 실사용 이득은 그보다 훨씬 작다.

## 핵심 내용

- **구조**: CPU가 GPU에 일감을 나눠 주는 대신, GPU에서 **오래 실행되는 프로그램 하나**가 "다음 에이전트 선택 → 모델 실행 → 요청한 도구 실행 → 결과 되먹임" 루프를 직접 돈다. 모델 연산은 vLLM 코드를 쓰고, 프로젝트 스냅샷은 약 15μs. Apache 2.0, Linux + Nvidia GPU 필요.
- **130배의 실체**: 작은 텍스트 검색 1,000회를 이미 열린 GPU 샌드박스에서 0.72ms, CPU는 매번 새 샌드박스를 열어 94ms. 즉 **샌드박스 기동 비용** 비교에 가깝다.
- **현실적인 수치**: 짧은 Python 작업 100개(8개 동시)는 1.73초 대 6.11초로 약 **3.5배**. 하나씩 돌리면 거의 같다. 16명 동시 접속 시 첫 토큰은 80ms 대 193ms로 빠르지만, p95 토큰 간격은 38.2ms 대 12.6ms로 오히려 나쁘다. 코딩 정확도는 vLLM과 같은 수준(66/100).
- **한계**: 테스트는 A100 위주. 한 GPU 위 에이전트끼리 **하드웨어 격리가 없고**, GPU 오류 하나에 그 카드의 모든 에이전트가 멈춘다. A100에서는 암호화 모드도 호스트 root로부터 작업 공간을 보호하지 못한다. 인터넷 접근은 기본 꺼진 CPU 쪽 헬퍼를 거친다.

## 왜 중요한가

- 에이전트 워크로드의 병목이 모델 추론보다 **도구 호출·샌드박스 기동 같은 CPU 왕복**이라는 점을 정면으로 짚은 설계다. 짧은 도구 호출이 아주 많은 에이전트일수록 이득이 크다.
- 반대로 멀티테넌트 격리와 장애 범위 문제가 커서, 지금은 **한 팀이 GPU 한 장을 통째로 쓰는 실험·연구 환경**에 맞다. 서로 다른 고객의 에이전트를 같은 GPU에 올리면 안 된다.
- "N배 빠르다" 류 벤치마크는 무엇과 무엇을 비교했는지(기동 비용 포함 여부, 동시성)를 꼭 확인해야 한다는 좋은 사례다.

## 출처

- [Tom's Hardware: Developers build an open-source OS that runs AI agents inside an Nvidia GPU (2026-12-16)](https://www.tomshardware.com/tech-industry/artificial-intelligence/developers-build-an-open-source-os-that-runs-ai-agents-inside-an-nvidia-gpu-gcpu-ditches-cpu-round-trips-to-run-bash-git-and-python-in-vram-claims-sandboxes-130x-faster-than-on-a-cpu)
- [GitHub: Generated-Computers/GCPU](https://github.com/Generated-Computers/GCPU)
