# Gemini Titanium: 검증된 방어자에게만 여는 Google의 사이버보안 전용 모델

> 한 줄 요약: 2026-12-16 Google DeepMind가 취약점 발견·익스플로잇·패치까지 다루는 사이버보안 전용 모델 Gemini Titanium을 공개했고, 공격에도 쓸 수 있는 능력이라 심사를 통과한 기관(Fairwind Beacon)에만 제공한다.

## 핵심 내용

- **무엇을 하나**: 취약점 발견, 익스플로잇 작성, 침투 테스트, 패치 작성, 악성코드 리버싱, 보안 관제(SecOps) 지원, AI 레드팀까지 7개 영역을 다루는 방어용 프런티어 모델.
- **접근 제한**: Fairwind 프로그램의 새 등급 **Fairwind Beacon**으로만 제공. 심사를 통과한 핵심 인프라 운영자, 동맹국 정부, 승인된 레드팀·보안 연구 업체가 대상이고 CrowdStrike, Palo Alto Networks, SentinelOne, Zscaler, Chainguard 등이 초기 파트너다. 가격은 입력 100만 토큰당 $6, 출력 $30.
- **Chrome에서의 실전 결과**: Chrome 보안팀이 CodeMender와 함께 Chromium C++ 코드에 돌려 **이전에 알려지지 않은 취약점 140개**를 찾았고, 같은 급 경쟁 모델보다 검증된 취약점을 5배 많이 찾았다고 한다. 패치 품질도 97% 이상의 비교에서 더 높게 평가됐다.
- **벤치마크(Google 발표)**: SEC-bench Pro pass@1 92.2%, SRE-Bench 99.2%, ExploitBench V8 100%, Chrome 임의 코드 실행 성공 63.5%. 프롬프트 인젝션 공격 성공률은 Gray Swan v2.0 기준 0.3%.
- 보안 연구자 5명이 48시간 테스트에서 제로데이 100개 이상을 보고했다고 한다.

## 왜 중요한가

- 최근 노트에서 본 것처럼 AI가 공격 쪽(ARTEX, 동적 weird machine 등)에서 빠르게 쓰이는 상황에서, 대형 랩이 **방어자에게 먼저 같은 수준의 능력을 주는** 배포 모델을 택했다. "공격 능력이 있는 모델은 신원 확인된 곳에만"이라는 접근 통제가 업계 표준이 되어 가는 신호다.
- 브라우저처럼 거대한 C++ 코드베이스에서 미발견 취약점을 대량으로 찾았다는 건, 앞으로 **패치 물량이 늘고 공개 주기가 빨라질** 수 있다는 뜻이다. 운영 측은 업데이트 속도를 맞출 준비가 필요하다.
- 벤치마크 수치는 모두 Google 자체 발표라 독립 검증 전이라는 점은 감안해야 한다.

## 출처

- [Google Blog: Advancing frontier cyber defense with Gemini Titanium (2026-12-16)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)
- [Google DeepMind Blog: Advancing frontier cyber defense with Gemini Titanium (2026-12-16)](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium)
