# W3C 침해 사고 (2026-12): HTML 검사기 RCE 하나로 32시간 동안 내부망까지

> 한 줄 요약: 공격자가 W3C HTML 검사기(Nu Html Checker)의 인증 없는 RCE로 들어와 32시간 동안 내부 시스템을 돌아다니며 계정 비밀번호 해시와 메일, 소스 코드에 접근했다. 검사기를 직접 운영한다면 26.12.22로 올려야 한다.

## 핵심 내용

- **침투 경로**: 검사기 웹 서비스의 `schema`·`preset` 파라미터가 `data:` URL을 포함한 **아무 스키마 URL이나** 받았다. 악성 Schematron 스키마가 내장 Saxon 9.1의 Java 확장 함수로 `Runtime.exec()`를 부르면 서버에서 명령이 실행된다. CVSS 9.8이고, CVE 번호 없이 `GHSA-h42g-x9f9-rgvr`로 공개됐다.
- **확산**: 12월 19일 침투 후 서버에서 찾은 **SSH 키와 비밀번호**로 설정 관리·백업 시스템까지 옮겨 갔다. 20일 "만든 적 없는 액세스 토큰" 경보로 발각됐고, 마지막 활동은 20일 16:40(UTC, 한국 시각 21일 01:40)이다.
- **노출된 것**: W3C 계정 **비밀번호 해시**, 회원·참여자 DB, 일부 직원·이사회 메일, 비공개 문서, 소스 코드와 설정. 웹 표준 문서는 변조되지 않았다고 확인했다.
- **대응**: 모든 계정 비밀번호를 초기화하고 서버를 정리하거나 재구축했다. HTML 검사기를 내렸고 CSS·피드·링크 검사기 등도 예방 차원에서 중단했다.
- **수정 버전**: `26.12.22`는 미리 등록된 스키마만 허용하고 Schematron 지원과 Saxon을 아예 뺐다.

## 왜 중요한가

- npm `vnu-jar`, Maven `nu.validator:validator`, Docker 이미지로 **사내나 CI에서 검사기를 웹 서비스로 띄운 곳**도 같은 공격을 받을 수 있다. 자기 파일을 명령줄로만 검사하는 방식은 그 자체로는 영향이 없다.
- 업데이트가 어렵다면 외부 접근을 막거나, 프록시에서 등록된 값이 아닌 `schema`·`preset`을 거부한다. **POST 본문까지** 검사해야 한다. 공개 운영 중이었다면 침해 여부를 조사하고 검사기가 읽을 수 있던 자격 증명도 교체한다.
- W3C 계정이 있다면 새 비밀번호를 설정하고, **같은 비밀번호를 쓴 다른 서비스**도 바꾼다. 실제 메일 내용을 인용한 피싱도 조심해야 한다.
- 별것 아닌 공개 도구라도 내부망과 붙어 있으면 입구가 된다. W3C도 외부 공개 서비스 격리와 비밀 관리 도구 도입을 후속 대책으로 내놨다.

## 출처

- [W3C: Security incident of 19-20 December 2026 (2026-12-21)](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)
- [GitHub Advisory: GHSA-h42g-x9f9-rgvr (2026-12-22)](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)
- [BleepingComputer: W3C resets all account passwords after hackers breach its systems (2026-12-23)](https://www.bleepingcomputer.com/news/security/w3c-resets-all-account-passwords-after-hackers-breach-its-systems/)
