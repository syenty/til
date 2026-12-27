# Blackboard 전 세계 중단 (2026-12): 침입을 확인하고 LMS를 통째로 내리다

> 한 줄 요약: 대학용 학습관리시스템 Blackboard가 보안 사고로 12월 26일 전 세계 LMS를 스스로 내렸고, 28일 새벽(한국 시간) 무단 접근을 확인했다. 직접 피해 고객은 "제한된 수"라지만 모든 학교가 하루 반 가까이 접속하지 못했다.

## 핵심 내용

- **경과(한국 시간)**: 26일 18:47 상태 페이지에 첫 공지가 올라왔고 "예방 조치"로 LMS 전체를 내렸다. 28일 03:06에는 **무단 접근**을 확인하고 복구 조치가 거의 끝났다고 밝혔다.
- **복구 전망**: 복구를 시작하면 대부분의 고객이 **24~36시간에 걸쳐** 돌아온다고 한다. 이 노트를 쓰는 시점에 복구 완료는 확인하지 못했다.
- **영향 범위**: 아프리카, 미주, 유럽, 중동, 아시아태평양의 SaaS 지역이 모두 멈췄다. 보스턴 대학교, 시러큐스 대학교, 홍콩 중문대학교, 벨기에 KU Leuven 등이 장애를 알렸다.
- **고객이 할 일**: 직접 침해되지 않은 고객과 협력사 일부도 **설정을 바꿔야** 하고, 일부는 접속이 복구되기 전에 끝내야 한다. 어떤 설정인지는 공개되지 않았다.
- **모르는 것**: 침입자, 침입 경로, 악용된 취약점, 개인정보 유출 여부. Blackboard는 정보가 영향을 받은 고객에게 직접 알리겠다고 했다.

## 왜 중요한가

- 일부 고객의 침해를 막으려고 **전체 서비스를 내린** 사례다. SaaS를 쓰면 내가 침해되지 않아도 공급사의 대응 때문에 멈출 수 있다.
- 대체 수단이 피해 크기를 갈랐다. KU Leuven은 **백업으로 임시 자료실**을 열었고, 1월 4일 시험이 시작되는 앤트워프 대학교는 SharePoint 기반 대체 시스템을 시험하고 있다. 핵심 SaaS의 데이터는 공급사 밖에서도 읽을 수 있어야 한다.
- 중단 직후에는 사칭 피싱이 뒤따르기 쉽다. KU Leuven은 자신들도 Blackboard도 링크로 비밀번호나 개인정보를 요구하지 않는다고 안내했다.

## 출처

- [Blackboard Status: Blackboard LMS Service Interruption - Global (2026-12-26)](https://status.blackboard.com/incidents/c35ypdd8l8zq)
- [CASRAI: Blackboard Confirms Intrusion, Plans Restoration (2026-12-27)](https://casrai.org/news/blackboard-unauthorised-access-restoration-24-36-hours-2026)
- [CASRAI: Blackboard: Some Customers Hit, Outage Goes On](https://casrai.org/news/blackboard-impacted-customers-subset-offline-27-december-2026)
- [Hacked.com: Blackboard outage extends into December 27 after security incident (2026-12-27)](https://hacked.com/news/blackboard-lms-global-outage-security-incident/)
