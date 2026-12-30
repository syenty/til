# Apache 재단 침해 사고 (2026-12): 공개 데모 서버가 내부망 입구가 되다

> 한 줄 요약: 관리자 계정을 공개해 둔 Apache Syncope 데모 서버를 통해 침입자가 Apache 재단의 일부 내부 시스템과 백업까지 들어갔다. 재단은 프로젝트 소스 코드와 릴리스는 영향받지 않은 것으로 본다.

## 핵심 내용

- **경로**: 계정·권한 관리 도구인 Syncope의 공개 데모는 누구나 시험해 보도록 **관리자 계정**을 알려 주고 있었다. 여기에 관리자가 서버 명령을 실행할 수 있는 **ConnId CMD 커넥터**가 기본으로 들어 있었다(CVE-2026-149407).
- **피해 범위**: 일부 내부 시스템과 백업, 그 안에 저장된 **자격 증명**. 데이터가 실제로 복사됐는지, 누가 했는지는 공지에 없다.
- **대응**: 12월 8일 발견, 21일 공지. 데모를 내리고 침입 경로를 막았으며, 노출됐을 수 있는 자격 증명을 교체하고 조치가 필요한 프로젝트에 연락했다.
- **수정판**: Syncope **4.1.5와 4.2.0**(12월 18일). 3.0.x와 4.0.x는 별도 수정판이 없어 이 버전으로 옮겨야 한다.

## 왜 중요한가

- "관리자만 쓸 수 있는 기능"은 관리자 계정을 공개한 데모에서는 **누구나 쓰는 기능**이 된다. CVSS 7.2라는 점수도 관리자 권한이 이미 있다고 가정한 값이다.
- 데모 서버는 뚫린다고 가정하고 **내부망, 백업, 운영 자격 증명과 분리**해야 한다. 이번에도 데모 자체보다 거기서 이어진 길이 문제였다.
- Syncope를 쓴다면 업그레이드로 끝나지 않는다. 번들 디렉터리에 **ConnId CMD 커넥터 JAR**이 남아 있으면 지우고 Syncope Core를 모두 재시작한다.

## 출처

- [Apache Infrastructure: 보안 공지 (2026-12-21)](https://infra.apache.org/blog/security-notice-2026.html)
- [oss-security: Apache Syncope 4.2.0·4.1.5 보안 수정 종합 공지 (2026-12-22)](https://seclists.org/oss-sec/2026/q4/1275)
- [The Hacker News: Apache Software Foundation Breached via Public Syncope Demo (2026-12-30)](https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html)
