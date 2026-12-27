# OpenAI의 BSD 추측 증명: 100만 달러짜리 순위 명제에서 전체 공식까지 엿새

> 한 줄 요약: OpenAI가 12월 19일 밀레니엄 난제인 버치-스위너턴다이어(BSD) 추측의 순위 명제 증명을 공개한 데 이어, 27일 더 강한 "전체 공식" 증명 원고 2,478쪽을 올렸다. 앞의 것은 MIT의 Lean 기계 검증을 통과했지만 새 원고는 아직 독립 검증 전이다.

## 핵심 내용

- **BSD 추측이란**: 타원곡선의 유리수 해가 얼마나 많은지(**순위**)를 L-함수가 s=1에서 0이 되는 차수로 알 수 있다는 추측이다. 강한 형태는 그 지점의 **첫 계수 값**까지 정확한 공식으로 준다.
- **12월 19일 공개분**: 유리수 위 타원곡선의 순위 명제. 클레이 연구소의 **100만 달러 상금**이 걸린 형태다. MIT의 Andrew Sutherland가 관련 Lean 명제 6개를 도구 8개로 검사해 **48개 검사가 모두 통과**했고, 24일 재검사도 통과했다.
- **12월 27일 공개분(원고 날짜 25일)**: 원고 8편과 Lean 코드. 모든 수체 위의 **아벨 다양체**에 대해 전체 공식을 증명했다고 주장한다. MIT 검증 페이지는 아직 이 공개분을 다루지 않는다.
- **OpenAI가 밝힌 빈틈**: Artin 꼬임(twist)의 형식 명제는 차수만 다루고, 한 단계는 Lean 밖의 비교 결과에 기댄다. 19일 원고의 명제 18.3도 고쳤는데 정리 자체는 그대로라고 한다.
- **상금은 아직**: 클레이 연구소는 AI 증명도 "엄밀한 인간의 이해"에 이르러야 한다고 했다. 규정상 인정되는 매체에 출판된 뒤 최소 2년이 지나야 한다.

## 왜 중요한가

- 12일 [확장 리만 가설](openai-extended-riemann-hypothesis-lean-proof.md)에 이어 보름 사이에 또 나온 밀레니엄 난제 주장이다. Abhishek Saha 교수는 이 속도를 내부에서 **재귀적 자기 개선** 비슷한 일이 벌어지고 있다는 가장 뚜렷한 신호로 본다. 외부에서 확인된 사실은 아니다.
- "Lean을 통과했다"는 말은 **어느 명제가** 통과했는지까지 봐야 한다. MIT가 확인한 것은 순위 명제이고, 전체 공식은 함수체 위의 경우만 확인됐다. 수체 위의 전체 공식과 섞어 읽으면 틀린다.
- 수천 쪽 원고와 수백만 줄 코드가 며칠 간격으로 나오면 병목은 증명이 아니라 **사람의 이해와 검토**가 된다. 코드 리뷰에서 겪는 문제와 같은 모양이다.

## 출처

- [OpenAI math 저장소: PR #11, Add December 25 mathematics manuscripts and Lean formalizations (2026-12-27)](https://github.com/openai/math/pull/11)
- [Andrew Sutherland: OpenAI BSD 검증 페이지 (MIT)](https://math.mit.edu/~drew/openai-bsd)
- [The Decoder: OpenAI says its AI has now solved the stronger version of a Millennium Prize Problem (2026-12-27)](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/)
- [CASRAI: OpenAI claims proof of full BSD conjecture (2026-12-27)](https://casrai.org/news/openai-full-bsd-formula-proof-claim-2026)
