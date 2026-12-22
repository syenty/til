# OpenAI Voyager와 GPT-Ada: 선별된 기업에만 먼저 여는 미공개 모델

> 한 줄 요약: OpenAI가 12월 21일 미공개 모델을 일부 기업·연구 기관에 먼저 주는 Voyager 프로그램과 첫 모델 GPT-Ada를 공개했다. 칩 설계와 커널 최적화에서 큰 향상을 내세우지만, 사이버보안 위험은 "Critical" 등급이다.

## 핵심 내용

- **접근 방식**: ChatGPT나 공개 API에는 없다. 신청한 조직 중 **선별된 곳에 용도별로** 열어 주며, Codex·API·파트너 플랫폼으로 쓴다. 가격과 일반 공개 일정은 나오지 않았다.
- **칩 설계**: 64비트 RISC-V CPU 코어 과제에서 최대 추론 설정으로 만든 설계의 **90%가 기준을 통과**했다. 통과한 설계의 추정 처리량은 기준 코어의 평균 **5.0배**(GPT-6.3 Astra는 2.1배)다.
- **커널 최적화**: 같은 트래픽을 처리하는 하드웨어 비용을 1억 달러에서 **최저 2,800만 달러**까지 줄일 수 있다고 주장한다. 목표 생성 속도에 따라 달라지는 값이다.
- **위험 등급**: OpenAI Preparedness Framework에서 **사이버보안 Critical**, 생물·화학과 AI 자기 개선은 High다. GPT-6.3 Astra도 같은 기준에 해당한다.
- **한계**: VentureBeat에 따르면 운영용 안전장치를 뺀 상태에서는 거부·지시 준수 벤치마크 일부가 GPT-6.3 Astra보다 **나빠졌고**, Mirrorcode에서는 91%로 Claude Fable 5.2(99%)에 뒤졌다.

## 왜 중요한가

- 가장 강한 모델을 **모두에게 동시에 내놓지 않는** 방식이다. 검증된 방어자에게만 연 Gemini Titanium과 비슷하지만, 이번에는 산업·연구 파트너가 대상이라 기업 간 AI 격차로 이어질 수 있다.
- AI가 칩과 커널을 개선하면 AI를 돌리는 비용이 내려가고, 그것이 다시 AI 개발을 앞당긴다. **자기 개선 고리**가 실제 비용 수치로 제시된 사례다.
- 다만 수치 대부분은 **OpenAI와 파트너의 발표**다. 예측 오차 14.5% 감소와 Mazda CX-5 항력 9.3% 감소는 GPT-Ada가 아니라 "Voyager 후보 모델"의 결과이니 구분해서 읽어야 한다.

## 출처

- [OpenAI: Voyager (2026-12-21)](https://openai.com/index/voyager/)
- [VentureBeat: OpenAI unveils powerful new model GPT-Ada (2026-12-21)](https://venturebeat.com/technology/openai-unveils-powerful-new-model-gpt-ada-for-math-chip-and-game-design-but-only-available-to-selected-enterprises-in-new-voyager-program)
