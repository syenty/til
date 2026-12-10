# OpenAI × Mazda: Codex 위의 Astra 에이전트로 자동차 설계·시뮬레이션 돌리기

> 한 줄 요약: OpenAI가 Mazda와 함께 Astra 모델을 Codex 에이전트로 써서 CAD 수정, 메싱, 충돌·공기역학 시뮬레이션을 반복시켰고, 시뮬레이션 상 CX-5 항력을 9.3% 줄인 설계를 찾았다(실차 검증 전).

## 핵심 내용

- **Astra**: 설계, 메싱, 시뮬레이션, 최적화를 수행하는 OpenAI 모델로, Codex 안에서 에이전트로 동작한다.
- **작업 방식**: Mazda의 설계·시뮬레이션 가이드라인을 **Codex 스킬**로 만들어 넣고, Astra가 Siemens NX로 형상 수정 → HyperMesh로 메싱 → OpenFOAM(고정밀 확인은 STAR-CCM+)으로 해석을 반복했다.
- **결과 (모두 시뮬레이션)**
  - 크래시 캔: 직사각형 초기 형상 대비 더 가벼우면서 최대 전달 하중은 같고 흡수 에너지는 약 2배.
  - 앞 범퍼 패널: 약 24시간 만에 양산 패널보다 국소 압력 손실 12.8% 낮은 형상. 하지만 차 전체로 보면 후방 항력이 늘어 오히려 나빠졌다.
  - 그래서 **에이전트 4명씩 4팀**이 공용 메시지 보드로 결과를 공유하며 2017년형 CX-5 전체를 다뤘고, 항력 9.3% 감소 설계를 찾았다.
  - 대리 모델(surrogate): DrivAerML 500종 차량 데이터에서 항력 예측 오차가 5.7%(zero-shot) → 1.14%(67대 학습) → 0.95%(400대). NVIDIA DoMINO보다 나았다. 이 모델로 4시간에 1,200회 넘는 설계 시도를 해 8% 감소를 예측했다.

## 왜 중요한가

- 코딩 에이전트 + 스킬 구조가 소프트웨어 밖의 공학 툴체인(CAD, CAE)으로 넘어가는 사례다. 도메인 지식을 스킬로 주입하는 패턴이 그대로 통했다.
- 부분 최적화(앞 패널)가 전체 성능을 해친 것을 다중 에이전트 팀으로 풀었다는 점이 흥미롭다.
- 한계도 분명하다. 대리 모델을 상대로 최적화하면 모델 오차를 파고드는 "가짜 개선"이 나올 수 있고, 시뮬레이션 시간이 병목이 아니게 되면 대리 모델의 정확도와 유효 범위가 새 병목이 된다. 실차 시험은 아직 없다.

## 출처

- [OpenAI: Mazda × OpenAI automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra/)
- [The Neuron: Everything That Happened in AI Today, December 10, 2026](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-10-2026/)
