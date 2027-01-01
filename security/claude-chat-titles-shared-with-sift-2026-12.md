# Claude 대화 제목이 사기 탐지 업체 Sift로 전송된 사고: 2년 반 동안 이어졌다

> 한 줄 요약: Anthropic이 2024년 6월부터 2026년 12월까지 Claude 웹과 데스크톱의 대화·프로젝트·아티팩트 제목을 사기 탐지 업체 Sift에 실수로 보냈다고 밝혔다. 대화 본문은 공유되지 않았다고 한다.

## 핵심 내용

- **보낸 것**: 대화, 프로젝트, 아티팩트의 **제목**. 보통은 Claude가 만든 짧은 요약이지만 프롬프트 문장이 그대로 들어가기도 한다. **페이지 주소**도 보내졌고, 링크로 미리 채운 프롬프트가 섞였을 수 있다.
- **기간**: 웹과 데스크톱은 모든 요금제에서 **2024년 6월~2026년 12월**, 데스크톱의 Claude Code는 2026년 1~12월, 웹의 Claude Code는 2026년 1~5월이다.
- **위치 정보**: 2025년 9월~2026년 7월에 나온 모바일 앱에서 위치 권한을 허용한 경우, 일부 위치 데이터도 공유됐다.
- **해당 없음**: Claude API, Bedrock, Vertex AI, Foundry, **터미널의 Claude Code**, 정부용 Claude.
- **드러난 과정**: 연구자 David Bellamy가 데스크톱 앱 캐시에서 전송 기록을 찾아 공개했다. 주소는 `s-cdn.anthropic.com`이지만 **CNAME으로 Sift 쪽 서버**를 가리켰고, 제목과 함께 계정 ID와 약 75개의 기기 정보가 담겨 있었다.

## 왜 중요한가

- 제목만으로도 건강이나 법률 문제처럼 민감한 내용이 드러난다. "본문은 안 보냈다"가 곧 **안전하다는 뜻은 아니다**.
- 외부 스크립트는 기본 설정만으로 페이지 제목과 주소를 수집하는 경우가 많다. 내 서비스에 분석·사기 탐지 도구를 붙일 때는 **실제로 나가는 요청을 열어 확인**하고, 제목과 URL에 사용자 내용을 넣지 않는 것이 좋다.
- 사용자가 할 일: 열린 Claude 탭을 새로 고치고 데스크톱 앱을 다시 시작한다. 모바일은 **1.260709 이상**으로 올린다. Anthropic은 Sift와 함께 데이터를 삭제하고 있다고 밝혔다.

## 출처

- [Claude 고객센터: Chat titles and location data erroneously shared with our fraud prevention provider](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)
- [GitHub DavidBellamy/claude-sift-beacon-evidence: 캐시 파일 원본](https://github.com/DavidBellamy/claude-sift-beacon-evidence)
- [MLQ.ai: Anthropic says Claude sent chat titles to Sift by mistake since June 2024](https://mlq.ai/news/researcher-publishes-claude-desktop-cache-showing-sift-science-tracker-received-plaintext-chat-titles/)
