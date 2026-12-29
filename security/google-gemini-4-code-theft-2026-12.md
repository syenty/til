# Google Gemini 4 코드 유출 (2026-12): 직원 자격 증명 취약점으로 테스트 환경 침입

> 한 줄 요약: 공격자가 12월 24~25일 Google의 클라우드 테스트 환경에 들어가 Gemini 4 Hydrogen과 Carbon의 코드를 복사해 갔다. 모델 가중치까지 나갔는지는 Google이 밝히지 않았다.

## 핵심 내용

- **경로**: Google은 "직원 자격 증명과 관련된 취약점"이 악용됐다고만 했다. 침입한 곳은 Gemini 모델을 올려 둔 **독립된 클라우드 테스트 환경**이다. 구체적인 결함은 공개하지 않았다.
- **빠져나간 것**: 이미 출시된 두 모델 **Gemini 4 Hydrogen·Carbon의 코드 사본**.
- **Google이 부인한 것**: 모델 변조, 내부자 개입, 고객·사용자·학습 데이터 접근, 미공개 모델을 포함한 다른 모델 접근은 **흔적이 없다**고 한다.
- **아직 모르는 것**: **가중치** 포함 여부, 어느 버전인지, 공격자가 누구인지.
- **대응**: 공격자 접근을 차단하고 수사기관과 협력 중이다. Alphabet은 미국 증권거래위원회(SEC)에도 이 사고를 신고했다.

## 왜 중요한가

- "코드"와 "가중치"는 무게가 다르다. 가중치가 나갔다면 연산 자원만 있으면 **모델을 그대로 돌리고 안전장치도 떼어 낼 수 있다**. 발표문에 이 말이 없다는 점을 눈여겨봐야 한다.
- 운영 환경이 아니라 **테스트 환경**이 뚫렸다. 실제 자산이 들어 있다면 테스트 환경에도 운영과 같은 접근 통제와 감시가 필요하다.
- 크리스마스 연휴에 일어났다. 같은 날 [Citrix 클라우드](citrix-endpoint-management-cloud-breach-2026-12.md)도 침입당했다. 두 사건이 관련 있다는 근거는 없지만, **연휴에도 돌아가는 탐지와 대응**이 필요하다는 점은 같다.

## 출처

- [Google: 테스트 환경 무단 유출 공지 (2026-12-29)](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)
- [TNW: Google says a hacker stole Gemini 4 Carbon and Hydrogen code (2026-12-29)](https://thenextweb.com/news/google-gemini-4-code-stolen-hydrogen-carbon-breach)
- [Engadget: Google says a hacker stole code from two of its Gemini AI models (2026-12-29)](https://www.engadget.com/2358887/google-says-a-hacker-stole-code-from-two-of-its-gemini-ai-models/)
- [The Hacker News: Google Confirms Hackers Stole Gemini 4 AI Model Code in Christmas Cyberattack (2026-12-29)](https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html)
