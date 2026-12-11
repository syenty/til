# Getty v Stability AI 영국 항소심: 모델 가중치는 "침해 복제물"이 아니다

> 한 줄 요약: 2026-12-10 영국 항소법원이 만장일치로 Getty Images의 항소를 기각하며, 학습 데이터 사본을 담고 있지 않은 Stable Diffusion 가중치는 저작권법상 "침해 복제물(infringing copy)"이 될 수 없다고 판단했다.

## 핵심 내용

- **사건**: Getty Images가 Stability AI를 상대로 낸 소송. Stable Diffusion은 미국에서, 일부 Getty 사진으로 학습됐다. 영국 법원에서 다툰 핵심은 "학습된 모델을 영국에 들여와 배포한 것이 침해 복제물의 수입·배포인가"였다.
- **1심(2025-11)**: 모델은 사진 전체나 상당 부분의 사본을 담고 있지 않다고 판단했고, Getty는 이 사실 판단 자체는 받아들였다.
- **항소심 판단** ([2026] EWCA Civ 1599, Arnold 판사)
  - **사본이 없으면 침해 복제물도 없다**: Getty는 "학습 과정에서 사진을 복제했으니 그 결과물인 가중치도 침해 복제물"이라고 주장했지만, 법원은 사본이 아니고 사본을 담고 있지도 않은 것이 침해 복제물일 수는 없다며 모순이라고 봤다.
  - 비유: 역사책을 사실만 남을 때까지 고쳐 쓴 소설가의 소설이 Getty 논리대로라면 침해 복제물이 된다.
  - **수입·배포 조항**: 1988년 저작권법(CDPA)의 수입·배포 조항은 대체로 물리적 물건에 적용되므로 가중치의 전자적 다운로드는 해당하지 않는다고 봤다.
- **열어 둔 부분**: 모델이 저작물을 실제로 저장하고 있음이 입증되는 경우, 또는 스마트폰처럼 기기에 사전 탑재되어 물리적으로 수입되는 경우는 결론이 달라질 수 있다고 했다.

## 왜 중요한가

- "가중치 = 학습 데이터의 복제물인가"라는 AI 저작권의 핵심 쟁점에 대해 상급심이 처음으로 분명히 "아니다"라고 했다. 해외에서 학습한 모델을 영국에 배포하는 회사에 유리한 선례다.
- 반대 방향 판결도 있다. 독일 뮌헨 지방법원은 노래 가사를 모델 파라미터에 인코딩한 것 자체가 복제라고 봤다(GEMA v OpenAI, 확정 전). 즉 **"모델이 원본을 기억(memorize)·재현하는가"**가 국가별로 결론을 가르는 기준이 되고 있다.
- 영국 저작권법은 EU AI Act와 달리 해외에서 학습한 모델에 국내 규칙을 강제하지 않는다. 학습 자체의 적법성 문제는 이번 판결로 풀리지 않았다.

## 출처

- [The Decoder: UK court rules AI model weights aren't an infringing copy](https://the-decoder.com/uk-court-rules-ai-model-weights-arent-an-infringing-copy/)
- [TNW: Getty Images loses UK appeal against Stability AI](https://thenextweb.com/news/getty-images-stability-ai-uk-appeal-stable-diffusion)
