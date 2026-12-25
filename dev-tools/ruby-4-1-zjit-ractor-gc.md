# Ruby 4.1: 실서비스용 ZJIT, 메모리 16% 절감, Ractor별 GC

> 한 줄 요약: 12월 25일 나온 Ruby 4.1은 새 JIT 컴파일러 ZJIT를 실서비스에 쓸 수 있다고 선언하고, Rails 벤치마크 메모리를 16% 줄였다. Ractor마다 GC를 따로 돌려 병렬 처리도 크게 빨라졌다.

## 핵심 내용

- **ZJIT**: rubybench 49개 중 **30개에서 YJIT보다 빠르다**. 하지만 실제 앱에 가까운 16개에서는 평균 약 **3% 느려서**, 공식 권고도 둘을 재 보고 빠른 쪽을 쓰라는 것이다.
- **메모리**: railsbench에서 **96MB**로 4.0보다 16% 적다. 명령어 시퀀스를 더 촘촘히 저장하고 GC 슬롯 크기를 5종에서 12종으로 늘린 덕분이다.
- **Ractor별 GC**: 각 Ractor가 다른 Ractor를 멈추지 않고 자기 힙을 정리한다. JSON 파싱 벤치마크에서 워커 16개일 때 4.0보다 **8.6배** 빠르다(8.27초에서 0.96초). 생성 시 경고는 사라졌지만 Ractor는 **아직 실험 기능**이다.
- **양자내성암호와 Windows**: RubyGems가 기본으로 ML-DSA 키로 gem에 서명한다(OpenSSL이 지원할 때). YJIT가 Windows(MSVC 빌드)에서 돌고 공식 바이너리도 나온다.
- **호환성 주의**: `Symbol#to_s`가 **frozen 문자열**을 돌려주고 모든 `Regexp`도 frozen이다. `ObjectSpace._id2ref`는 제거됐고, `net-ftp`·`net-pop`은 더 이상 함께 배포되지 않는다.

## 왜 중요한가

- Rails 운영자에게는 **메모리 절감**이 가장 바로 와닿는 이득이다. 단, 96MB는 벤치마크 값이므로 자기 앱에서 재 봐야 한다.
- 업그레이드 전에 `sym.to_s << "..."`처럼 **결과 문자열을 직접 고치는 코드**를 찾는다. `prism`과 `tsort`는 Bundler 환경에서 Gemfile에 적어야 한다.
- 8개 이상의 워커에서는 Ractor가 `fork`보다 빨랐다. 정식 기능이 되면 프로세스를 여러 개 띄우던 Ruby의 병렬 처리 방식이 바뀔 수 있다.

## 출처

- [Ruby: Ruby 4.1.0 Released (2026-12-25)](https://www.ruby-lang.org/en/news/2026/12/25/ruby-4-1-0-released/)
- [Nithin Bekal: What's New in Ruby 4.1](https://nithinbekal.com/posts/ruby-4-1/)
