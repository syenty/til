# 미국 17개 주 실업수당 시스템 동시 공격 (2026-12)

> 한 줄 요약: 2026-12-04부터 6일 동안 미국 최소 17개 주의 실업보험 시스템이 공격을 받아 여러 주가 포털을 내렸고, 사망자 명의 신청과 이메일·계좌 정보 변경이 급증해 "계정 탈취형 급여 사기"로 보인다(공격 방식과 주체는 아직 미확인).

## 핵심 내용

- **규모와 시점**: AP가 인용한 익명의 정부 관계자에 따르면 12월 4일(금)부터 6일 동안 최소 17개 주가 피해를 입었고, 최소 7개 주가 포털을 오프라인으로 돌렸다.
- **포털이 내려가거나 제한된 주 (12/9 기준)**: Kansas, Maryland, Missouri, New Jersey, Pennsylvania, South Carolina, South Dakota, Texas, Wisconsin. 다만 이 장애가 모두 공격 때문인지는 확인되지 않았다.
  - Maryland: BEACON 포털을 "사이버보안 사고 대응"으로 중단.
  - Kansas: 급여·고용주 세금·이의신청 서비스 중단, "기술적 사고"라고만 설명.
  - Wisconsin: 청구인 정보 보호를 위해 포털은 내렸지만 청구 처리는 계속.
- **패턴**: 단순 서비스 방해보다 사기에 가깝다.
  - 신청 건수 급증, 특히 **사망자 명의(deceased claimant indicators)** 신청 증가.
  - 기존 청구인의 **이메일·은행 계좌 정보가 비정상적으로 많이 변경**됨. 급여를 가로채고, 바뀐 이메일 때문에 본인은 알림을 못 받는 전형적인 계정 탈취 수법.
- **"AI 기반 공격"이라는 보도**: 여러 매체가 AI-driven이라고 썼지만, 실제로 AI가 어떻게 쓰였는지는 공개된 근거가 없다. 대량 자동화로 추정될 뿐이다.
- **수사**: 미 노동부 감찰관(Anthony D'Esposito)이 형사 수사가 진행 중이라고 밝혔다.

## 왜 중요한가

- 공공 급여 시스템은 신원 확인이 약하고 지급이 빨라 자동화된 사기의 표적이 되기 쉽다. 여러 주를 동시에 노린 것은 공통 취약점(공통 벤더, 비슷한 본인확인 흐름)을 노렸을 가능성을 시사한다.
- **로그인 이후 연락처·지급 계좌 변경**이 사기의 핵심 지점이다. 일반 서비스에서도 이메일·계좌 변경 시 재인증, 기존 연락처로 알림, 변경 직후 지급 보류 같은 통제가 왜 필요한지 보여 주는 사례.
- 연휴 시즌에 터졌고, 전년도에 연방 현대화 보조금이 취소된 상태였다는 점도 노후 공공 시스템의 리스크로 지적된다.

## 출처

- [Malwarebytes: Cyberattacks hit unemployment systems in at least 17 US states](https://malwarebytes.com/blog/news/2026/12/cyberattacks-hit-unemployment-systems-in-at-least-17-us-states)
- [Route Fifty: State unemployment websites hit by AI-driven cyberattacks](https://www.route-fifty.com/cybersecurity/2026/12/state-unemployment-websites-hit-ai-driven-cyberattacks/417698/)
- [WJLA: Cyberattacks hit at least 17 state unemployment systems, forcing portals offline](https://wjla.com/news/nation-world/cyberattacks-hit-at-least-17-state-unemployment-systems-forcing-portals-offline)
