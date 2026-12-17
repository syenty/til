# Google Workspace, 외부 AI 에이전트는 2027년 2월부터 MCP·CLI로만

> 한 줄 요약: Google이 "Workspace AI Tools Addendum"으로 Gmail·Drive 등에 접근하는 외부 AI 도구에게 일반 REST API 대신 Google의 MCP 서버나 Workspace CLI를 쓰도록 요구하고, Workspace에서 파생한 임베딩·메모리는 30일 넘게 보관하지 못하게 했다. 2027년 2월 1일 시행.

## 핵심 내용

- **경로 강제**: 2027년 2월 1일부터 외부 AI 에이전트가 Workspace REST API를 직접 부르면 차단이 아니라 **Standard Tier 쿼터로 제한**된다. 정상 경로는 Google이 운영하는 **Workspace MCP 서버** 또는 공식 CLI(`@googleworkspace/gwscli`)다.
- **30일 규칙**: Workspace 접근에서 파생한 "Google Technical Information"(**벡터 임베딩, 메모리 인덱스, 사용자 프로필, 파생 결과**)은 30일 넘게 보관할 수 없다. 메일·파일 자체는 사용자가 승인한 작업에만 쓰고, **모델 학습 금지**, 연결을 끊으면 파생 데이터까지 지워야 한다.
- **요금 체계**: 무료 Standard Tier는 프로젝트·제품별 **하루 MCP 요청 5,000건**. 2027년 4월 1일부터 유료 Scaled Tier는 Gmail·Calendar·Drive MCP 사용을 첫 요청부터 과금한다. Google은 활성 개발자 99% 이상이 무료 범위 안이라고 한다.
- **예외**: 같은 Workspace 조직 안에서만 쓰는 **사내 에이전트**는 MCP를 안 써도 된다(슈퍼 관리자 등록, 내부 OAuth 대상 한정, 외부 서비스와 접근 공유 금지).
- 발표는 11월 24일 Workspace Updates 블로그였고, 12월 중순 가이드 문서들이 갱신되며 다시 주목받았다. Claude·ChatGPT 같은 기존 커넥터가 바뀌어야 하는지는 아직 명시되지 않았다.

## 왜 중요한가

- 대형 플랫폼이 **MCP를 AI 에이전트의 공식 출입구**로 정한 첫 사례급 변화다. 앞으로 에이전트 연동은 "API 키 + 직접 호출"보다 "플랫폼이 운영하는 MCP 서버" 쪽으로 갈 가능성이 크다.
- 30일 보관 제한은 받은편지함 전체를 임베딩해 두고 오래 기억하는 **장기 메모리형 AI 비서** 설계에 직접 영향을 준다. 주기적 재색인이나 휘발성 캐시 구조가 필요해진다.
- 개인 계정과 업무 계정의 구분이 약관에서 분명하지 않아, Gmail·Drive를 쓰는 개인 자동화 스크립트나 에이전트도 2월 전에 접근 방식을 점검해 두는 게 좋다.

## 출처

- [Android Authority: Google will require third-party AI agents to use its MCP servers for Gmail and Drive access (2026-12-16)](https://www.androidauthority.com/google-ai-agent-rules-gmail-drive-mcp-30-day-limit-3747088/)
- [PPC Land: Google forces outside AI agents onto its Workspace servers from February 1 (2026-12)](https://ppc.land/google-forces-outside-ai-agents-onto-its-workspace-servers-from-february-1/)
- [Forbes: Google Is Changing The Rules For AI Agents Accessing Gmail And Drive (2026-11-30)](https://www.forbes.com/sites/janakirammsv/2026/11/30/google-forces-ai-agents-onto-mcp-to-reach-gmail-and-drive-data/)
