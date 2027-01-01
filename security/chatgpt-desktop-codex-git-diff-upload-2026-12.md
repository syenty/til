# ChatGPT 데스크톱 앱의 코드 전송 버그 (2026-12): 학습·분석을 꺼도 Git diff가 올라갔다

> 한 줄 요약: ChatGPT 데스크톱 앱의 Codex가 분석과 학습 설정을 모두 꺼도 커밋하지 않은 코드를 OpenAI로 보내고 있었다. OpenAI는 6월에 들어간 버그라고 인정하고 기능을 껐다.

## 핵심 내용

- **보낸 것**: 대화 한 턴이 끝날 때마다 추적 중인 파일의 **커밋 안 한 변경**과, `.gitignore`에 없는 **새 파일의 내용**을 턴당 최대 1MiB까지 보냈다. 모델이 건드리지 않은 파일도 포함됐고, 보안 업체 Mooth의 시험에서는 "hi"만 입력해도 전송됐다.
- **꺼도 소용없던 설정**: `~/.codex/config.toml`의 `analytics.enabled = false`와 "Improve the model for everyone" 끄기. OpenAI는 이 코드가 다른 분석 기능과 **다른 경로를 타면서 설정 확인을 건너뛰었다**고 설명했다.
- **비밀 값도 그대로**: 시험용으로 심은 가짜 API 키와 DB 비밀번호가 가려지지 않고 전송됐다. Git이 무시하는 파일은 빠졌다.
- **범위**: 12월 시험은 26.1218.102019 버전의 macOS·Linux 앱에서 이뤄졌다. ChatGPT 계정으로 로그인한 경우가 대상이고, **독립 실행형 Codex CLI**와 데이터 미보관(ZDR) 기업 계정은 해당하지 않는다고 알려졌다.
- **OpenAI의 조치**: 서버에서 이벤트를 버리도록 바꿨고, 받은 데이터는 약 닷새에 걸쳐 지운다. 학습을 끈 사용자의 데이터는 학습에 쓰지 않았다고 한다. 영향받은 사용자 수는 밝히지 않았고, 누구에게서 무엇을 받았는지도 알려 줄 수 없다고 했다.

## 왜 중요한가

- 6월 이후 이 앱으로 연 저장소에 커밋하지 않은 `.env`나 키가 있었다면 **노출된 것으로 보고 교체**하는 편이 안전하다. 실제 악용이 보고된 것은 아니다.
- `.gitignore`는 **아직 추적하지 않는 파일**에만 효과가 있다. 비밀 값은 프로젝트 폴더 밖이나 비밀 관리 도구에 두는 것이 낫다.
- 설정 확인을 기능마다 따로 하면 새 경로 하나가 빠지기 쉽다. 전송 코드는 **동의 여부를 검사하는 한 곳**을 반드시 지나게 만들어야 한다.

## 출처

- [GitHub openai/codex #71902: 분석을 꺼도 Git diff를 전송한다는 재현 보고 (2026-12-31)](https://github.com/openai/codex/issues/71902)
- [The Next Web: OpenAI Codex 버그와 삭제 계획 (2027-01-01)](https://thenextweb.com/news/openai-codex-bug-code-uploads-analytics-off)
- [Data Studios: OpenAI confirms ChatGPT Desktop sent local Git code (2027-01-01)](https://www.datastudios.org/post/openai-confirms-chatgpt-desktop-sent-local-git-code-analytics-off)
- [Munder Difflin: Did ChatGPT Desktop Upload Your Code? 시험 결과 비교 (2027-01-01)](https://munderdiffl.in/blog/chatgpt-desktop-uploads-code/)
