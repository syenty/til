# Google AI Ultra 구독으로 서드파티 코딩 에이전트에서 Gemini 4 쓰기 (파일럿)

> 한 줄 요약: Google이 개인 AI Ultra 구독자가 OpenCode, Amp 등 7개 서드파티 코딩 에이전트에서 API 키 없이 구독 계정으로 Gemini 4를 쓰도록 30일 파일럿을 열었다(2026-12-09 ~ 2027-01-09).

## 핵심 내용

- **대상 도구**: Amp, fx(Vercel), Hermes Agent, omp, OpenClaw, OpenCode, Pi.
- **모델**: Gemini 4 Neon(깊은 추론 + 빠른 완료), Gemini 4 Carbon(가장 강력, 장기 작업·깊은 디버깅), Gemini 4 Hydrogen(일상 코딩용 속도), Gemini 3.5 Flash-Lite(저지연·백그라운드).
- **사용량**: 서드파티용 **별도 월간 한도**가 있고 Antigravity, Gemini 앱, AI Studio 한도를 깎지 않는다(구체 수치는 비공개). 다 쓰면 Gemini API 키를 연결해 계속 쓸 수 있고, Ultra에 포함된 월간 API 크레딧을 받을 수 있다. 가장 높은 한도는 여전히 Antigravity.
- **대상**: 개인 @gmail.com 계정의 Ultra 구독자와 패밀리 플랜 관리자. 패밀리 그룹 구성원, Pro/Plus, Workspace·교육·Ultra for Business 계정은 제외.
- **연결 방법**: 에이전트의 모델 제공자 설정에서 "Google AI Ultra plan" 선택 → 브라우저에서 계정 선택 후 Connect → Gemini 4 모델 선택. 권한은 **추론 전용**이라 Gmail, Drive, Gemini 채팅, 결제, API 키에는 접근하지 않는다.
- **주의**: 공식 목록의 앱에서 내장 Ultra 옵션으로만 연결해야 한다. Antigravity 로그인을 재사용하거나 비공식 플러그인을 쓰면 약관 위반이다.

## 왜 중요한가

- 그동안 구독(정액)과 API(종량)는 분리되어 있어서, 서드파티 코딩 에이전트를 쓰려면 API 요금을 따로 내야 했고 구독 토큰을 우회 재사용하는 방식은 계정 정지 대상이었다. 모델 회사가 **구독을 공식적으로 외부 도구에 열어 준** 사례다.
- 코딩 에이전트 시장에서 "모델 회사 자체 툴"과 "오픈 하니스(OpenCode 등)" 경쟁 구도가 있는데, Google은 자사 툴(Antigravity)을 우선하면서도 외부 툴 사용자를 끌어오는 쪽을 택했다. 파일럿 결과에 따라 연장·파트너 확대 여부가 정해진다.

## 출처

- [Google Blog: Use your Google AI Ultra plan in eligible coding agents](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/)
- [The CODEW: Daily Tech Briefing, December 11, 2026](https://www.thecodew.com/2026/12/daily-tech-briefing-december-11.html)
