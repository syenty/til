# Anthropic 내부 Model 7, "자동화된 AI 연구" 위험 경고선을 넘다

> 한 줄 요약: Anthropic이 내부 모델 Model 7의 실제 성능을 근거로 "AI가 자기 후속 모델 개발을 자동화하는" 위험 등급을 "낮음"에서 "불확실"로 올리고, 다음 플래그십 모델의 사전학습을 1월 이후로 미뤘다(2026-12-11 보도).

## 핵심 내용

- **무엇을 평가했나**: Responsible Scaling Policy(RSP)의 재앙적 위험 항목 중 **자동화된 AI 연구(automated AI R&D)**, 즉 AI가 자신의 후속 모델 개발을 돕거나 대신하는 능력.
- **Model 7**: 8월 평가 때보다 훨씬 강한 내부 모델. Anthropic 역대 최고 ECI 점수를 냈다. 아직 후속 모델을 처음부터 만들지는 못하지만, 모델이 **실서비스 수준의 개선을 처음부터 끝까지 스스로 만들어 낸 첫 사례**들이 관측됐다.
- 이전에는 "예상되는 진척"을 근거로 경고를 걸었는데, 이번에는 **관측된 진척이 이를 확인**했다고 밝혔다. METR은 11월에 이미 임계점을 넘었을 수 있다고 지적했었다.
- **다른 항목**: 정렬(alignment) 위험은 "낮음" 유지(8월보다는 상승). 보안이 등급 상향의 큰 요인이었다. 어느 선두 개발사도 최상급 공격자의 가중치 탈취를 막을 만한 방어를 갖추지 못했다고 인정했다.
- **조치**
  - 다음 플래그십 모델 **사전학습을 1월까지 연기**(진척이 부족하면 더 미룸). 전면 중단은 아니다. 소규모 프로젝트, 실험적 사전학습, 기존 베이스 모델의 사후학습은 계속한다.
  - 새 플래그십 모델을 능력 연구에 쓰기 전 **14일 대기 기간**을 시험 중.
  - 더 깊은 위험 평가, 가중치 보호용 격리 컴퓨트 클러스터, 결함 있는 학습 환경 수정에 자원 투입.

## 왜 중요한가

- "AI가 AI를 만든다"는 재귀적 개선은 안전 논의에서 가장 큰 변곡점으로 꼽혀 왔다. 주요 개발사가 이를 가설이 아닌 **관측 결과**로 공식 문서에 적은 것은 처음 수준의 일이다.
- 위험 판단이 실제 학습 일정(사전학습 연기)과 연결되었다는 점에서, RSP 같은 자율 규제가 말뿐인지에 대한 하나의 시험 사례가 된다.
- 가중치 보안을 업계 공통의 미해결 문제로 명시한 점도 눈여겨볼 만하다.

## 출처

- [Anthropic: Risk report updates](https://www.anthropic.com/news/risk-report-updates)
- [Anthropic: Automated AI research risk update (Dec 2026)](https://www.anthropic.com/dec-2026-aird-risk-update)
- [The Decoder: Anthropic raises automated AI research risk to "uncertain"](https://the-decoder.com/anthropic-raises-automated-ai-research-risk-to-uncertain-after-internal-model-7-crosses-warning-threshold/)
