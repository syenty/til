# ZeroTier 침해 사고 (2026-12): 호스팅 네트워크를 새로 만들라는 권고

> 한 줄 요약: 가상 사설망 서비스 ZeroTier의 내부 시스템에 12월 18~22일 침입자가 있었다. 호스팅 컨트롤러 키가 노출됐을 가능성이 있어, 회사는 네트워크를 새로 만들고 기기를 옮기라고 권고했다.

## 핵심 내용

- **경과**: 12월 21일 탐지해 한국 시간 25일 오전 10시에 공지했다. 예비 조사로는 **내부망, 데이터베이스, 일부 결제 정보**에 접근이 있었고 코드 저장소도 포함됐을 수 있다.
- **핵심 위험은 컨트롤러 키**: 이 키가 있으면 네트워크 설정을 바꿔 **모르는 기기를 추가**할 수 있다. ZeroTier는 키 접근 여부를 확인할 수 없으며, 접근됐다는 증거는 없다고 밝혔다.
- **트래픽 내용**: 기기 간 통신은 종단 간 암호화돼 있어 ZeroTier나 외부 기기가 읽을 수 없다고 설명했다.
- **권고 조치**: **새 네트워크를 만들어 기기를 모두 옮긴다**(공지 이후 만든 네트워크는 새 키를 쓴다). 기존 MFA를 지우고 다시 등록하며, 모르는 기기·관리자·설정 변경이 있는지 확인한다.
- **아직 모르는 것**: 침입 경로와 영향받은 고객 수는 공개되지 않았다. 외부 포렌식 조사가 예정돼 있어 내용이 바뀔 수 있다.

## 왜 중요한가

- 종단 간 암호화는 내용을 지킬 뿐 **누가 네트워크에 들어올 수 있는지**는 컨트롤러가 정한다. 관리 서버가 뚫리면 공격자가 정식 구성원으로 들어올 수 있다.
- 집 서버나 사내 장비를 ZeroTier로 연결했다면 바로 확인할 일이다. 사설망 안이라는 이유로 인증 없이 열어 둔 **SSH, NAS, 관리 페이지**가 있다면 따로 인증을 건다.
- 문제가 된 것은 **ZeroTier가 호스팅하는 컨트롤러의 키**다. 직접 운영하는 컨트롤러는 이 키에 의존하지 않지만, Central 계정을 함께 쓴다면 계정과 MFA는 점검한다.

## 출처

- [ZeroTier: Data Security Incident 공지 (2026-12-25 KST)](https://status.zerotier.com/posts/details/PEAUZTB)
- [Forethreat: ZeroTier says intruder could have accessed hosted network controller keys (2026-12-25)](https://forethreat.com/news/zerotier-security-incident-dec-2026/)
- [pwn.watch: ZeroTier discloses data security incident (2026-12-25)](https://pwn.watch/i/zerotier-central-controller-keys-data-breach-dec-2026)
