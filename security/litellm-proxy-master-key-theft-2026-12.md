# LiteLLM 프록시 취약점 5건 (2026-12): 가상 키 하나로 마스터 키까지

> 한 줄 요약: LLM 게이트웨이 LiteLLM에서 최고 CVSS 9.9의 취약점 5건이 공개됐다. 가상 키 하나로 마스터 키와 AI 제공자 키를 읽을 수 있고, 구버전은 키 없이도 관리자 권한을 뺏긴다(2026-12-18).

## 핵심 내용

- **GHSA-6g5v-v6mm-qqfv (9.9)**: 폼 `Content-Type`을 대소문자를 섞어 보내면 인증 단계는 본문을 비었다고 보고, 핸들러는 JSON으로 읽는다. 검사를 건너뛴 요청으로 **제공자 API 키, 마스터 키, DB URL, 클라우드 자격 증명**을 빼낼 수 있다. 모델 하나로 제한된 가상 키로도 가능하다.
- **GHSA-w3rf-r5cc-8jcg (8.8)**: 사용량 로그의 쿼리 인젝션으로 **proxy_admin 계정**을 만들고, custom_code 가드레일의 샌드박스를 벗어나 컨테이너에서 명령을 실행한다. DB와 기본 로깅을 쓰는 프록시가 대상이다. 구버전은 **인증 없이도** 같은 경로에 닿는다(GHSA-pr9m-xfj5-j534, 9.8).
- **나머지 2건**: 가짜 비용을 쌓아 예산을 소진시키는 서비스 거부(8.2), MCP OAuth 탐색을 이용한 SSRF(7.5).
- **고친 버전**: **1.108.33, 1.112.9, 1.113.7, 1.114.1**. 1.108.21과 1.111.1은 무인증 경로만 막았고 1.114.0도 아직 취약하다.
- **악용 여부**: 12월 18일 기준 확인된 악용과 공개 PoC는 없다. CVE 번호도 확인되지 않아 **CVE 기준 스캐너는 놓칠 수 있다**.

## 왜 중요한가

- LLM 게이트웨이는 여러 회사의 **AI 키를 한곳에 모아 둔 금고**다. 하나가 뚫리면 연결된 모든 제공자 키를 바꿔야 한다. 앞서 다룬 PostHog의 키 유출과 같은 종류의 위험이다.
- 업데이트만으로 끝나지 않는다. 신뢰할 수 없는 사용자가 접근할 수 있었다면 **마스터 키·제공자 키·DB 비밀번호를 교체**하고, 모르는 proxy_admin 계정과 가드레일이 있는지 확인한다.
- 당장 못 올리면 앞단 프록시에서 소문자가 아닌 `Content-Type`을 거부하고 `disable_spend_logs`·`disable_error_logs`를 켠다. `parse_request_body_like_route`를 `false`로 두면 패치 후에도 9.9 취약점이 되살아난다.
- 같은 요청을 두 곳에서 **다르게 해석**해 생긴 전형적인 버그다. 인증과 처리는 같은 파서 결과를 써야 한다.

## 출처

- [GitHub Advisory: GHSA-6g5v-v6mm-qqfv (2026-12-18)](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv)
- [GitHub Advisory: GHSA-w3rf-r5cc-8jcg (2026-12-18)](https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg)
- [GitHub Advisory: GHSA-pr9m-xfj5-j534 (2026-12-18)](https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534)
- [Phoenix Security: LiteLLM Proxy Takeover (2026-12-18)](https://phoenix.security/litellm-proxy-takeover-ghsa-6g5v-v6mm-qqfv-master-key-theft/)
