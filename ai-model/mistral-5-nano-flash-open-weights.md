# Mistral 5 Nano·Flash: Nvidia와 함께 사전학습한 오픈 웨이트 MoE

> 한 줄 요약: Mistral이 12월 17일 Nvidia(Nemotron 팀)와 공동 사전학습한 오픈 웨이트 MoE 모델 Mistral 5 Nano(95B, 활성 7B)와 Flash(422B, 활성 24B)를 프리뷰로 공개했다. 자체 발표 기준 오픈 모델 상위권 성능에 백만 토큰당 0.6달러 이하의 출력 가격이다.

## 핵심 내용

- **두 모델**: **Nano**는 전체 약 95B 중 **7B만 활성**화되는 MoE로 Hopper GPU 한 장에서 돈다. **Flash**는 전체 422B, **활성 24B**. 둘 다 프리뷰이고 추가 개선이 예고됐다.
- **Nvidia 공동 개발**: Nvidia DSX AI Factory 플랫폼에서 **Mistral·Nemotron 팀이 사전학습을 함께** 했고, 사후학습은 Mistral이 했다. Hugging Face 저장소 이름도 "NemoChonk"다.
- **성능(Mistral 발표)**: Artificial Analysis Intelligence Index에서 Flash 40.4, Nano 35.6으로 오픈 웨이트 모델 상위 5위 안에 둘 다 들었다고 한다. 블라인드 코딩 비교에서 Flash가 Kimi K3.1을 68%, DeepSeek-Flash-4.1을 64% 승률로 이겼다.
- **가격**: 백만 토큰당 Flash 입력 0.21달러·출력 0.60달러, Nano 입력 0.105달러·출력 0.30달러. Hugging Face, OpenRouter, Mistral API로 쓸 수 있다.
- **라이선스**: 수정 MIT 형태의 "Mistral Ecosystem Open-Weight 5". 대체로 자유롭게 쓰되 **매출이 큰 기업·모델 호스팅 업체는 예외**다. 공격용 보안 활용은 KYC를 거친 Cyber Program으로만 연다.

## 왜 중요한가

- Kimi·DeepSeek 같은 중국 모델과 직접 비교하며 **오픈 웨이트 상위권을 노리는 유럽 모델**이 나왔다. 칩 회사인 Nvidia가 사전학습에 직접 참여했다는 점도 눈여겨볼 만하다.
- 활성 7B짜리 Nano는 GPU 한 장에서 돌아가 **로컬·온프렘 배포** 후보로 현실적이다.
- 다만 "대기업은 예외"인 라이선스라 완전한 오픈소스는 아니다. 상업적으로 쓰려면 조건을 먼저 확인해야 한다.

## 출처

- [Mistral AI: Mistral 5 Nano and Flash (2026-12-17)](https://mistral.ai/news/mistral-5/)
- [Hugging Face: mistralai/NemoChonk-Flash-422B-A24B-Preview (2026-12-17)](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- [The Neuron: Everything That Happened in AI Today, December 18 (2026-12-18)](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-18-2026/)
