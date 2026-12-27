# AI가 찾은 암호 약점과 P-256 퇴출, 그리고 AI 암호 연구 제한

> 한 줄 요약: Anthropic과 OpenAI가 비공개 AI 모델로 널리 쓰이는 암호의 수학적 약점을 찾았다고 밝혔고, 브라우저·OS는 P-256 CA 신뢰를 2027년 초에 끊기로 했으며, AI로 새 암호 해독 기법을 만드는 사용은 금지되기 시작했다.

## 핵심 내용

- **발견 (2026-12-05 발표)**: Anthropic과 OpenAI가 각자 비공개 AI 모델로 기존 암호의 **수학적 기반**(구현이 아닌)에서 약점을 찾았다고 밝혔다. 어떤 알고리즘인지는 공개하지 않았고, NIST 양자내성암호(PQC) 표준에는 영향이 없다고 했다.
- 정부에는 비공개로 전달됐고, NSA는 그 전주에 PQC 전환을 서두르라고 권고했다.
- **P-256이 지목되는 이유**: 공식 확인은 없지만 업계 조치가 P-256에 몰려 있다. Bruce Schneier는 신뢰할 만한 소식통에게서 P-256이 "깨졌다"고 들었다면서도, 수학적 돌파가 곧바로 실전 공격이 되는 건 아니라고 했다. Mozilla는 국가급 공격자가 고가치 표적에 쓸 수 있는 "즉각적이지만 좁은" 위협으로 본다.

## 업계 대응

- **Chrome, Edge**: 2027년 3월까지 ECDSA P-256 CA 키 기반 인증서 체인에 경고를 띄우도록 신뢰 정책을 바꾼다. Google은 영향받는 CA 운영자를 8곳으로 추정한다(12월 2일 기준 Chrome이 신뢰하는 유효 TLS 인증서의 약 4분의 1, 다만 99% 이상이 3월 전에 만료).
- **Microsoft**: 2027년 2월 Windows 신뢰 루트 프로그램에서 P-256 루트 인증서 신뢰를 제거한다.
- **Cloudflare**: PQC 전환 목표를 2029년에서 2027년 말로 당겼다. 브라우저발 연결의 73%가 이미 PQC로 보호된다.
- **Let's Encrypt**는 더 큰 키 사용을 권장하고, **NIST**는 양자 취약 표준의 퇴출을 앞당기기로 했다.
- **OpenAI, Anthropic** 자체도 PQC 전환 기한을 2027년 상반기로 당겼다.

## AI 암호 연구 제한

- **Anthropic (12-08)**: 고객이 자사 모델로 **새롭거나 개선된 암호 해독 기법**을 개발하는 것을 금지했다. 기존 암호와 PQC 모두 대상이고, 암호의 바탕이 되는 수학 문제를 푸는 시도도 포함된다. 사이버 인증 프로그램에 승인된 보안 전문가도 예외가 아니다.
- **Google (12-27)**: Gemini Carbon과 Neon에 같은 취지의 차단을 넣기 시작했다. 널리 쓰이는 암호를 깨거나 그 수학적 가정을 약화시키는 사용은 막고, 교과서 수준의 학습, PQC 전환, 보안 검토, 수학 증명은 허용한다. 불필요한 거절이 생길 수 있다고 인정했다.
- OpenAI도 사내에서 암호를 약화시킬 수 있는 수학 문제에 AI를 쓰지 말라고 지시한 것으로 보도됐고, Reuters는 Google·OpenAI·Anthropic이 NSA 요청으로 AI 기반 암호 연구를 멈췄다고 전했다.
- NSA는 민감한 AI 암호 연구에 보안 인가를 요구하고, 중요한 발견을 NSA가 먼저 받아보는 방안을 검토 중이다.
- 반론: Ron Wyden 상원의원은 AI 기업이 암호 연구를 멈추거나 NSA가 암호를 통제하게 두면 미국인이 더 안전해지지 않는다고 반대했다. 1990년대 미국의 암호 규제가 소송과 집행 문제로 무너진 전례도 거론된다.

## 왜 중요한가

- 개발자 입장에서 당장 할 일은 **인증서·키 알고리즘 점검**이다. 사내 CA나 서비스 인증서가 ECDSA P-256 체인이면 2027년 2~3월 전에 P-384/RSA 계열이나 다른 CA로 옮길 계획이 필요하다.
- 양자컴퓨터가 아니라 **AI가 고전 암호를 먼저 흔들었다**는 점에서, PQC 전환이 "언젠가"가 아니라 2027년 과제가 됐다.
- AI 모델 이용약관이 특정 연구 분야를 금지하기 시작했다는 것도 새로운 흐름이다.

## 출처

- [Google DeepMind: Dedicated cryptanalysis safeguards for Gemini (2026-12-27)](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)
- [SecurityWeek: OpenAI, Anthropic Confirm Cryptographic Flaws as Browsers Move Away From P-256 (2026-12-07)](https://www.securityweek.com/openai-anthropic-confirm-cryptographic-flaws-as-browsers-move-away-from-p-256/)
- [Yahoo News (Reuters): Anthropic Introduces Restrictions on AI-Assisted Cryptography Research](https://www.yahoo.com/news/politics/articles/anthropic-introduces-restrictions-ai-assisted-111252158.html)
- [CNBC: NSA is weighing restrictions on AI-powered cryptography work (2026-12-06)](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html)
