# Ivanti ITSM 클라우드 전면 중단 (2026-12): AI 자동 공격이 고객 연동 자격 증명을 훔치다 (Storm-3429)

> 한 줄 요약: Ivanti가 AI 공격 도구 ARTEX를 쓴 자동 공격을 받고 ITSM(헬프데스크) 클라우드를 모두 내렸다. 맡겨 둔 연동 자격 증명이 유출돼 고객사의 Microsoft 365 메일함까지 노려졌고, 12월 23일 보도 기준 복구 일정은 없다.

## 핵심 내용

- **경과**: 12월 17일 한 클라우드 환경에서 의심 활동이 처음 보였고, 20일부터 다른 환경으로 번졌다. Ivanti는 이후 **ITSM 클라우드 전체를 중단**했다.
- **유출된 것**: 고객이 플랫폼에 등록한 **연동용 자격 증명 데이터베이스**. Ivanti는 상용 ITSM 고객 모두에게 맡긴 자격 증명을 **유출된 것으로 간주**하라고 했다. 고객 수백 곳이 악용 시도를 신고했지만 성공 건수는 공개되지 않았다.
- **2차 공격**: 훔친 클라이언트 시크릿으로 고객사 **Microsoft Entra ID 앱**에 로그인한 뒤 Graph API로 사용자 목록과 메일을 조회했다. Expel이 본 사례에서는 메일함에서 "password", "vpn", "api key" 같은 단어를 검색했다.
- **AI의 역할**: Ivanti는 "최소한 ARTEX를 포함한" 자동화 AI 도구가 쓰였다고 했고, Microsoft도 공격자(**Storm-3429**)가 에이전트형 공격 프레임워크로 자동화했다고 평가했다.
- **침입 경로는 불명확**: Ivanti는 제로데이가 아니라 정상 기능의 악용으로 본다. 12월 초 공개된 ITSM 취약점 CVE-2026-126124(CVSS 10.0)와의 연관성도 확인되지 않았다.

## 왜 중요한가

- SaaS에 맡긴 **앱 시크릿은 우리 테넌트의 열쇠**다. 앱 전용 로그인은 대화형 로그인과 **MFA를 거치지 않아서**, 공급사가 뚫리면 사용자 계정 보호만으로는 막지 못한다.
- Ivanti ITSM을 쓴다면 연동된 앱 시크릿, API 키, 서비스 계정을 **모두 교체**하고, 12월 17일 이후의 Entra 앱 로그인과 Graph 활동 로그를 확인한다. ITSM 플랫폼에서 온 것처럼 보이는 인바운드 트래픽도 차단한다.
- 쓰지 않더라도 외부 SaaS에 준 Entra 앱 권한을 점검할 계기다. 특히 **전체 메일함 읽기**처럼 넓은 권한은 필요한 범위로 줄인다.
- [NemesIIS 때의 ARTEX](nemesiis-artex-and-iis-cve-2026-105519.md)가 이번에는 자격 증명 악용에 쓰였다. Bloomberg에 따르면 AI 이용 공격이 급증해 일부 침해 대응 업체는 신규 고객을 돌려보내고 있다.

## 출처

- [CyberScoop: Ivanti takes ITSM cloud offline after automated attack using AI tools (2026-12-22, 12-23 갱신)](https://cyberscoop.com/ivanti-itsm-cloud-offline-artex-ai-attack-storm-3429/)
- [TechTarget: Ivanti Cloud ITSM outage continues following security incident](https://www.techtarget.com/news/ivanti-cloud-itsm-outage-continues-following-security-incident/886593/)
- [TNW: Ivanti pulls its IT helpdesk cloud offline after an AI-driven attack (2026-12-22)](https://thenextweb.com/news/ivanti-itsm-cloud-offline-ai-attack-response-firms)
