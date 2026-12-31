# NIST 암호 전환 일정 개정 (2026-12): P-256·Ed25519는 2027년 말까지, RSA는 2028년 이후 비권장

> 한 줄 요약: 미국 정부가 AI 발견으로 위험해진 암호의 이름을 처음 공개했고, NIST는 P-256과 Ed25519를 바로 "비권장"으로 바꾼 뒤 2027년 말 이후 사용을 금지하기로 했다. 서명 검증과 양자내성암호를 섞은 하이브리드는 예외다.

## 핵심 내용

- **지금 바로 없앨 것**: 12월 30일 NSA·CISA·NIST 등의 공동 성명은 **DSA, 오래된 Diffie-Hellman 그룹(IKE 22·23·24), 페어링 기반 타원곡선 암호**를 가장 취약하다고 꼽았다. 그다음이 P-384·P-521을 뺀 소수체 타원곡선(P-256, Ed25519 등)이다.
- **2027-12-31 이후**: 384비트 미만 타원곡선은 **사용 금지**. 기존 서명 검증과 이미 보호된 데이터의 키 재계산만 허용한다.
- **2028-12-31 이후**: RSA와 P-384 이상 타원곡선도 **비권장**이 된다. **2032-12-31 이후**에는 양자컴퓨터에 취약한 공개키 암호를 전반적으로 금지할 계획이다.
- **하이브리드는 예외**: 금지된 방식도 ML-KEM처럼 승인된 방식과 함께 쓰는 키 교환의 한 요소로는 남길 수 있다. Symbolic Software는 `X25519MLKEM768`을 쓰는 TLS를 2027년 말에 걷어낼 필요가 없다고 해석한다.
- 새 일정은 기존 지침인 **SP 800-131A와 IR 8547을 대체**한다. 표는 JSON과 CSV로도 받을 수 있다.

## 왜 중요한가

- [P-256 퇴출 노트](ai-cryptography-p256-restrictions.md) 때는 업계 움직임으로 추측하던 대상이 **공식 목록과 날짜**로 확정됐다. P-256만이 아니라 SSH 키로 흔히 쓰는 **Ed25519**도 들어 있다.
- P-384나 RSA로 옮기는 것은 **임시 조치**다. 2028년 이후에는 이들도 비권장이 되므로, 새로 설계한다면 ML-KEM·ML-DSA까지 한 번에 계획하는 편이 낫다.
- 먼저 할 일은 목록 만들기다. VPN과 장비에 남은 DSA·옛 DH 그룹을 없애고, 사내 CA, 코드 서명, SSH, JWT 서명 키가 어떤 알고리즘인지 확인한다.
- 정부는 보안 강도가 **얼마나 떨어졌는지**는 밝히지 않았다. 그래서 각자 위험을 계산하기 어렵다는 비판도 나온다.

## 출처

- [NIST CSRC: Accelerating the Cryptographic Algorithm Transition (2026-12-30)](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
- [NIST: 알고리즘별 전환 일정표](https://csrc.nist.gov/projects/crypto-transitions/timelines)
- [NIST: 양자내성암호 후속 공동 성명 (2026-12-30)](https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography)
- [Symbolic Software: 후속 성명 분석 (2026-12-31)](https://symbolic.software/blog/2026-12-31-usg-post-quantum-follow-up/)
