# 맥미니에서 oMLX로 Qwen MoE 모델 세팅하기

> 한 줄 요약: `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`는 총 35B 중 3B만 활성화되는 MoE 모델을 oMLX의 oQ 혼합 정밀도로 약 4.8bit 양자화하고 MTP 헤드를 붙인 MLX 체크포인트로, oMLX로 띄우면 맥미니에서 OpenAI/Anthropic 호환 로컬 서버로 쓸 수 있다.

## 모델 개요

- 모델: [mlx-community/Qwen4-35B-A3B-oQ4e-mtp](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp)
- 원본: `Qwen/Qwen4-35B-A3B` (Apache 2.0)
- 종류: 이미지+텍스트 입력을 받는 비전-언어 모델 (Image-Text-to-Text)
- 구성: 언어 모델 + n-gram 임베딩 + 비전 인코더 + MTP 헤드
- 아키텍처 특징: Gated DeltaNet + Qwen Sparse Attention(QSA), Gated Residual 스트림

### 이름 읽는 법

| 조각 | 의미 |
| --- | --- |
| `35B` | 전체 파라미터 수 (MoE 전문가 전체 합) |
| `A3B` | 토큰 하나를 처리할 때 실제로 활성화되는 파라미터 약 3B |
| `oQ4e` | oMLX의 oQ 혼합 정밀도 양자화, 4bit 기반, `e`는 개선판(oQe) |
| `mtp` | Multi-Token Prediction 헤드 포함 |

### MoE (35B / A3B)

- 전문가(expert) 여러 개 중 라우터가 토큰마다 일부만 골라 계산한다.
- 그래서 **메모리는 35B 급으로 먹지만, 속도는 3B 급 dense 모델에 가깝다.**
- 메모리 대역폭이 병목인 Apple Silicon에서 특히 유리하다. "큰 모델의 품질 + 작은 모델의 속도"를 노리는 구조.

### oQ4e 양자화

oMLX(v0.8.5)에 들어 있는 oQ 혼합 정밀도 양자화로 만든 체크포인트다.

- 레이어별 민감도를 측정해서 비트를 다르게 배정한다. 민감한 부분은 6/8bit, 나머지는 4bit.
- importance matrix(1024 샘플 x 512 토큰)로 그룹별 반올림을 정하고, 스케일/바이어스를 가중 최소제곱으로 다시 맞춘다.
- 주 포맷은 affine 4bit, group size 64 (가중치의 약 58%)
- 비전 인코더 등 일부 텐서는 BF16 그대로
- 평균 비트: 언어 백본 약 4.80 bit/weight, 전체 약 4.96 bit/weight

단순 4bit 양자화보다 조금 더 크지만 품질 손실이 적은 쪽으로 타협한 것.

### MTP (Multi-Token Prediction)

- 다음 토큰 하나만이 아니라 그 뒤 토큰들까지 미리 예측하는 작은 헤드(약 0.86B, 0.48GiB)가 붙어 있다.
- 이 헤드가 초안(draft)을 내고 본 모델이 한 번에 검증하는, **자기 자신을 draft로 쓰는 speculative decoding**에 쓰인다.
- 검증을 통과한 토큰만 채택하므로 **출력 품질은 그대로, 디코딩 속도만 빨라진다.**
- 2026-12-07에 MTP 헤드 가중치만 갱신됨 (출력은 동일, MTP 디코딩이 더 빨라짐).

## 메모리 요구량

| 로딩 방식 | 크기 |
| --- | --- |
| 기본 (n-gram 테이블까지 메모리에 올림) | 약 35.2GB (32.8GiB) |
| oMLX의 SSD N-gram Offload 사용 | 약 22.4GB (20.9GiB) |

- n-gram 테이블(약 12.8GB)을 SSD에 두고 필요한 행만 읽어오는 옵션이 oMLX에 있다. 메모리가 빠듯한 맥미니라면 이걸 켜는 게 핵심.
- 위 숫자에 KV 캐시와 런타임 버퍼가 추가로 붙는다. 컨텍스트를 길게 쓸수록 여유가 더 필요하다.
- 대략 기준: 32GB 맥미니는 SSD offload 필수, 48GB 이상이면 기본 로딩도 가능.

## oMLX란

[oMLX](https://github.com/jundot/omlx)는 Apple Silicon 전용 LLM 추론 서버다. MLX 위에서 돌고, 메뉴바 앱으로 관리한다.

- 요구사항: macOS 15+, M 시리즈 칩
- continuous batching (동시 요청 기본 8개, `--max-concurrent-requests`)
- 계층형 KV 캐시: RAM(hot) + SSD(cold). 프롬프트 prefix 캐시를 디스크에 저장해서 재시작 후에도 재사용 → 코딩 에이전트처럼 긴 시스템 프롬프트를 반복하는 용도에 좋다.
- 여러 모델 동시 서빙 (LRU 교체, 고정, 모델별 TTL, 메모리 상한)
- 관리 대시보드에서 모델 다운로드, 모델별 설정, 벤치마크, 채팅까지 가능

## 설치

메뉴바 앱(.dmg)을 [GitHub Releases](https://github.com/jundot/omlx/releases)에서 받아 Applications에 넣거나, Homebrew로 설치한다.

```bash
brew tap jundot/omlx https://github.com/jundot/omlx
brew install jundot/omlx/omlx            # Xcode 전체가 있으면 --with-custom-kernel 추가

# 업데이트
brew update && brew upgrade omlx
```

## 서버 실행

```bash
omlx start        # 백그라운드 서버 시작 (stop / restart 도 있음)

# 또는 포그라운드로 모델 폴더 지정해서 실행
omlx serve --model-dir ~/models
```

- 기본 포트 `8000`
- 관리 대시보드: http://localhost:8000/admin
- 내장 채팅: http://localhost:8000/admin/chat

## 모델 받기

- 대시보드에서 Hugging Face 모델 ID(`mlx-community/Qwen4-35B-A3B-oQ4e-mtp`)로 바로 다운로드할 수 있다.
- 직접 받는 경우 `--model-dir` 아래에 `mlx-community/Qwen4-35B-A3B-oQ4e-mtp/` 같은 2단 구조로 둬도 인식된다.
- 이 모델은 토크나이저/채팅 템플릿이 레포 안의 파이썬 코드를 쓰므로 **Trust Remote Code** 허용이 필요하다.
- 모델별 설정에서 SSD N-gram Offload, MTP 디코딩 관련 옵션을 확인한다. (메뉴 이름은 버전마다 바뀔 수 있어서 대시보드에서 직접 확인)

## 사용

OpenAI 호환 API라 기존 클라이언트에서 base URL만 바꾸면 된다.

```bash
curl http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen4-35B-A3B-oQ4e-mtp",
    "messages": [{"role": "user", "content": "안녕?"}]
  }'
```

- 모델 이름은 `GET /v1/models`로 확인
- 지원 엔드포인트: `/v1/chat/completions`, `/v1/completions`, `/v1/messages`(Anthropic 형식), `/v1/embeddings`, `/v1/rerank`, `/v1/models`
- Anthropic Messages 형식도 받으므로 Anthropic SDK 기반 도구도 base URL만 바꿔 붙일 수 있다.

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="local")
resp = client.chat.completions.create(
    model="Qwen4-35B-A3B-oQ4e-mtp",
    messages=[{"role": "user", "content": "MoE 모델이 뭔지 한 줄로 설명해줘"}],
)
print(resp.choices[0].message.content)
```

### oMLX 없이 파이썬에서 바로 쓰기 (mlx-vlm)

비전 모델이라 모델 카드는 `mlx-vlm` 예시를 준다.

```python
# pip install --upgrade mlx-vlm
from mlx_vlm import load, generate
from mlx_vlm.prompt_utils import apply_chat_template
from mlx_vlm.utils import load_config

model_id = "mlx-community/Qwen4-35B-A3B-oQ4e-mtp"
model, processor = load(model_id)
config = load_config(model_id)

image = ["http://images.cocodataset.org/val2017/000000039769.jpg"]
prompt = apply_chat_template(processor, config, "Describe this image.", num_images=1)
print(generate(model, processor, prompt, image))
```

## 정리

- MoE라 메모리는 크게, 속도는 작은 모델처럼
- oQ4e는 민감한 레이어에 비트를 더 주는 혼합 정밀도 4bit
- MTP는 출력은 그대로 두고 디코딩만 빠르게 하는 자체 speculative decoding
- 맥미니 메모리가 빠듯하면 oMLX의 SSD N-gram Offload를 켠다

## 참고

- [모델 카드: mlx-community/Qwen4-35B-A3B-oQ4e-mtp](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp)
- [oMLX GitHub](https://github.com/jundot/omlx)
