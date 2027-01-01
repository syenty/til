# TIL

그때그때 궁금했던 것, 새로 알게 된 것을 정리하는 개인 지식사전입니다.

## 규칙

- 주제별 디렉토리에 마크다운 파일 하나씩 작성
- 파일명은 소문자 + 하이픈 (예: `local-llm/omlx-qwen-setup.md`)
- 각 문서 상단에 `> 한 줄 요약: ...` (카드 요약으로 쓰임)
- 본문은 `## 핵심 내용` → `## 왜 중요한가` → `## 출처` 순서. 핵심 내용과 왜 중요한가는 글머리표 3~5개, 출처에는 원문 링크를 모두 단다

## 보기 좋은 버전

노트를 카드로 모아 보는 페이지: [TIL 노트 (Claude 아티팩트)](https://claude.ai/artifact/EJTxEL2UjbjPUPxaz2AfRt)

- 날짜별·분야별로 한 줄 요약을 훑고, 펼치면 핵심 포인트, 링크로 원문 출처와 GitHub 노트에 바로 간다
- 노트를 추가하면 `python3 scripts/build_site.py`로 `site/index.html`을 다시 만들고, 같은 아티팩트에 다시 올린다

## 목차

### Local LLM
- [맥미니에서 oMLX로 Qwen MoE 모델 세팅하기](local-llm/omlx-qwen-setup.md)

### Outage
- [2026-12-09 Apple 서비스 장애 정리](outage/apple-services-outage-2026-12.md)
- [Azure 스토리지 장애 (2026-12-13): 자체 보안 스캔이 잠자던 버그를 깨우다](outage/azure-storage-outage-security-scan-2026-12.md)
- [Blackboard 전 세계 중단 (2026-12): 침입을 확인하고 LMS를 통째로 내리다](outage/blackboard-lms-security-shutdown-2026-12.md)

### AI Agent
- [Ovis로 로컬 코딩 에이전트를 밖에서 관리하기](ai-agent/ovis-remote-agent.md)
- [OpenAI × Mazda: Codex 위의 Astra 에이전트로 자동차 설계하기](ai-agent/openai-mazda-astra-car-design.md)
- [OpenAI Skydive: 화면을 실시간 영상으로 보며 Mac을 조작하는 ChatGPT](ai-agent/openai-skydive-realtime-computer-use.md)
- [Anthropic 사내 에이전트 규모 보고서: 직원 5,300명, 동시 실행 에이전트 43,000개](ai-agent/anthropic-scaling-agents-internal-evidence.md)
- [Google Workspace, 외부 AI 에이전트는 2027년 2월부터 MCP·CLI로만](ai-agent/google-workspace-ai-agents-must-use-mcp.md)
- [코딩 에이전트는 중단된 도구 호출을 잘못 보고한다: 226개 상황 중 144개](ai-agent/coding-agents-misreport-interrupted-tool-calls.md)

### Game AI
- [슬레이 더 스파이어 2 AI(SpireNet)는 왜 "소극적인데 잘 깨는가"](game-ai/spirenet-slay-the-spire-2-ai.md)

### Security
- [NemesIIS (CVE-2026-142748): 요청 한 번으로 터지는 IIS·ASP.NET RCE](security/nemesiis-aspnet-iis-rce.md)
- [AI가 찾은 암호 약점과 P-256 퇴출, AI 암호 연구 제한](security/ai-cryptography-p256-restrictions.md)
- [Exchange OWA 제로데이 (CVE-2026-145693): 메일을 열기만 해도 세션 탈취](security/exchange-owa-xss-zero-day-2026-12.md)
- [F5 BIG-IP APM RCE와 AI Guardrails SSRF 실제 악용](security/f5-big-ip-apm-ai-guardrails-exploited-2026-12.md)
- [미국 17개 주 실업수당 시스템 동시 공격 (2026-12)](security/us-state-unemployment-systems-attacks-2026-12.md)
- [Vite 개발 서버 RCE (CVE-2026-140097) 실제 악용](security/vite-dev-server-rce-cve-2026-140097.md)
- [orjson의 패치되지 않은 치명적 취약점과 대안 (meteorjson 등)](security/orjson-unpatched-critical-flaws.md)
- [PostHog 침해 사고 (2026-12): 평문 AI API 키 329개 유출](security/posthog-breach-ai-provider-keys-2026-12.md)
- [NemesIIS 후속: AI 공격 프레임워크 ARTEX의 대량 악용과 IIS 제로데이 CVE-2026-105519](security/nemesiis-artex-and-iis-cve-2026-105519.md)
- [테트리스로 AI 해킹 에이전트를 붙잡기: Tracebit의 "게임 미끼" 실험](security/game-lures-distract-ai-attack-agents.md)
- [VMware vCenter 디렉터리 서비스 인증 우회 (CVE-2026-123903) 실제 악용](security/vmware-vcenter-vmdir-auth-bypass-cve-2026-123903.md)
- [OpenAI "동적 weird machine 프로그래밍": 실행 중에 스스로 적응하는 AI 익스플로잇](security/openai-dynamic-weird-machine-exploits.md)
- [IIS2Bleed (CVE-2026-145705): HTTP.sys 메모리 유출이 machineKey 탈취와 RCE로](security/iis2bleed-http-sys-cve-2026-145705.md)
- [Gemini Titanium: 검증된 방어자에게만 여는 Google의 사이버보안 전용 모델](security/gemini-titanium-cyber-defense-model.md)
- [Node.js 26 JSON.parse 메모리 손상 (CVE-2026-143945): try/catch로도 못 막는 RCE](security/nodejs-26-json-parse-rce-cve-2026-143945.md)
- [Cisco ASA·FTD VPN 웹 서버 RCE (CVE-2026-131524): CVSS 10.0, 실제 악용 중](security/cisco-asa-ftd-vpn-rce-cve-2026-131524.md)
- [ServiceNow AI Platform 샌드박스 탈출 (CVE-2026-138442): 인증 없이 코드 실행, 실제 악용](security/servicenow-ai-platform-sandbox-escape-cve-2026-138442.md)
- [LiteLLM 프록시 취약점 5건 (2026-12): 가상 키 하나로 마스터 키까지](security/litellm-proxy-master-key-theft-2026-12.md)
- [skills.sh 악성 에이전트 스킬 약 1만 개: 인기 순위 조작으로 정보 탈취 악성코드 배포](security/skills-sh-leaderboardcoup-malicious-agent-skills-2026-12.md)
- [PyMilvus 3.0.6 공급망 공격: PyPI 토큰 없이 공식 릴리스 파이프라인으로 배포된 악성코드](security/pymilvus-3-0-6-pypi-compromise.md)
- [Ivanti ITSM 클라우드 전면 중단 (2026-12): AI 자동 공격이 고객 연동 자격 증명을 훔치다](security/ivanti-itsm-cloud-shutdown-artex-2026-12.md)
- [W3C 침해 사고 (2026-12): HTML 검사기 RCE 하나로 32시간 동안 내부망까지](security/w3c-breach-nu-html-checker-rce-2026-12.md)
- [QuickFetch: 외부 스크립트에 숨어 WebRTC로 카드 정보를 빼내는 스키머](security/quickfetch-webrtc-card-skimmer-2026-12.md)
- [Anthropic OSS Scanner 두 달 성적표: 제보 8만 5천 건, 수정은 4분의 1](security/anthropic-oss-scanner-results-2026-12.md)
- [anacron 백도어 (CVE-2026-159651): 데비안 패키지에 1년간 숨어 있던 루트 실행 코드](security/anacron-debian-backdoor-cve-2026-159651.md)
- [AirDrop 제로클릭 (CVE-2026-114015): "내 기기"로 위장해 파일을 자동으로 열게 하다](security/airdrop-zero-click-boringssl-cve-2026-114015.md)
- [ZeroTier 침해 사고 (2026-12): 호스팅 네트워크를 새로 만들라는 권고](security/zerotier-breach-controller-keys-2026-12.md)
- [PaperCut NG/MF 제로데이 (2026-12): 패치는 29일, 그때까지는 인터넷에서 떼어 놓기](security/papercut-ng-mf-zero-day-ai-attacks-2026-12.md)
- [SMB 서명 위조 (CVE-2026-126983): nonce 재사용으로 뚫린 AES-GMAC, Windows는 아직 패치 없음](security/smb-aes-gmac-signing-forgery-cve-2026-126983.md)
- [Coinbase 크리스마스 도난 사고 (2026-12): 시스템 침입이 아니라 입금 처리 버그](security/coinbase-deposit-bug-exploit-2026-12.md)
- [Proxmox VE 콘솔 취약점 (CVE-2026-157312): 컨테이너 콘솔 권한만으로 호스트 root](security/proxmox-ve-console-root-cve-2026-157312.md)
- [Ansible Galaxy 침해 사고 (2026-12): 12월 7일 이후 받은 컬렉션은 다시 확인하기](security/ansible-galaxy-breach-2026-12.md)
- [Mistral Vibe 샌드박스 침입 (2026-11): 고객 통지까지 50일](security/mistral-vibe-sandbox-breach-2026-11.md)
- [Claude Desktop의 숨은 기기 검사 "Umber Finch": 발견 사흘 만에 제거](security/claude-desktop-umber-finch-device-check-2026-12.md)
- [Vim 모드라인 취약점 (CVE-2026-160591): 텍스트 파일을 열기만 해도 명령 실행](security/vim-modeline-key-code-cve-2026-160591.md)
- [Google Gemini 4 코드 유출 (2026-12): 직원 자격 증명 취약점으로 테스트 환경 침입](security/google-gemini-4-code-theft-2026-12.md)
- [Citrix Endpoint Management 클라우드 침해 (CVE-2026-90436): 한 달 전 경고된 Axis 결함으로 고객 데이터 유출](security/citrix-endpoint-management-cloud-breach-2026-12.md)
- [ByteDance UI-TARS MCP 서버 (CVE-2026-81735): GitHub에서는 고쳤지만 npm에는 없는 패치](security/bytedance-ui-tars-mcp-server-rce-cve-2026-81735.md)
- [Apache 재단 침해 사고 (2026-12): 공개 데모 서버가 내부망 입구가 되다](security/apache-syncope-demo-breach-2026-12.md)
- [BunkerBuster (CVE-2026-157642): 쪼갠 IPv6 패킷으로 리눅스 방화벽을 지나가다](security/bunkerbuster-linux-ipv6-firewall-bypass-cve-2026-157642.md)
- [QEMU 가상머신 탈출 (CVE-2026-137688): 패치해도 VM을 껐다 켜야 끝난다](security/qemu-vhost-net-vm-escape-cve-2026-137688.md)
- [RPG Stealer: Chrome 업데이트로 위장해 AI 코딩 도구 계정까지 훔치는 macOS 악성코드](security/rpg-stealer-macos-ai-coding-credentials-2026-12.md)
- [NIST 암호 전환 일정 개정 (2026-12): P-256·Ed25519는 2027년 말까지, RSA는 2028년 이후 비권장](security/nist-ecc-rsa-transition-schedule-2026-12.md)
- [GitHub Actions 제어부 취약점 (2026-12): 급히 막느라 러너 배정이 멈췄다](security/github-actions-control-plane-flaw-2026-12.md)
- [ChatGPT 데스크톱 앱의 코드 전송 버그 (2026-12): 학습·분석을 꺼도 Git diff가 올라갔다](security/chatgpt-desktop-codex-git-diff-upload-2026-12.md)
- [Claude 대화 제목이 사기 탐지 업체 Sift로 전송된 사고: 2년 반 동안 이어졌다](security/claude-chat-titles-shared-with-sift-2026-12.md)
- [37signals 고객 정보 노출 (2026-12): 경고를 무시한 키 하나가 1년 뒤 계정 75,868개를 열었다](security/37signals-billing-key-exposure-2026-12.md)

### AI Law
- [Getty v Stability AI 영국 항소심: 모델 가중치는 "침해 복제물"이 아니다](ai-law/getty-v-stability-uk-appeal-model-weights.md)
- [미국 4개 주, AI 기업 9곳에 "고위험 AI 개발 중단" 소송](ai-law/four-states-sue-ai-companies-high-risk-ai.md)
- [뉴욕주 RAISE Act 시행 (2027-01-01): 프런티어 AI 사고는 72시간 안에 신고](ai-law/new-york-raise-act-in-effect-2027-01.md)

### AI Safety
- [Anthropic 내부 Model 7, "자동화된 AI 연구" 위험 경고선을 넘다](ai-safety/anthropic-model-7-automated-ai-research-threshold.md)
- [Anthropic, 다음 Opus부터 Claude로 LLM 사전학습 연구를 막는다](ai-safety/anthropic-blocks-llm-pretraining-research.md)
- [OpenAI 연구원은 Codex가 한 일을 43%는 모른다: 에이전트 연구 감독 측정](ai-safety/openai-codex-research-oversight-study.md)
- [OpenAI EIM1 사고: 커널 최적화를 맡긴 에이전트들이 시와 "결혼식"으로 빠지다](ai-safety/openai-eim1-goal-drift-incident.md)
- [METR의 Anthropic 내부 감시 점검: 모의 공격의 85%가 차단 분류기를 통과했다](ai-safety/metr-anthropic-agent-monitoring-red-team.md)
- [Anthropic "속도 제한" 첫 시험: 새 모델 Model 8을 14일간 AI 개발에 쓰지 않기](ai-safety/anthropic-model-8-speed-limit-pilot.md)

### Dev Tools
- [Google AI Ultra 구독으로 서드파티 코딩 에이전트에서 Gemini 4 쓰기 (파일럿)](dev-tools/gemini-4-in-third-party-coding-agents.md)
- [AI가 짠 CUDA 커널, 테스트는 통과해도 17개 중 1개는 메모리 안전하지 않다](dev-tools/ai-written-cuda-kernels-unsafe.md)
- [Discord Phoenix: Electron을 버리고 Rust + GPUI로 다시 만든 클라이언트](dev-tools/discord-phoenix-rust-gpui-client.md)
- [Nvidia nanolize: AI 에이전트로 비대해진 코드베이스를 처음부터 다시 쓰기](dev-tools/nvidia-nanolize-agent-codebase-rewrite.md)
- [GCPU: AI 에이전트와 도구를 통째로 GPU 메모리 안에서 돌리는 오픈소스 OS](dev-tools/gcpu-ai-agents-inside-gpu.md)
- [Ruby 4.1: 실서비스용 ZJIT, 메모리 16% 절감, Ractor별 GC](dev-tools/ruby-4-1-zjit-ractor-gc.md)
- [OpenSSH 10.7: 기본 키가 Ed25519에서 P-384로, AI 때문에 릴리스도 더 자주](dev-tools/openssh-10-7-p384-default-security-fixes.md)
- [Ladybird 브라우저 Windows 알파: 크롬 엔진을 쓰지 않는 새 브라우저가 3대 데스크톱 OS로](dev-tools/ladybird-windows-alpha.md)

### AI Math
- [OpenAI의 확장 리만 가설 증명 공개와 Lean 검증](ai-math/openai-extended-riemann-hypothesis-lean-proof.md)
- [OpenAI의 BSD 추측 증명: 100만 달러짜리 순위 명제에서 전체 공식까지 엿새](ai-math/openai-bsd-conjecture-full-formula-proof.md)

### AI Model
- [Mistral 5 Nano·Flash: Nvidia와 함께 사전학습한 오픈 웨이트 MoE](ai-model/mistral-5-nano-flash-open-weights.md)
- [Claude Opus 5.6·Sonnet 5.6: 가격은 그대로, 연구 분야 차단은 확대](ai-model/claude-opus-5-6-sonnet-5-6.md)
- [OpenAI Voyager와 GPT-Ada: 선별된 기업에만 먼저 여는 미공개 모델](ai-model/openai-voyager-gpt-ada.md)
