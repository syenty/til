# 2026-12-09 Apple 서비스 장애 정리

> App Store·Apple Music·Apple TV 등이 약 1시간 24분 동안 장애를 겪었고, 개발자용 결제·TestFlight 서비스는 더 오래 갔다. 같은 시간대 Cloudflare 탓이라는 말이 돌았지만 확인된 연관은 없다.

## 무슨 일이 있었나

| 시각 (KST, 12/9) | 미 동부 (12/8) | 내용 |
| --- | --- | --- |
| 09:06 무렵 | 19:06 | Downdetector에 Cloudflare 관련 신고 증가 시작 |
| 09:07 | 19:07 | Cloudflare 상태 페이지: Cloudflare Network Interconnect 설정 문제를 "해결됨"으로 표시 |
| 09:33~09:37 | 19:33~19:37 | Apple 시스템 상태 페이지에 App Store, Apple Music, Apple TV, iTunes Store, Podcasts 장애 게시 ("일부 사용자에게 간헐적 문제") |
| 10:24 | 20:24 | Apple 개발자 상태 페이지에 App Store Connect, TestFlight, 인앱 결제 관련 서비스 장애 게시 |
| 11:01 | 21:01 | 일반 사용자용 서비스 전부 "해결됨" (약 1시간 24분) |
| 이후 | | 개발자 상태 페이지에는 인앱 결제, 영수증 검증, 서버 API·알림, Advanced Commerce API, App Store Connect, TestFlight가 한동안 계속 장애로 남음 |

- Apple은 원인을 밝히지 않았다.
- Downdetector에는 Apple Pay, Apple Support, Apple Store 신고도 늘었지만 Apple 상태 페이지에는 오르지 않았다.

## Cloudflare 탓이었나?

확인된 바 없다. 알 수 있는 사실은 이 정도다.

- Cloudflare 신고 증가는 Apple 장애 공지보다 30분쯤 **먼저** 시작됐다.
- 그 시각 Cloudflare 상태 페이지에 있던 건 CNI 설정 문제(곧바로 해결)와 예정된 유지보수뿐이고, 웹사이트 접속 장애는 없었다.
- 같은 날 Cloudflare 보안 사고 루머가 X에 돌고 있어서, 신고 일부는 "뭔가 안 되면 Cloudflare 탓"으로 몰린 것으로 보인다.

**배운 점:** Downdetector 그래프가 동시에 튀었다고 원인이 같다는 뜻은 아니다. Downdetector는 사용자 신고 수라서, 사람들이 의심하는 서비스 이름에도 신고가 쌓인다. 원인 판단은 각 회사의 공식 상태 페이지나 사후 보고서(post-mortem)를 보고 해야 한다.

## 3주 만의 두 번째 장애

- **2026-11-17 (KST 11/18 01:45 무렵 시작):** iCloud 계정·로그인, iCloud Mail, App Store, Apple Music, Apple Pay 등이 몇 시간 동안 장애. 사용자가 강제 로그아웃되고, 일부 새 iPhone은 활성화가 안 됐고, 애플 스토어 매장 결제도 멈췄다. Apple은 "내부 업데이트" 때문이며 사이버 공격은 아니라고 밝혔다. 완전 복구까지 6시간 가까이 걸렸다.
- **2026-12-09:** 위의 장애. 원인 미공개.

## 장애가 의심될 때 확인할 곳

| 용도 | 주소 |
| --- | --- |
| Apple 일반 서비스 | https://www.apple.com/support/systemstatus/ |
| Apple 개발자 서비스 (App Store Connect, TestFlight, 인앱 결제 API 등) | https://developer.apple.com/system-status/ |
| Cloudflare | https://www.cloudflarestatus.com/ |
| 사용자 신고 추이 (참고용) | https://downdetector.com/ |

- Apple은 **일반 사용자용과 개발자용 상태 페이지가 따로** 있다. 이번에도 일반 쪽은 2시간 안에 "해결"이었지만 개발자 쪽 결제 API는 더 오래 장애로 남았다. 앱을 운영한다면 개발자 페이지를 봐야 한다.
- 인앱 결제·영수증 검증이 끊기면 앱 서버 쪽 구매 처리도 실패하므로, 이런 날은 결제 실패 로그·재시도 처리를 점검할 만하다.

## 출처

- [9to5Mac: Apple confirms ongoing outage](https://9to5mac.com/2026/12/08/apple-confirms-ongoing-outage-affecting-apple-tv-apple-music-app-store-more/)
- [tech-ish: App Store, Apple Music and Apple TV are down](https://tech-ish.com/2026/12/09/apple-outage-app-store-music-tv-cloudflare/)
- [Daily Pioneer: Apple restores App Store and Music, in-app purchase issues persist](https://dailypioneer.com/technology/apple-restores-app-store-apple-music-after-major-outage-in-app-purchase-issues-persist)
- [Business Today: Apple App Store hit by widespread outage](https://www.businesstoday.in/technology/news/story/apple-app-store-hit-by-widespread-outage-apple-music-itunes-store-among-apps-hit-572036-2026-12-09)
- [MacRumors: Apple blames internal update for outage (2026-11-17)](https://macrumors.com/2026/11/17/apple-outage-internal-update)
