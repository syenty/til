# OpenAI의 확장 리만 가설 증명 공개와 Lean 검증

> 한 줄 요약: OpenAI가 확장 리만 가설(ERH)을 포함한 수학 난제 증명 원고 12편을 Lean 형식 증명과 함께 공개했고(2026-12-12), 외부 수학자들이 돌린 Lean 기계 검증은 모두 통과했지만 "Lean 명제가 원래 추측과 정말 같은가"와 "사람이 이해할 수 있는가"는 아직 열린 질문이다.

## 핵심 내용

- **무엇을 냈나**: OpenAI의 `openai/math` 저장소에 2026-12-12 원고 12편이 추가됐다. 초월수론·디오판토스 문제와 함께 **데데킨트 제타 함수에 대한 확장 리만 가설**(유리수체의 원래 리만 가설 포함), abc 추측의 명시적 상한, Schanuel 추측 등을 풀었다고 주장한다. 대부분 Lean 형식화가 함께 실렸다.
- **증명 규모**: ERH 원고는 약 145~150쪽이고, 200쪽 넘는 원고와 100쪽 넘는 원고 두 편(역시 AI 생성)에 크게 기댄다. Lean 쪽은 파일 1,083개, 약 20만 줄이며 Mathlib만 의존한다.
- **외부 검증 1 (Waterloo, Michael Rubinstein)**: Claude Code로 공개 저장소를 받아 전체 컴파일, 공리 점검(Lean 표준 공리 3개만 사용), 커널 재검증, Comparator 도구로 주요 정리(RH, 디리클레 L-함수 GRH, ERH) 대조, lean4lean 등 독립 검증기 5개를 돌렸고 "모든 검사 통과"로 보고했다.
- **외부 검증 2 (MIT, Andrew Sutherland)**: 역시 Claude Code로 Lean 증명을 검사했고, ERH와 abc 추측 여러 버전이 통과했다. 다른 명제 하나는 보조 정리 문제로 비교 테스트에서 떨어졌다.
- **남은 질문**: 기계 검증은 "Lean에 적힌 명제가 Lean 공리에서 따라 나온다"까지만 보장한다. 그 Lean 명제가 수학자들이 말하는 RH/ERH와 정확히 같은 뜻인지는 별도로 확인해야 한다고 두 검증자 모두 강조했다.
- **읽기 어려움**: Abhishek Saha 교수는 이 증명을 "초인적 AI가 불러낸 환각 같은 꿈, 인간 수학과 닮은 데가 거의 없다"고 평했다. OpenAI 모델이 계산 복잡도 논문들을 쓰며 만든 새 이론을 끌어다 쓰는 것으로 보인다고.
- **이력상의 주의점**: 같은 저장소는 10월 7일 부호 오류로 원고 3편을 철회한 적이 있고, 10월 26일 "지수 시간 가설(ETH)이 거짓" 주장은 Impagliazzo·Paturi·Williams 그룹이 독립 검토 중이다.

## 왜 중요한가

- 리만 가설은 밀레니엄 난제 중 하나다. Lean 검증까지 통과했다는 건 "AI가 낸 증명이 틀렸을 가능성"을 크게 줄여 준다. 수학 검증의 병목이 사람 심사에서 **형식 검증 + 명제 대조**로 옮겨 가는 장면이다.
- 동시에 "맞다는 건 기계가 확인했지만 왜 맞는지는 사람이 모른다"는 새로운 상황이 생겼다. 수학의 목적이 이해인가 참값 확인인가라는 질문이 현실 문제가 됐다.
- 개발자 관점에서도, 검증자들이 Claude Code로 20만 줄짜리 Lean 프로젝트를 빌드·검증했다는 점이 눈에 띈다. 코딩 에이전트가 증명 검증 파이프라인의 실무 도구가 되고 있다.

## 출처

- [OpenAI math 저장소 history.md](https://github.com/openai/math/blob/main/history.md)
- [Michael Rubinstein, OpenAI ERH 검증 페이지 (Waterloo)](https://www.math.uwaterloo.ca/~mrubinst/openai_erh/)
- [The Decoder: Math professor calls OpenAI's new extended Riemann hypothesis proof "a psychedelic dream" (2026-12-13)](https://the-decoder.com/math-professor-calls-openais-new-extended-riemann-hypothesis-proof-a-psychedelic-dream-conjured-up-by-a-superhuman-ai/)
- [Scientific American: The AI Riemann hypothesis proof is true, independent mathematicians confirm](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/)
