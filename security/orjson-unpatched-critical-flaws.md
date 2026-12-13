# orjson의 패치되지 않은 치명적 취약점: 메인테이너 무응답, 대안은 meteorjson·json·pydantic

> 한 줄 요약: 월 2억 3,800만 다운로드의 Python JSON 라이브러리 orjson에서 코드 실행·JWT 위조까지 가능한 취약점 5건(CVE)이 공개됐는데, 메인테이너가 수개월간 응답하지 않아 최신 3.13.0도 고쳐지지 않은 상태다. Trail of Bits는 임시 포크 meteorjson을 내놨다.

## 핵심 내용

- **공개**: 2026-12-10 Trail of Bits가 "Unpatched critical vulnerabilities in orjson"으로 공개. 7/25에 GPT 계열 모델(GPT-5.6, GPT-6, GPT-6 Cyber)을 써서 발견했고, OpenAI도 독립적으로 찾아 8/19 연락을 시도했다.
- **취약점 (BleepingComputer 정리)**
  - CVE-2026-111182: 역직렬화 시 해시 충돌 검증 누락 → 키 바꿔치기로 권한 검사 우회. 예시로 **유효한 관리자 JWT를 위조**하는 시연이 있다. (2.0.10 ~ 3.13.0)
  - CVE-2026-111186: 문자열·숫자 배열 직렬화 시 메모리 경계 검사 부족 → 크래시·정보 노출·코드 실행. (3.12.0, 3.13.0)
  - CVE-2026-111189: 해제된 버퍼 접근(use-after-free 류) → 다른 요청의 데이터 노출 가능. (3.5.0 ~ 3.13.0)
  - CVE-2026-120505 / 120506: 중첩 배열·NumPy float 배열 직렬화 시 힙 오버플로 → DoS·코드 실행.
- **메인테이너 무응답**: PSF의 Seth Larson에게 8월 말 답장했지만 취약점을 확인하지 않았고 이후 연락 두절. CERT/CC도 10/26 연락했지만 답이 없었다. 그 사이 3.12.0, 3.13.0이 나왔지만 수정은 없다.
- **대안**
  - **meteorjson**: Trail of Bits 포크. orjson 3.13 API 유지, 2027-05-31까지 유지보수 예정인 임시 방편.
  - 표준 라이브러리 `json`, 또는 Pydantic의 `pydantic_core`/`jiter`.
  - conda-forge는 `orjson` 설치 시 meteorjson 구현을 배포하기 시작했다.
- **파급**: 직접 의존 패키지 약 3,000개, 간접 의존 약 17,000개. Home Assistant는 2026.12.2에서 orjson을 meteorjson으로 교체했고, Nabu Casa는 구버전의 원격 접속(Home Assistant Link)을 예방 차원에서 막았다.

## 왜 중요한가

- 임의 JSON을 받는 REST API라면 대부분 노출면이 있다. FastAPI 등에서 성능 때문에 orjson을 쓰는 경우가 많고, **직접 안 써도 간접 의존으로 들어와 있을 수 있다** (`pip show orjson`, `uv tree`, `pipdeptree`로 확인).
- 파서가 "같은 JSON을 다르게 읽는" 문제는 서명 검증과 실제 사용 값이 어긋나게 만들어 인증 우회로 이어진다. 속도만 보고 C/Rust 확장 파서를 고를 때 놓치기 쉬운 리스크.
- 널리 쓰이는 오픈소스가 1인 메인테이너에 의존할 때 생기는 공급망 리스크의 전형. AI 도구로 취약점 발견 속도가 빨라지면서 이런 "발견은 됐는데 고칠 사람이 없는" 상황이 늘 수 있다.

## 출처

- [Trail of Bits: Unpatched critical vulnerabilities in orjson (2026-12-10)](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/)
- [BleepingComputer: Unpatched critical orjson Python library flaws allow code execution](https://bleepingcomputer.com/news/security/unpatched-critical-orjson-python-library-flaws-allow-code-execution)
- [discuss.python.org: Critical unpatched vulnerabilities in orjson](https://discuss.python.org/t/critical-unpatched-vulnerabilities-in-orjson/110563)
- [Home Assistant: Critical security update in 2026.12.2](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/)
