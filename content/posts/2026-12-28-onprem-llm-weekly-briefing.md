---
title: '온프레미스 LLM 주간 동향: GLM-5.4 가중치 공개와 vLLM·SGLang의 ROCm 지원 확대'
date: '2026-12-28'
updated: '2026-12-29'
updated_at: '2026-12-29T00:26:46+09:00'
category: AI
slug: 2026-12-28-onprem-llm-weekly-briefing
tags:
- 온프레미스LLM
- AI어플라이언스
- LLM
- GLM
- GLM54
- vLLM
- SGLang
- AMD
- MI300X
- ROCm
- 기업용AI
- AI인프라
- GPU
- 추론엔진
- 모델배포
excerpt: 이번 주 글로벌 기업용 온프레미스 LLM 시장에서 가장 눈여겨볼 변화는 GLM-5.4의 공개 가중치 배포, vLLM 0.36.0 출시,
  SGLang 1.0.1의 GitHub 정식 릴리스입니다. 특히 Qwen4의 ROCm 지원 확대와 SGLang의 AMD GPU 전용…
thumbnail: /assets/images/2026-12-28-llm-briefing/01-main-changes.png
source:
  drive_path: 2026-12-28/2026-12-28_온프레미스_LLM_주간브리핑_네이버블로그_완성본.md
  drive_id: 1Xh3i-cre5k2Jb4Mmvday61kkVOd08lDl
  file: 2026-12-28_온프레미스_LLM_주간브리핑_네이버블로그_완성본.md
---

- 기준일: 2026년 12월 28일
- 조사 기간: 2026년 12월 21~27일
- 비교 기준: 12월 21일 주간 브리핑
- 팩트체크 반영일: 2026년 12월 29일

이번 주 글로벌 기업용 온프레미스 LLM 시장에서 가장 눈여겨볼 변화는 GLM-5.4의 공개 가중치 배포, vLLM 0.36.0 출시, SGLang 1.0.1의 GitHub 정식 릴리스입니다. 특히 Qwen4의 ROCm 지원 확대와 SGLang의 AMD GPU 전용 이미지 분리는 기존 AMD 기반 AI 어플라이언스의 개발·운영에 영향을 줄 수 있습니다.

다만 대형 모델의 공개 가중치가 곧바로 모든 GPU에서 실행된다는 뜻은 아닙니다. 모델별 공식 지원 GPU와 추론 엔진 버전, 실제 메모리 요구량, 상용 라이선스를 별도로 살펴봐야 합니다.

## 1. 이번 주 주요 변화 한눈에 보기

| 분야 | 이번 주 주요 변화 | 발표일 | 중요도 |
| --- | --- | --- | --- |
| 신규 LLM | GLM-5.4 가중치 공개 | 12/23 | 매우 높음 |
| 추론 SW | vLLM 0.36.0 정식 릴리스 | 12/25 | 매우 높음 |
| 추론 SW | SGLang 1.0.1 GitHub 정식 릴리스 | 12/22 | 매우 높음 |
| AMD 지원 | Qwen4 ROCm 지원 확대 | 12/25 | 매우 높음 |
| AMD 지원 | Amazon Ergo MI350X·MI355X 지원 | 12/25 | 높음 |
| 인프라 보안 | NVIDIA UFM 보안 공지 | 12/22 | 높음 |
| 신규 GPU | 주요 신규 출시 미확인 | — | 변화 없음 |
| 기업 도입 | 주요 신규 구축 실적 미확인 | — | 변화 없음 |
| 가격·패키징 | 주요 OEM 공식 가격 변경 미확인 | — | 변화 없음 |

![이번 주 주요 변화](/assets/images/2026-12-28-llm-briefing/01-main-changes.png)

*발표일은 공식 발표 또는 GitHub 릴리스 표기 기준이며, SGLang의 패키지 업로드일과 GitHub 발표일은 구분했습니다.*

## 2. 신규 LLM: GLM-5.4 — 754B급 오픈웨이트 모델

Z.ai는 11월 23일 GLM-5.4를 처음 소개했고, 12월 23일 Hugging Face에 가중치를 공개했습니다. 최초 모델 소개일과 다운로드 가능한 가중치 공개일은 서로 다릅니다. 이번 주의 핵심 변화는 자체 인프라에 배포할 수 있는 공개 가중치가 제공됐다는 점입니다.

| 항목 | 내용 |
| --- | --- |
| 전체 파라미터 | 약 754B (비전 인코더 및 MTP 포함) |
| 활성 파라미터 | 약 32B/토큰 (vLLM 배포 가이드 추정) |
| 최대 컨텍스트 | 1,048,576 토큰(약 100만) |
| 최대 출력 | 131,072 토큰(128K) |
| 아키텍처 | Loop Transformer + MoE |
| 가중치 정밀도 | MXFP8·블록 FP8·BF16 |
| 입력 | 텍스트·이미지·영상 (구현별 지원 범위 확인) |
| 활용 | 코딩·추론·Agent |
| 배포 엔진 | vLLM·SGLang·TokenSpeed·Transformers |
| 라이선스 | Z.ai 자체 GLM-5.4 License |

![GLM-5.4 모델 사양](/assets/images/2026-12-28-llm-briefing/02-glm-model-specs.png)

*출처: [Z.ai 모델 카드](https://huggingface.co/zai-org/GLM-5.4), [개발자 문서](https://docs.z.ai/guides/llm/glm-5.4), [vLLM 배포 가이드](https://recipes.vllm.ai/zai-org/GLM-5.4). 활성 파라미터는 공식 총 파라미터와 달리 배포 가이드의 근사치입니다.*

### Loop Transformer의 의미

GLM-5.4의 디코더는 물리적으로 78개 레이어(초기 26개, 공유 코어 28개, 후반 24개)로 구성됩니다. 공유 코어를 동일 가중치로 두 번 실행하기 때문에 토큰당 실행 깊이는 106개 레이어가 됩니다.

![GLM-5.4 Loop Transformer 개념도](/assets/images/2026-12-28-llm-briefing/03-loop-transformer.png)

*출처: [SGLang의 GLM-5.4 Day-0 지원 기술 설명](https://www.sglang.io/blog/glm-5.4-day0-support). 공유 가중치 재사용과 별도 연산 상태를 개념적으로 나타낸 그림입니다.*

가중치 수를 늘리지 않으면서 연산 깊이를 확대할 수 있지만, 추가 연산 및 KV cache 관리에 따른 지연시간·비용을 검증해야 합니다. Z.ai가 제시한 2T~3T급 모델에 준하는 능력은 개발사 주장으로, 독립 벤치마크 결과와 구분해야 합니다.

### 상용 라이선스에서 달라진 점

GLM-5.4는 가중치를 공개했지만 범용 오픈소스 라이선스가 아닌 자체 라이선스를 적용합니다. 현재 공개 라이선스에는 MaaS(모델 서비스) 사업을 운영하는 라이선스 사용자 또는 계열사의 연속 12개월 합산 매출이 10억 달러(USD 1B)를 초과하면, 상용 사용 전 Z.ai의 보안 심사를 받아야 한다는 조건이 명시되어 있습니다.

Hugging Face 커밋 이력에는 12월 23일 11:21 최초 등록 후 15:32 라이선스 갱신 기록이 있습니다. 초기 기준 100억 달러에서 10억 달러로 강화됐다는 공개 보도가 있으며, 현재 적용 기준은 최신 라이선스 전문에서 확인해야 합니다. 단순 제품 내 특정 기능에 모델을 넣거나 다른 사업자의 호스팅 모델 요청을 중계하는 형태는 MaaS 정의에서 제외되는 경우가 있으므로 사업 모델별 적용 여부를 검토해야 합니다.

**제품·사업 시사점:** 상용 어플라이언스 탑재, 모델 가중치 재배포, 고객 대상 추론 서비스의 권리·의무를 각각 검토하고, 배포 당시 라이선스 전문과 체크섬·리비전을 함께 보관하는 것이 좋습니다. 이 설명은 법률 의견이 아니라 제품 컴플라이언스 검토 항목입니다.

공식·참고 자료:
- [GLM-5.4 최초 소개](https://z.ai/blog/glm-5.4)
- [GLM-5.4 가중치 및 모델 카드](https://huggingface.co/zai-org/GLM-5.4)
- [최신 라이선스](https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE)
- [라이선스 변경 이력](https://huggingface.co/zai-org/GLM-5.4/commits/main)
- [초기 라이선스 변경 관련 보도](https://tokenstead.ai/guides/glm-54-open-weights)

## 3. 추론·배포 소프트웨어

### vLLM 0.36.0 정식 출시

12월 25일 공개된 vLLM 0.36.0은 1,055개 커밋과 427명의 기여자가 참여한 릴리스입니다. 직전 정식 버전 0.35.0은 12월 8일 공개됐습니다. 그렇기 때문에 아래 비교는 지난주 출시 대비가 아니라 직전 정식 버전 대비입니다.

![vLLM 직전 정식 버전과 이번 버전 비교](/assets/images/2026-12-28-llm-briefing/04-vllm-version-compare.png)

*출처: vLLM GitHub Releases. CUDA 13.2·ROCm 10.1로의 기본 환경 전환은 0.35.0에서 이미 시작됐습니다.*

| 항목 | 이번 버전의 주요 변화 |
| --- | --- |
| AMD 실행 환경 | ROCm 10.1 유지, PyTorch 2.14로 갱신 |
| NVIDIA 실행 환경 | CUDA 13.2 기반 유지 |
| Qwen4 | CUDA·ROCm·XPU 지원 확대 및 AMD 최적화 |
| Amazon Ergo | AMD MI350X·MI355X 지원 |
| Inkling 2 Small | ROCm 지원 |
| MoE LoRA | Data Parallel 지원 |
| 멀티모달 | Gemma 4 비전 처리 최적화 |
| 음성 AI | Cohere Transcribe 2.0 지원 |
| 임베딩 | SigLIP2 NaFlex 지원 |

![vLLM 0.36.0 주요 변화](/assets/images/2026-12-28-llm-briefing/05-vllm-changes.png)

*출처: [vLLM 0.36.0 릴리스 노트](https://github.com/vllm-project/vllm/releases/tag/v0.36.0).*

Qwen4의 AMD 최적화와 Amazon Ergo의 MI350X·MI355X 지원이 정식 릴리스에 반영되었습니다. Amazon Ergo가 MI300X에서도 공식 지원된다고 해석할 수는 없습니다.

MI300X의 일반 추론 엔진 호환성 검증을 위한 공식 이미지:

```bash
docker pull vllm/vllm-openai-rocm:v0.36.0
```

중요한 구분: GLM-5.4는 이 정식 vLLM 0.36.0 이미지에서 지원이 확인된 모델이 아닙니다. GLM-5.4 공식 vLLM 배포 가이드는 전용 프리뷰 이미지 또는 0.37.0 이상 개발 빌드를 요구하며, AMD의 검증 대상은 MI350X·MI355X입니다. MI300X 실행 가능성은 별도의 실험 과제입니다.

공식 자료:
- [vLLM 0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)
- [vLLM 0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)
- [GLM-5.4 전용 vLLM 배포 가이드](https://recipes.vllm.ai/zai-org/GLM-5.4)

### SGLang 1.0.1 — AMD 전용 이미지와 성능 개선

SGLang 1.0.1의 GitHub 릴리스 날짜는 12월 22일(UTC)입니다. PyPI의 1.0.1 배포 파일에는 12월 19일 업로드 날짜가 표시됩니다. 패키지 업로드일과 GitHub 정식 릴리스 발표일은 구분해야 합니다. 직전 GitHub 정식 버전 1.0.0은 12월 4일 공개됐습니다.

이번 릴리스는 GPU 플랫폼별 Docker 저장소를 명확히 분리하고 Nightly Build와 정식 릴리스 저장소를 구분했습니다. NVIDIA의 기본 환경은 CUDA 13.4와 PyTorch 2.15 조합입니다.

| 플랫폼 | 신규 이미지 |
| --- | --- |
| NVIDIA (CUDA 13.4) | lmsysorg/sglang:v1.0.1 |
| AMD MI30x | lmsysorg/sglang-rocm:v1.0.1-rocm10-mi30x |
| AMD MI35x | lmsysorg/sglang-rocm:v1.0.1-rocm10-mi35x |
| Intel GPU | lmsysorg/sglang-xpu:v1.0.1 |
| Intel CPU | lmsysorg/sglang-cpu:v1.0.1-xeon |
| Arm CPU | lmsysorg/sglang-cpu:v1.0.1-arm64 |

![SGLang 플랫폼별 배포 이미지](/assets/images/2026-12-28-llm-briefing/06-sglang-deploy-images.png)

*출처: [SGLang 1.0.1 릴리스 노트](https://github.com/sgl-project/sglang/releases/tag/v1.0.1).*

개발팀의 성능 개선 사례:

| 모델·GPU | 작업 조건 | 보고된 개선 |
| --- | --- | --- |
| DeepSeek-V4.1-Flash · MI355X | 128K 입력 Prefill | 약 2배 |
| Muse Spark Open · 8×H200 | 다중 턴 에이전트 처리량 | 1.8~2.2배 |
| Qwen3.6-27B · B300 | NVFP4 온라인 양자화 Decode | 1.8배 |
| GLM-5.3 · 8×B200 | 8K 입력·1K 출력, 동시 64 (두 테스트) | +10.8~19.4% |

![SGLang 개발팀 발표 성능 개선 사례 및 범위](/assets/images/2026-12-28-llm-briefing/07-sglang-performance.png)

*기존 성능을 1배로 환산했습니다. 범위가 있는 두 항목은 상·하한을 함께 표시했습니다. 각 모델·GPU·정밀도·워크로드가 서로 다르므로 이 결과를 MI300X에 그대로 적용하거나 항목 간 우열로 해석하면 안 됩니다. 출처: [SGLang 1.0.1 릴리스 노트](https://github.com/sgl-project/sglang/releases/tag/v1.0.1).*

MI300X 계열 전용 이미지를 사용하면 배포 표준화와 버전 관리가 쉬워집니다. 기존 운영 컨테이너는 유지하고 호스트 드라이버, GPU 커널, 모델 호환성, 장시간 안정성을 별도로 검증합니다.

```bash
docker pull lmsysorg/sglang-rocm:v1.0.1-rocm10-mi30x
```

GLM-5.4 Day-0 지원은 12월 23일 별도의 프리뷰 빌드 및 공식 배포 레시피로 발표됐습니다. 따라서 일반 SGLang 1.0.1 MI30x 이미지가 GLM-5.4까지 지원한다고 가정해서는 안 됩니다.

공식 자료:
- [SGLang 1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)
- [SGLang 1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)
- [SGLang 1.0.1 PyPI 파일](https://pypi.org/project/sglang/1.0.1/)
- [GLM-5.4 Day-0 발표](https://www.sglang.io/blog/glm-5.4-day0-support)
- [GLM-5.4 배포 가이드](https://docs.sglang.io/cookbook/autoregressive/GLM/GLM-5.4)

### vLLM과 SGLang 비교

| 항목 | vLLM | SGLang |
| --- | --- | --- |
| 직전 정식 릴리스 | 0.35.0 (12/8) | 1.0.0 (12/4, GitHub) |
| 이번 정식 릴리스 | 0.36.0 (12/25) | 1.0.1 (12/22, GitHub UTC) |
| NVIDIA 환경 | CUDA 13.2 | CUDA 13.4 · PyTorch 2.15 |
| AMD 환경 | ROCm 10.1 · PyTorch 2.14 | ROCm 10 계열 이미지 |
| Qwen4 지원 | 확대·AMD 최적화 | 신규 모델 지원 |
| MI300X 이미지 | ROCm 공통 | MI30x 별도 |
| GLM-5.4 | 별도 프리뷰 빌드·지원 GPU 확인 | 별도 Day-0 빌드·지원 GPU 확인 |
| 검증 우선순위 | 매우 높음 | 매우 높음 |

![추론 엔진 비교](/assets/images/2026-12-28-llm-briefing/08-inference-engine-compare.png)

*출처: 각 프로젝트 공식 릴리스 노트와 GLM-5.4 배포 가이드. PyTorch 요구 사항은 플랫폼별로 다를 수 있습니다.*

## 4. GPU 및 AI 인프라 보안: NVIDIA UFM Enterprise

12월 22일 NVIDIA는 InfiniBand 플랫폼용 Unified Fabric Manager(UFM) Enterprise 보안 업데이트를 발표했습니다. SHARP_AM 구성요소에 영향을 주는 두 취약점이 포함됐습니다.

| 항목 | CVE-2026-47607 | CVE-2026-47608 |
| --- | --- | --- |
| CVSS v3.1 | 9.0 | 8.0 |
| 위험도 | Critical | High |
| 영향 | 코드 실행 | 데이터 변조 및 코드 실행 |
| 대상 | UFM Enterprise | UFM Enterprise |

![NVIDIA UFM Enterprise 보안 공지](/assets/images/2026-12-28-llm-briefing/09-ufm-vulnerability.png)

*출처: [NVIDIA Security Bulletin 5864](https://github.com/NVIDIA/product-security/blob/main/2026/5864/5864.md).*

두 CVE에 대해 공지된 업데이트 버전은 다음과 같습니다.

| 제품·지원 계열 | 영향 버전 | 업데이트 버전 |
| --- | --- | --- |
| UFM Enterprise GA | 6.25.0 이하 | 6.25.1 |
| UFM Enterprise Appliance GA | 1.16.0 이하 | 1.16.1 |
| UFM XDR Appliance GA | 2.5.0 이하 | 2.5.1 |
| UFM Enterprise LTS 2025 | 6.23.29 이하 | 6.23.30 |
| UFM Enterprise Appliance LTS 2025 | 1.14.29 이하 | 1.14.30 |
| UFM XDR Appliance LTS 2025 | 2.3.29 이하 | 2.3.30 |
| LTS 2023·2024 | SHARP를 명시적으로 활성화한 버전 | 해당 LTS 패치 없음; 적용 가능한 LTS 2025로 전환 검토 |

![NVIDIA UFM 패치 버전](/assets/images/2026-12-28-llm-briefing/09b-ufm-patched-version.png)

*출처: NVIDIA Security Bulletin 5864의 Security Updates 표. 실제 적용 전 제품·지원 계열과 구성 조건을 대조해야 합니다.*

폐쇄망 AI 시스템도 내부 연산 노드와 네트워크 관리 제품의 공격 표면을 관리해야 합니다. AMD 기반 시스템이라도 NVIDIA UFM을 함께 사용하면 점검 대상일 수 있습니다. 제품화 단계에서 SBOM, CVE 관리, 격리 환경의 패치 배포 및 적용 검증, 롤백 체계를 준비하는 것이 중요합니다.

공식 자료: [NVIDIA 보안 공지 원문](https://github.com/NVIDIA/product-security/blob/main/2026/5864/5864.md)

## 5. MI300X 8GPU의 모델 수용 가능성

AMD MI300X 192GB 8장 구성의 명목상 총 HBM은 1,536GB입니다. 모델 파라미터와 정밀도에 따른 단순 가중치 용량을 비교해 보겠습니다. 비교 모델의 아래 숫자는 이론적 파라미터 계산이며, 실제 체크포인트 크기나 구동 실측값이 아닙니다.

| 모델 | 이론상 가중치 | 총 1,536GB 기준 잔여 |
| --- | ---: | ---: |
| Mistral 5 Nano · FP8 | 95GB | 1,441GB |
| Hydra 1 Flash · FP8 | 321GB | 1,215GB |
| Mistral 5 Flash · FP8 | 422GB | 1,114GB |
| GLM-5.4 · FP8 | 754GB | 782GB |
| GLM-5.4 · BF16 | 1,508GB | 28GB |

![MI300X 8GPU 모델별 이론적 가중치 용량 및 잔여 HBM](/assets/images/2026-12-28-llm-briefing/10-mi300x-hbm-capacity.png)

*이론값: 파라미터 수에 따른 정밀도별 단순 계산. 양자화 스케일, 파일·런타임 오버헤드, KV Cache, GPU별 불균형 등을 별도로 고려해야 합니다.*

### 실제 체크포인트는 얼마나 큰가?

GLM-5.4는 공식 저장소에 세 가지 정밀도 구성을 제공합니다. 아래는 공식 Hugging Face 저장소에 표시된 반올림 파일 크기와 8GPU·95% 설정(1,459.2GB)에서 단순 차감한 계획용 잔여 용량입니다. 디스크 다운로드 용량과 실제 GPU에 올라가는 메모리는 동일하지 않습니다.

| 공식 체크포인트 | 저장소 표시 크기(약) | 8GPU·95% 단순 잔여(약) |
| --- | ---: | ---: |
| MXFP8 (GLM-5.4) | 780GB | 679.2GB |
| 블록 FP8 (GLM-5.4-FP8) | 757GB | 702.2GB |
| BF16 (GLM-5.4-BF16) | 1,508GB | -48.8GB |

![공식 체크포인트 크기와 8GPU 명목 여유 비교](/assets/images/2026-12-28-llm-briefing/10b-glm-checkpoint.png)

*출처: [MXFP8 저장소](https://huggingface.co/zai-org/GLM-5.4/tree/main), [FP8 저장소](https://huggingface.co/zai-org/GLM-5.4-FP8/tree/main), [BF16 저장소](https://huggingface.co/zai-org/GLM-5.4-BF16/tree/main). BF16 공식 목록은 1.51TB로 표시하며, 상세 가중치 용량 1,507.99GB를 반올림했습니다.*

공식 SGLang 가이드에 따르면 8×H200의 특정 FP8 구성에서 GPU HBM 내 활성 컨텍스트는 약 256K~320K 수준입니다. 100만 토큰의 최대 컨텍스트 사양과 실제 GPU에서 동시에 수용 가능한 컨텍스트 길이는 다른 개념입니다. 호스트 캐시 활용이나 더 큰 HBM, 멀티 노드 등 별도 구성이 필요할 수 있습니다. 이 수치는 H200의 검증된 특정 조건이고, MI300X의 실측 결과가 아닙니다.

더욱 중요하게도, GLM-5.4 공식 vLLM ROCm 레시피는 MI350X·MI355X를 대상으로 합니다. MI300X에서 FP8 가중치가 이론상 수용되더라도, 직접 실행 가능한지와 안정적인 서비스 운영이 가능한지는 확인되지 않았습니다.

[공식 SGLang GLM-5.4 배포 가이드](https://docs.sglang.io/cookbook/autoregressive/GLM/GLM-5.4) · [공식 vLLM GLM-5.4 레시피](https://recipes.vllm.ai/zai-org/GLM-5.4)

### GLM-5.4 구동 가능성 계산

기준: GPU당 HBM 192GB, FP8 가중치 754GB(이론값), GPU Memory Utilization 95%.

- 가용 HBM = GPU 수 × 192GB × 사용률
- 이론상 가중치 = 754 × 파라미터당 바이트 수(GB): BF16 1,508GB, FP8 754GB, 가상 INT4 377GB
- 이론상 잔여 HBM = 가용 HBM − 이론상 가중치

![GLM-5.4 계산기 기본 조건: 8GPU·FP8·95%](/assets/images/2026-12-28-llm-briefing/11-glm-calculator.png)

*기본 조건의 이론상 잔여 HBM은 705.2GB입니다. 실제 FP8 파일 크기 757GB를 단순 반영하면 702.2GB이며, 추가 런타임 소요분은 별도입니다.*

| GPU 수 | 사용률 | 가용 HBM | BF16 잔여 | FP8 잔여 | INT4 잔여 |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | 70% | 134.4 | -1,373.6 | -619.6 | -242.6 |
| 1 | 95% | 182.4 | -1,325.6 | -571.6 | -194.6 |
| 1 | 100% | 192.0 | -1,316.0 | -562.0 | -185.0 |
| 2 | 70% | 268.8 | -1,239.2 | -485.2 | -108.2 |
| 2 | 95% | 364.8 | -1,143.2 | -389.2 | -12.2 |
| 2 | 100% | 384.0 | -1,124.0 | -370.0 | 7.0 |
| 4 | 70% | 537.6 | -970.4 | -216.4 | 160.6 |
| 4 | 95% | 729.6 | -778.4 | -24.4 | 352.6 |
| 4 | 100% | 768.0 | -740.0 | 14.0 | 391.0 |
| 8 | 70% | 1,075.2 | -432.8 | 321.2 | 698.2 |
| 8 | 95% | 1,459.2 | -48.8 | 705.2 | 1,082.2 |
| 8 | 100% | 1,536.0 | 28.0 | 782.0 | 1,159.0 |
| 16 | 70% | 2,150.4 | 642.4 | 1,396.4 | 1,773.4 |
| 16 | 95% | 2,918.4 | 1,410.4 | 2,164.4 | 2,541.4 |
| 16 | 100% | 3,072.0 | 1,564.0 | 2,318.0 | 2,695.0 |

![GLM-5.4 조건별 이론상 잔여 HBM (GB)](/assets/images/2026-12-28-llm-briefing/12-glm-calculator-conditions.png)

*단위 GB. 음수는 가정상 가중치 수용 공간 부족을 뜻합니다. 사용률 70%·95%·100%의 대표 조건이며, 100%는 산술 비교를 위한 값일 뿐 운영 권장값이 아닙니다. INT4는 가상의 0.5바이트 계산으로, 공식 체크포인트 또는 MI300X 지원을 의미하지 않습니다.*

**판단:** 8GPU·95% 설정의 BF16은 가중치만으로 가용량을 초과합니다. FP8 계열은 메모리 관점에서 검토할 가치가 있으나 MI300X 호환성과 KV cache, 추론 처리량, 장애 상황을 실측하기 전에는 제품 지원 여부를 확정할 수 없습니다. 위 계산은 명목상 GB 기준으로 통일한 기획용 계산이며, 실제 GPU 도구의 GiB 표시와 혼용하지 않아야 합니다.

## 6. 가격·기업 도입·하드웨어 시장

이번 조사 범위에서는 사업 전략을 바꿀 만한 주요 신규 GPU 발표, 주요 OEM 공식 공급 가격 변경, 검증 가능한 신규 기업 구축 사례가 확인되지 않았습니다. ‘변화 없음’은 해당 조사 범위에서 주요 변화가 발견되지 않았다는 의미이며, 시장 전체에 변화가 없다는 뜻은 아닙니다.

| 조사 대상 | 지난주 대비 |
| --- | --- |
| NVIDIA 신규 학습·추론 GPU | 변화 없음 |
| AMD Instinct 신규 GPU | 변화 없음 |
| AMD Helios·Helion 공급가격 | 미확인 |
| NVIDIA Vera Rubin 온프레미스 가격 | 미확인 |
| Dell AI Factory 신규 구성 | 주요 변화 없음 |
| HPE Private Cloud AI | 주요 변화 없음 |
| Lenovo·Supermicro 공식 가격 | 변화 없음 |
| 신규 기업 온프레미스 운영 사례 | 검증 가능한 주요 사례 미확인 |
| Mistral 5 API 가격 | 신규 변경 미확인 |

![가격·기업 도입·하드웨어 시장](/assets/images/2026-12-28-llm-briefing/13-market-trends.png)

*GLM-5.4 가중치 공개는 모델 공급 방식의 변화이며, GPU 가격 또는 API 가격 인하를 의미하지 않습니다.*

공식 추적 자료:
- [AMD Newsroom](https://newsroom.amd.com/)
- [NVIDIA Newsroom](https://nvidianews.nvidia.com/)
- [HPE Newsroom](https://www.hpe.com/us/en/newsroom.html)

## 7. 이번 주 제품 개발 우선순위 및 권장 벤치마크

온프레미스 AI 어플라이언스의 관점에서 신규 하드웨어 구입보다 우선 기존 GPU에서 추론 엔진의 안정성, 성능 및 모델 호환성을 검증하는 것이 합리적입니다. 아래는 확인된 우선순위 6개를 보존한 후 이번 팩트체크에서 확인한 사항을 별도 추가한 실무 검증 계획입니다.

| 검증 과제 | 우선순위 | 검증 목표 |
| --- | --- | --- |
| vLLM 0.36.0 ROCm 10.1 구동 검증 | 최우선 | MI300X 환경에서 정식 이미지 일반 모델 구동 |
| SGLang 1.0.1 MI30x 이미지 구동 검증 | 최우선 | 플랫폼별 이미지와 장시간 안정성 확인 |
| Qwen4-35B-A3B MI300X 성능 측정 | 최우선 | 기존 모델 대비 처리량·지연·품질 측정 |
| GLM-5.4 FP8 계열 구동 검증 | 높음 | 지원 GPU·프리뷰 엔진으로 우선 확인; MI300X 별도 실험 |
| GLM-5.4 상용·재배포 라이선스 검토 | 높음 | 개정 라이선스 보관 및 제품 형태별 적용 검토 |
| ROCm 7.2와 10.x 운영 환경 비교 | 높음 | 드라이버·커널·통신 및 운영 안정성 |
| 추가: UFM 보안 업데이트 검증 | 적용 환경 우선 | 적용 제품 및 패치 버전 확인, 롤백 계획 |
| 추가: GLM-5.4 실제 메모리·긴 컨텍스트 검증 | 높음 | 정밀도별 체크포인트 크기, KV cache 및 지원 GPU 확인 |

![제품 개발 우선순위](/assets/images/2026-12-28-llm-briefing/14-development-priorities.png)

*기존 보고서에서 확인된 6개 과제에 공식 자료 기반의 추가 검증 2개를 별도 표시했습니다.*

### 권장 벤치마크 구성 (보완 분석)

| 구분 | 권장 비교 조건 |
| --- | --- |
| 하드웨어 | MI300X 192GB × 8; GLM-5.4는 공식 지원 GPU에서 별도 기준 측정 |
| 추론 엔진 | vLLM 0.35.0·0.36.0, SGLang 1.0.1; GLM-5.4 전용 프리뷰 |
| 기준 모델 | Qwen3.5-27B, Qwen4-35B-A3B; GLM-5.4 FP8 계열은 별도 지원 확인 |
| 입력·출력 | 1K/1K, 8K/1K, 32K 이상 긴 입력; 실제 업무 요청도 혼합 |
| 동시 요청 | 1·16·64·128·256 등 단계적으로 증가 |
| 측정 항목 | TTFT, TPOT, P50/P95 지연시간, 전체·사용자당 토큰 처리량 |
| 메모리·안정성 | 모델 로딩, GPU별 HBM/KV Cache, OOM, 오류율, 장시간 부하 |
| 평가 원칙 | 동일 모델·정밀도·워크로드 비교, 성공률/출력 품질 병기 |

![권장 벤치마크 비교 조건](/assets/images/2026-12-28-llm-briefing/15-recommended-benchmarks.png)

*본 표는 실무 검증 설계 제안으로 실제 성능 측정 결과가 아닙니다. 미지원 조합은 실행하지 않고 별도 기록하며, 기존 운영 컨테이너와 분리된 테스트 환경에서 진행합니다.*

## 8. 2026년 연말 사업 전략 판단 (보완 분석)

이번 주 공개 자료를 종합하면, 제품 전략의 중심은 다음 세 축에 두는 것이 좋습니다.

1. **기존 MI300X 플랫폼의 수명 연장과 소프트웨어 표준화:** 신규 GPU 도입 전에 ROCm 기반 정식 이미지와 배포 자동화를 검증하고, 모델별로 실제 성능·품질·운영비용을 비교합니다.
2. **대형 Agent 모델의 제품군 분리:** 754B급 GLM-5.4는 가중치가 수용될 가능성과 공식 실행 지원을 구분합니다. 기존 중형 모델 서비스와 고용량 전문형 모델을 서로 다른 제품 옵션으로 검토합니다.
3. **엔터프라이즈 적합성:** 안정성, 보안 공지 대응, SBOM·라이선스 보존, 오프라인 패치 및 롤백 등 운영 기능을 하드웨어 성능과 동등한 제품 경쟁력으로 관리합니다.

**이번 주 결론:** GLM-5.4 공개 가중치는 새로운 제품 기회이고, vLLM·SGLang 정식 릴리스는 기존 AMD GPU 활용도를 높일 수 있는 기반입니다. 다만 아직 미검증된 GLM-5.4·MI300X 조합을 제품 기능으로 확정하기보다는 공식 지원 환경의 기준 성능과 실제 MI300X 실험 결과를 확보한 뒤 사업 판단을 내리는 것이 적절합니다.
