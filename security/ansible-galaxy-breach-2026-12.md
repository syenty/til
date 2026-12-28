# Ansible Galaxy 침해 사고 (2026-12): 12월 7일 이후 받은 컬렉션은 다시 확인하기

> 한 줄 요약: Ansible의 공식 컬렉션 저장소 Galaxy가 보안 사고로 12월 26일부터 내려가 있다. 발견한 Lava Security는 공격 시점을 12월 7일로 보며, 배포된 컬렉션이 변조됐는지는 아직 밝혀지지 않았다.

## 핵심 내용

- **공식 확인된 것**: Ansible 커뮤니티 팀이 **보안 사고**를 인정하고 사이트를 내렸다. 자격 증명을 교체하고 모든 Galaxy 세션을 무효화했다. 복구 일정은 없다.
- **Lava의 주장**: 공격자가 **제로데이**로 운영 인프라에 침입했고, 공격일은 **12월 7일**, 발견과 Red Hat 신고는 12월 26일이다. 기술 세부는 Red Hat과 조율 중이라 공개하지 않았다.
- **아직 모르는 것**: 컬렉션이 실제로 **변조됐는지**가 가장 큰 미해결 질문이다. 12월 28일까지 이름이 나온 악성 컬렉션은 없다.
- **확인 방법**: 12월 7일 이후 받은 컬렉션을 CI, 사내 미러, 캐시, 실행 환경 이미지까지 포함해 목록으로 만들고, 승인 당시의 **SHA-256** 값이나 믿을 수 있는 사본과 비교한다. 로그와 내려받은 파일은 지우지 말고 보관한다.

## 왜 중요한가

- Ansible은 서버 전체를 바꿀 수 있는 **높은 권한과 비밀값**을 들고 돈다. 컬렉션 하나가 변조되면 그것을 실행한 인프라 전체가 위험해진다.
- **버전 고정만으로는 부족하다.** 저장소 자체가 뚫리면 같은 버전 번호로 다른 내용이 내려올 수 있다. 해시까지 고정하거나 검증한 사본을 사내에 두어야 한다.
- 설명할 수 없는 차이가 나오면 실행을 멈추고, 그 작업이 접근할 수 있던 자격 증명을 교체한다.
- [PyMilvus 사고](pymilvus-3-0-6-pypi-compromise.md)는 패키지 하나의 릴리스 과정이 뚫린 경우이고, 이번에는 **저장소 운영 인프라**가 뚫렸다. 확인해야 할 범위가 훨씬 넓다.

## 출처

- [Ansible 포럼: Galaxy.ansible.com currently down (2026-12-26, 12-28 갱신)](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)
- [Lava Security: Lava Uncovers Breach of Ansible's Official Registry (2026-12-28)](https://lava.security/blog/ansible-galaxy-compromise)
- [TNW: Ansible Galaxy 'will remain offline' after breach, its team says (2026-12-28)](https://thenextweb.com/news/ansible-galaxy-breach-lava-security-red-hat-offline)
