# Citrix Endpoint Management 클라우드 침해 (CVE-2026-90436): 한 달 전 경고된 Axis 결함으로 고객 데이터 유출

> 한 줄 요약: 기업용 모바일 기기 관리 서비스인 Citrix Endpoint Management 클라우드가 12월 24일 뚫려 고객 데이터와 자격 증명이 유출됐다. 이 클라우드를 쓴다면 저장된 키와 비밀번호를 모두 바꿔야 한다.

## 핵심 내용

- **원인**: 개발이 끝난 Java 웹 서비스 구성 요소 **Apache Axis 1.4**의 역직렬화 결함 **CVE-2026-90436**. 인증 없이 원격 코드 실행이 된다. 11월 6일 공개됐고 11월 18일 CISA의 실제 악용 목록(KEV)에 올랐다.
- **경과**: 공격자는 서버 한 대를 장악한 뒤 서비스 자격 증명, 고객 데이터베이스, **백업**까지 접근했다. 일부 고객이 피해를 봤고 수는 공개되지 않았다.
- **유출 가능 정보**: 이름, 이메일, 전화번호, **위치 기록**을 포함한 기기 정보, 디렉터리·게이트웨이 설정, 토큰, 인증서, 키. Citrix는 피해 고객의 키를 **암호화된 것까지 모두 노출된 것으로** 취급한다.
- **고객이 할 일**: Citrix는 모든 클라우드 고객에게 API 키, Apple VPP·DEP 토큰, APNs 인증서, AD·Entra ID 자격 증명, 정책으로 배포한 **Wi-Fi·VPN 비밀번호** 교체를 권한다. 12월 24일 이후 낯선 기기와 계정도 확인한다.
- **직접 운영하는 XenMobile Server**: 이번 유출과는 무관하지만 같은 결함이 **이미 공격받고 있다**. 10.15와 10.16용 핫픽스가 공지 CTX697472로 나왔다.

## 왜 중요한가

- 기기 관리 서버는 회사의 모든 휴대폰과 노트북에 설정을 내려보낸다. 여기 저장된 비밀번호와 인증서가 새면 **사내망으로 이어지는 열쇠**가 한꺼번에 나간다.
- KEV 등재 후 **한 달 넘게** 취약한 구성 요소가 운영 환경에 남아 있었다. 왜 남아 있었는지는 설명이 없다.
- Axis 1.x처럼 오래전에 멈춘 라이브러리는 제품 깊숙이 묻혀 있어 잘 보이지 않는다. 구성 요소 목록(SBOM)에서 **지원이 끝난 것**을 따로 찾아 둘 필요가 있다.
- 클라우드 서비스는 업체가 패치하지만, 그 안에 맡긴 **비밀값을 교체하는 일은 고객 몫**이다.

## 출처

- [Citrix: Notice of Security Incident, Citrix Endpoint Management cloud service (2026-12-28 갱신)](https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/)
- [SecurityWeek: Citrix Cloud Service Hacked via Known Apache Vulnerability (2026-12-29)](https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/)
- [CyberScoop: Citrix confirms Endpoint Management cloud breach and customer data theft (2026-12-29)](https://cyberscoop.com/citrix-endpoint-management-cloud-breach-cve-2026-90436-apache-axis/)
- [CSO: Citrix cloud breach exposes customer data](https://www.csoonline.com/article/4265519/citrix-cloud-breach-exposes-customer-data-triggers-widespread-credential-reset-warning.html)
