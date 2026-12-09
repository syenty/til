# Ovis로 로컬 코딩 에이전트를 밖에서 관리하기

> 한 줄 요약: [Ovis](https://ovis.sh/)는 herdr에서 돌아가는 코딩 에이전트(pi, opencode, Codex, Claude Code 등)를 폰이나 브라우저에서 채팅처럼 보고 답할 수 있게 해 주는 무료 오픈소스 클라이언트로, Tailscale과 함께 쓰면 맥미니의 oMLX + pi/opencode 세션을 집 밖에서도 관리할 수 있다.

## Ovis란

- **herdr 전용 클라이언트**다. herdr는 터미널 프로그램(코딩 에이전트)을 여러 pane으로 띄워 관리하는 앱이고, Ovis는 그 pane들을 원격에서 보여 준다.
- 예전 이름은 herdr web UI. "Ovis"는 라틴어로 양이라는 뜻이다 (herdr = 양치기).
- 무료, 광고 없음, 서버는 MIT 라이선스. 저장소: [devswha/ovis](https://github.com/devswha/ovis)
- 클라이언트: Mac/Windows/Linux 데스크톱 앱, iPhone/Android 앱, 브라우저(PWA)

### 주요 기능

- 에이전트 세션을 채팅 형태로 보기, 메시지 보내기
- 에이전트가 묻는 질문이나 권한 요청을 카드로 띄워 탭 한 번에 승인
- 라이브 터미널 + Esc/Tab/Ctrl 키 바 (TUI를 직접 조작해야 할 때)
- 플랜 추적, 내 응답을 기다리는 워크스페이스 표시
- 웹 푸시 알림

### 지원 에이전트

Claude Code, Codex, OpenCode, pi, Oh My Pi, OmO, Devin, Grok, Hermes, Antigravity 등.

- pi, Claude Code, Codex 등은 각 에이전트의 세션 저장소를 읽어서 채팅으로 보여 준다.
- OpenCode는 herdr가 보고한 세션을 OpenCode의 SQLite DB에서 읽는다.
- 세션을 특정하지 못하면 라이브 터미널 + herdr 상태 표시로 대체된다.

### 공식 Claude 앱의 Remote Control과 차이

| | Claude Remote Control | Ovis |
| --- | --- | --- |
| 대상 | Claude Code만 | pi, opencode, Codex 등 여러 에이전트 |
| 연결 경로 | Anthropic 서버 경유 | 직접 연결 / Tailscale·VPN·SSH 터널 / 선택적 릴레이 |
| 인증 | claude.ai 구독 로그인 필요 | 내 네트워크 기준 |
| 로컬 LLM 쓰는 세션 | 볼 수 없음 | 볼 수 있음 |

→ **로컬 모델로 pi/opencode를 돌리는 경우**가 Ovis가 가장 쓸모 있는 상황이다.

## 구조

```
[폰 / 브라우저]
      │  (Tailscale 등)
      ▼
Ovis 서버 (herdr 플러그인, :7317)
      │
      ▼
herdr ── pane: pi / opencode
              │  OpenAI 호환 API
              ▼
          oMLX (:8000) ── 로컬 모델
```

Ovis가 다루는 건 **에이전트까지**다. 에이전트가 어떤 모델을 부르는지는 상관없다.

## 세팅 (macOS)

### 1. herdr 설치

```bash
curl -fsSL https://releases.herdr.dev/app/install.sh | sh
```

- 설정 파일: `~/.config/herdr-app` (`settings.json`, `keys.json`, `layouts/` 등)

### 2. Ovis 설치

```bash
curl -fsSL https://ovis.sh/install.sh | sh
```

- 요구사항: herdr 0.9.0+, Bun 1.4+ (Node 불필요). 설치 스크립트가 Bun을 설치·업그레이드하고 Ovis를 herdr 플러그인으로 등록한다.
- herdr와 Bun이 이미 있으면 플러그인만 설치해도 된다.

```bash
herdr plugin install devswha/ovis
```

- 플러그인만 설치한 경우 herdr에서 **Start Ovis** 액션으로 서버를 켠다.

### 3. 로컬에서 확인

- herdr를 켠 상태에서 http://127.0.0.1:7317 접속 (기본값, localhost에서만 대기)
- 설치된 PWA는 주소에 묶이므로 `127.0.0.1`과 `localhost`를 섞어 쓰지 않는다.

### 4. 폰에서 접속 (Tailscale)

[Tailscale](https://tailscale.com/)은 WireGuard 기반 메시 VPN으로, 내 기기들을 하나의 사설 네트워크로 묶어 준다. 포트포워딩 없이 밖에서 맥미니에 붙을 수 있다.

1. 맥미니와 폰에 Tailscale 설치, 같은 계정으로 로그인
2. Tailscale이 켜져 있으면 Ovis가 HTTPS tailnet 주소(`https://<기기명>.<tailnet>.ts.net`)와 QR 코드를 만들어 준다
3. 설치 때 나온 QR 또는 herdr의 **Phone setup**으로 폰에서 열고 홈 화면에 추가

- PWA 설치와 푸시 알림은 **HTTPS(또는 localhost)에서만** 동작한다. 일반 HTTP로 LAN에서 접속하면 보기만 가능.
- `OVIS_TAILSCALE_SERVE_ONLY=1`은 페어링 코드 없이 접속하게 해 주는 옵션. **공개 프록시나 터널이 같은 포트에 닿는 경우 절대 켜지 않는다.**
- Tailscale 대신 SSH 터널, VPN, 자체 HTTPS 프록시도 가능.

### 5. 마무리 설정

| 항목 | 방법 |
| --- | --- |
| 텔레메트리 끄기 | `OVIS_TELEMETRY=0` 또는 `DO_NOT_TRACK=1`, 또는 Settings → About → Anonymous usage counts |
| 설치 시 브라우저 자동 열기 끄기 | `OVIS_NO_OPEN=1` |
| 잠자기 방지 | 시스템 설정에서 잠자기 끄기, 또는 `caffeinate -s` |
| 상시 실행 | README에 launchd 방법은 없음. `docs/guide.md`, `INSTALL.md` 확인 |

## 로컬 LLM(oMLX)과 연동

oMLX 세팅은 [맥미니에서 oMLX로 Qwen MoE 모델 세팅하기](../local-llm/omlx-qwen-setup.md) 참고.

### 평소 흐름

1. oMLX 서버 켜기, 모델 로드

   ```bash
   omlx start
   ```

2. **herdr 안에서** pi 또는 opencode 실행 (oMLX의 `http://localhost:8000/v1`을 provider로 등록해 둔 상태)
3. Ovis 목록에 세션이 뜨면 연동 완료
4. 밖에서는 폰으로 진행 상황 확인, 권한 승인, 다음 지시

### Ovis로 할 수 있는 것 / 없는 것

| 할 수 있음 | 할 수 없음 |
| --- | --- |
| pi/opencode 세션 보기, 지시 보내기 | oMLX 모델 로드·언로드·교체 |
| 질문·권한 요청 승인 | oMLX가 떠 있는지 직접 확인 |
| 라이브 터미널로 키 입력 (Esc로 중단 등) | 메모리, KV 캐시 상태 모니터링 |

모델 서버 쪽을 원격으로 다뤄야 하면:

- Ovis 라이브 터미널이나 SSH로 `omlx restart` 등 CLI 실행
- oMLX 관리 대시보드(`:8000/admin`)를 Tailscale을 통해 열기. oMLX가 localhost에서만 대기한다면 `tailscale serve`나 SSH 터널(`ssh -L 8000:localhost:8000 <맥미니>`)로 접근

### 주의

- **herdr 밖에서 실행한 에이전트는 Ovis에 안 보인다.** 터미널에서 `opencode`를 바로 띄우는 습관을 herdr 기준으로 바꿔야 한다.
- 맥미니가 잠들면 oMLX와 에이전트가 모두 멈춘다.
- 정리하면 "에이전트 작업은 원격으로, 모델 서버는 켜 둔 채로" 쓰는 구조.

## 정리

- Ovis = herdr pane의 에이전트를 폰/브라우저에서 채팅으로 다루는 클라이언트
- 설치는 herdr → Ovis 플러그인 → Tailscale 순서
- pi/opencode가 oMLX를 쓰든 클라우드 모델을 쓰든 Ovis 입장에서는 똑같다
- 모델 서버 관리는 Ovis 범위 밖이라 SSH나 oMLX 대시보드로 보완한다

## 참고

- [Ovis](https://ovis.sh/)
- [Ovis GitHub](https://github.com/devswha/ovis)
- [herdr](https://herdr.dev/)
- [Tailscale](https://tailscale.com/)
- [Claude Code Remote Control 문서](https://code.claude.com/docs/en/remote-control)
