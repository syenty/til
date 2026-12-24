# QuickFetch: 외부 스크립트에 숨어 WebRTC로 카드 정보를 빼내는 스키머

> 한 줄 요약: 결제 페이지가 불러오는 외부 스크립트를 변조해 카드 정보를 훔치는 QuickFetch 공격이 DigiCert와 Barnes & Noble까지 번졌다. HTTP 대신 WebRTC로 빼내므로 CSP `connect-src`와 요청 감시로는 잡히지 않는다.

## 핵심 내용

- **공급망 경유**: 쇼핑몰을 직접 뚫는 대신 외부 업체의 **정상 JavaScript에 한 줄**을 끼워 넣는다. 12월 21일에는 개인정보 관리 업체 Clarip의 스크립트를 통해 Barnes & Noble 등이, 22일에는 TransPerfect의 번역 서비스 OneLink를 통해 **DigiCert 장바구니**가 당했다.
- **WebRTC로 받고 보낸다**: 로더가 결제 페이지에서만 깨어나 공격자 서버와 WebRTC로 연결하고, 스키머 코드를 받아 실행한 뒤 같은 채널로 카드 정보를 보낸다. 스키머는 **파일로 존재하지 않는다**.
- **훔치는 것**: 카드 번호, 유효 기간, CVV, 이름, 주소, 전화번호, 이메일. 고정된 RSA 공개 키로 암호화해 전송한다.
- **규모 확대**: 6월 소규모 쇼핑몰 72곳에서 시작해 10월부터 공급망 공격으로 바뀌었고, 12월에는 Gap, Lowe's, Spectrum 등 대기업으로 옮겨 갔다. 다만 이름이 나온 곳 모두에서 피해가 확인된 것은 아니며, **시험이나 준비 단계**만 포착된 곳도 있다.
- **추정 침투 경로**: S3·Azure·Google Cloud 저장소의 잘못된 권한 설정이나 탈취된 자격 증명으로 보인다.

## 왜 중요한가

- CSP를 잘 걸어 둔 사이트도 안심할 수 없다. `connect-src`는 **WebRTC를 막지 않고**, 요청만 보는 감시 도구에는 유출이 보이지 않는다.
- 결제 페이지에서는 번역·접근성·동의 배너 같은 **외부 스크립트를 최대한 빼는 것**이 가장 확실하다. 꼭 필요하면 고정 버전을 직접 호스팅하고 변경을 감시한다.
- 정적 파일을 올린 클라우드 버킷의 **쓰기 권한**은 고객사 결제 페이지의 코드 실행 권한과 같다. 버킷 정책과 배포 키를 점검할 이유가 된다.
- 점검할 때는 Sansec이 공개한 침해 지표를 쓴다. 이용자라면 일회용 가상 카드나 결제 한도 설정이 도움이 된다.

## 출처

- [Sansec: QuickFetch supply chain attacks (2026-12-22)](https://sansec.io/research/quickfetch-supply-chain-attacks)
- [BleepingComputer: DigiCert, Barnes & Noble sites compromised to steal credit cards (2026-12-23)](https://www.bleepingcomputer.com/news/security/digicert-barnes-and-noble-sites-compromised-to-steal-credit-cards/)
