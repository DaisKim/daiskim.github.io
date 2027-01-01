---
title: 온프레미스 LLM 주간 브리핑 (2026.12.14) — vLLM 0.35.0과 기업용 파인튜닝 확대
date: '2026-12-14'
updated: '2027-01-01'
updated_at: '2027-01-01T10:19:47+09:00'
category: AI
slug: 2026-12-14-onprem-llm-weekly-briefing
tags:
- 온프레미스LLM
- vLLM
- SGLang
- MI300X
- ROCm
- 파인튜닝
- Palantir
- PrivateAI
- AI어플라이언스
- 기업용AI
excerpt: 이번 주 가장 중요한 변화는 vLLM 0.35.0 정식 출시와 AMD GPU의 신규 모델 지원 확대입니다. 또한 Palantir가
  기업 내부 데이터를 활용한 오픈웨이트 LLM 파인튜닝 기능을 확대했습니다.
thumbnail: /assets/images/2026-12-14-llm-briefing/01-main-changes.png
source:
  drive_path: 2026-12-14/2026-12-14_온프레미스_LLM_주간브리핑_네이버블로그_완성본.md
  drive_id: 1trfaOTZP0vtELBVzdVkO10WbM1wZ3eTi
  file: 2026-12-14_온프레미스_LLM_주간브리핑_네이버블로그_완성본.md
---

2026년 12월 3주차 | 조사 기간: 12월 7~13일 | 브리핑 기준일: 12월 14일 | 비교 기준: 12월 7일 브리핑

이번 주 가장 중요한 변화는 **vLLM 0.35.0 정식 출시와 AMD GPU의 신규 모델 지원 확대**입니다. 또한 Palantir가 기업 내부 데이터를 활용한 오픈웨이트 LLM 파인튜닝 기능을 확대했습니다.

지난주에는 신규 모델과 하드웨어 발표가 집중됐지만, 이번 주에는 모델 배포 및 기업용 운영 소프트웨어의 발전이 상대적으로 중요합니다.

## 1. 주요 변화 요약

| 분야 | 지난주 대비 변화 | 중요도 |
|--------|--------|--------|
| 추론 SW | vLLM 0.35.0 정식 출시 | 매우 높음 |
| AMD GPU 지원 | Kimi K3.1 Pro·Tencent HY4 지원 확대 | 매우 높음 |
| 기업용 AI 플랫폼 | Palantir Model Studio 파인튜닝 기능 확대 | 높음 |
| 모델 패키징 | Amazon Ergo·GLM-5.4의 Palantir AIP 연동 | 중간 |
| 신규 오픈웨이트 LLM | 검증된 주요 신규 출시 부족 | 변화 없음 |
| 신규 학습·추론 GPU | 주요 신규 칩 출시 확인 안 됨 | 변화 없음 |
| 어플라이언스 가격 | 주요 OEM 공식 정가 변경 확인 안 됨 | 변화 없음 |

![이번 주 주요 변화](/assets/images/2026-12-14-llm-briefing/01-main-changes.png)

## 2. 추론·배포 소프트웨어

### ① vLLM 0.35.0 정식 출시

(12월 8일 정식 출시) 이번 주 최우선 기술 검증 대상

![vLLM 0.35.0 릴리스 카드](/assets/images/2026-12-14-llm-briefing/02-vllm-release.png)

공식 릴리스 노트 기준: 0.34.0 → 0.35.0, 커밋 1,709건, 기여자 571명(신규 193명). 공식 Docker 이미지의 기본 Python은 3.12에서 3.14로, CUDA 기본 빌드는 13.2.1로, ROCm 이미지와 휠은 10.1로 변경됐습니다. 기존 확장 모듈과 컨테이너 호환성을 확인해야 합니다.

**무엇이 바뀌었나?**

vLLM 0.35.0에는 571명의 개발자가 참여했으며 신규 모델 지원, GPU별 최적화 및 분산 추론 기능이 확대됐습니다. 공식 ROCm 이미지는 `vllm/vllm-openai-rocm:v0.35.0`입니다. Python 3.14 전환으로 기존 3.12용 확장 패키지를 그대로 재사용하기 어려울 수 있으며, ROCm 10.1 휠은 Python 3.14만 지원합니다. 

| 지원 모델 | 주요 변경 사항 |
|--------|--------|
| Kimi K3.1 Pro | NVIDIA Blackwell·AMD MI355X 지원 |
| Tencent HY4 / HY4 Flash | 멀티모달 및 MI355X 지원 |
| Thinking Machines Inkling 2 Small | 594B-A17B, 1M 컨텍스트 |
| Thinking Machines Inkling 2 Mini | 여러 NVIDIA GPU 세대 지원 |
| NVIDIA Nemotron Shortcut | 텍스트·비전·MTP 지원 |
| Nemotron Labs Diffusion | 3B·8B 모델 지원 |
| Liquid AI LFM3-Omni | 모델 지원 추가 |
| MiniCPM5 | 15B-A2.5B 모델 지원 |
| IBM Granite Docling | 문서 처리 모델 지원 |
| DeepSeek-V4.1 | NVIDIA A100·H100 지원 확대 |

![vLLM 0.35.0 신규 모델 지원](/assets/images/2026-12-14-llm-briefing/03-vllm-supported-models.png)

**왜 중요한가?**

추론 엔진의 신규 모델 지원 범위가 확대되면서 고객 요구에 따라 다양한 모델을 하나의 어플라이언스 플랫폼에서 제공할 가능성이 커졌습니다.

특히 Kimi K3.1 Pro의 Prefill/Decode 분리 및 AMD MI355X 최적화는 AMD 기반 대규모 추론 시스템의 경쟁력 측면에서 중요합니다.

**제품·사업 시사점**

현재 MI300X 기반 제품에는 다음 사항을 우선 검증하는 것이 적절합니다.

- vLLM 0.35.0 ROCm 컨테이너 호환성
- 기존 Docker Compose 실행 옵션 호환성
- Prefill/Decode 분리 운영 가능 여부
- 신규 모델의 Tool Calling 및 Reasoning Parser
- 기존 262K 컨텍스트 설정에서의 KV Cache 안정성

**주의:** MI355X 지원이 MI300X에서의 동일한 성능이나 호환성을 보장하지는 않습니다.

공식 자료: [vLLM 0.35.0 릴리스 노트](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)

### ② vLLM과 SGLang 제품 적용 전략

지난주 SGLang 1.0 출시 이후 이번 주에는 vLLM이 0.35.0으로 업데이트됐습니다.

| 비교 항목 | vLLM | SGLang |
|--------|--------|--------|
| 확인된 버전 | 0.35.0 | 1.0.0 |
| 출시일 | 12월 8일 | 12월 4일 |
| 이번 주 변화 | 신규 정식 출시 | 추가 정식 출시 미확인 |
| 주요 검증 대상 | 신규 모델·분산 추론 | 운영 안정성·설정 호환성 |
| AMD 검증 대상 | MI300X·MI355X | ROCm 이미지 호환성 |
| 제품 적용 방향 | 기존 엔진 업그레이드 검증 | 대체 엔진 검증 |

![vLLM · SGLang 비교](/assets/images/2026-12-14-llm-briefing/04-inference-engine-compare.png)

**사업 시사점:** 특정 추론 엔진 하나로 제품을 표준화하기보다 모델과 GPU에 따라 최적 엔진을 선택할 수 있도록 설계하는 것이 유리합니다.

공식 자료: [vLLM 0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) · [SGLang 1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) (GitHub 릴리스 날짜 기준)

---

## 3. 기업용 AI 플랫폼 및 패키징

### ③ Palantir — 기업용 LLM 파인튜닝 기능 확대

12월 8일 공식 발표

**무엇이 바뀌었나?**

Palantir Technologies가 Model Studio에서 오픈웨이트 LLM을 기업별 업무, 전문 용어, 응답 방식에 맞춰 파인튜닝할 수 있는 기능을 전체 등록 환경으로 확대했습니다.

지원되는 학습 트레이너가 설치된 환경에서 다음 작업을 관리합니다.

- GPU 학습 자원 관리
- 분산 학습
- 체크포인트 관리
- 학습 모델 배포
- 데이터 보안 및 계보 관리

학습은 Foundry 환경 내부에서 수행되도록 설계됐습니다. 

**왜 중요한가?**

기업용 AI 플랫폼의 경쟁 범위가 사전 학습 모델의 배포에서 고객별 모델 학습 및 운영까지 확대되고 있기 때문입니다.

**제품·사업 시사점**

온프레미스 LLM 어플라이언스에 파인튜닝 기능을 별도 유료 소프트웨어 패키지로 구성하는 방안을 검토할 가치가 있습니다.

### 기업용 모델 학습·배포 패키지 제안

![기업형 학습·배포 워크플로](/assets/images/2026-12-14-llm-briefing/05-finetuning-package.png)

파인튜닝 패키지 구성을 설명하기 위해 재작성한 도식입니다. SFT, DPO, GRPO, 데이터 보안과 계보는 [12월 8일 공식 발표](https://www.palantir.com/docs/foundry/announcements/index.html)에 근거하며, 검증 게이트와 운영 정책은 제품 설계 제안입니다. Palantir 제품 화면이나 원본 삽입물의 복제 이미지는 아닙니다.

다만 Palantir의 이번 발표는 신규 온프레미스 고객 구축 실적이 아니라 플랫폼 기능 확대입니다.

공식 자료: [Palantir Foundry 12월 공식 변경 사항](https://www.palantir.com/docs/foundry/announcements)

### ④ Amazon Ergo·GLM-5.4 — 기업용 플랫폼 연동 확대

12월 10일 공식 발표

Palantir AIP에서 Amazon Bedrock을 통해 Amazon Ergo 1.0과 GLM-5.4를 사용할 수 있게 됐습니다.

Amazon Ergo 1.0은 실험적 모델로 제공되며 기업용 코딩과 장시간 업무 처리를 위한 MoE 추론 모델입니다. 두 모델 모두 비지역제한 또는 미국 지역제한 상용 등록 환경에 제공되며, 지역제한 조건에 따라 글로벌 또는 미국 추론을 사용합니다. 관리자가 해당 모델 제품군을 활성화해야 하며 GLM-5.4 역시 실험적 모델 설정 조건을 확인해야 합니다. 

**왜 중요한가?**

기업 고객이 여러 모델을 동일한 업무 플랫폼에서 선택적으로 사용하는 구조가 확대되고 있다는 신호입니다.

**제품·사업 시사점**

LiteLLM 기반 API Gateway를 활용하는 제품에서는 다음과 같은 모델 라우팅 기능을 제품화할 가치가 있습니다.

| 업무 유형 | 모델 선택 정책 |
|--------|--------|
| 일반 업무·분류 | 경량 고효율 모델 |
| 코딩·복잡한 추론 | 대형 Reasoning 모델 |
| 사내 문서 분석 | RAG 최적화 모델 |
| 민감정보 처리 | 온프레미스 전용 모델 |
| 외부 AI 사용 허용 업무 | 외부 API 선택적 연동 |

![기업용 모델 라우팅 정책](/assets/images/2026-12-14-llm-briefing/06-model-routing.png)

다만 이번 Palantir 연동은 Bedrock 기반 서비스이므로 완전 폐쇄망 배포나 MI300X 호환성이 확인된 것은 아닙니다.

공식 자료: [Palantir AIP 모델 업데이트](https://www.palantir.com/docs/foundry/announcements)

---

## 4. MI300X 기반 제품의 신규 모델 수용성

MI300X 192GB × 8장 구성을 기준으로 이론적 가중치 용량을 비교합니다. 명목 HBM은 1,536GB입니다.

![MI300X 이론 가중치 메모리](/assets/images/2026-12-14-llm-briefing/07-hbm-theory.png)

공식 릴리스에서 확인된 두 모델의 총 파라미터 기준 이론 계산: MiniCPM5 15B(15/30GB), Inkling 2 Small 594B(594/1,188GB). FP8 1바이트, BF16 2바이트 기준이며, 런타임 오버헤드는 제외했습니다. MI300X 명목 HBM은 8×192GB=1,536GB입니다. 원본 그래프의 전체 모델 시리즈는 확인할 수 없어 확인된 두 모델만 비교했습니다. [AMD 사양](https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html).

파라미터 수와 정밀도를 기준으로 단순 계산한 값입니다. 해당 정밀도의 공식 체크포인트 제공 여부, ROCm 호환성, KV Cache 및 런타임 메모리는 별도 확인이 필요합니다.

### 모델별 검증 우선순위

| 모델 | 주요 용도 | 검증 우선순위 |
|--------|--------|--------|
| Qwen4-35B-A3B | 범용 기업 업무 | 최우선 |
| MiniCPM5-15B-A2.5B | 경량 추론 | 높음 |
| IBM Granite Docling | 문서 처리·RAG | 높음 |
| Kimi K3.1 Pro | 코딩·Agent | ROCm 호환 확인 후 |
| Tencent HY4 | 멀티모달 | ROCm 호환 확인 후 |
| Inkling 2 Small | 대규모 추론 | AMD 지원 확인 후 |
| Amazon Ergo | 대규모 Agent | AMD 지원 확인 후 |

![MI300X 모델 검증 우선순위](/assets/images/2026-12-14-llm-briefing/08-model-validation-priority.png)

---

## 5. 지난주 대비 변화 없음 및 미확인 사항

| 분야 | 이번 주 조사 결과 |
|--------|--------|
| NVIDIA 신규 GPU 칩 | 변화 없음 |
| AMD 신규 GPU 칩 | 변화 없음 |
| AMD Helios·Helion | 신규 공급가격 미확인 |
| NVIDIA Vera Rubin | 추가 온프레미스 공급가격 미확인 |
| SGLang 1.0 | 추가 정식 버전 미확인 |
| Qwen4 MI300X 성능 | 검증 가능한 실측 자료 부족 |
| Amazon Ergo ROCm 지원 | 미확인 |
| Dell AI Factory 가격 | 변화 없음 |
| HPE Private Cloud AI 가격 | 변화 없음 |
| Lenovo·Supermicro 가격 | 변화 없음 |
| 신규 기업 온프레미스 구축 사례 | 검증 가능한 주요 신규 운영 실적 부족 |

![GPU·어플라이언스 시장 동향](/assets/images/2026-12-14-llm-briefing/09-market-trends.png)

여기서 변화 없음은 이번 조사 범위에서 의미 있는 신규 발표를 확인하지 못했다는 뜻입니다. 실제 시장 전체의 변화가 없었다는 의미는 아닙니다.

---

## 6. 이번 주 제품 개발 권고

기존 MI300X 기반 어플라이언스의 성능과 사업성을 개선하기 위해 다음 순서로 검증하는 것을 권장합니다.

| 순위 | 실행 과제 | 중요도 |
|--------|--------|--------|
| 1 | vLLM 0.35.0 MI300X 구동 검증 | 매우 높음 |
| 2 | vLLM 0.34.0·0.35.0·SGLang 1.0 비교 | 매우 높음 |
| 3 | Qwen3.5와 Qwen4 성능 비교 | 매우 높음 |
| 4 | Prefill/Decode 분리 추론 검증 | 높음 |
| 5 | 기업용 파인튜닝 관리 GUI 설계 | 높음 |
| 6 | 모델 라우팅·토큰 과금 기능 개발 | 높음 |

![제품 개발 실행 권고](/assets/images/2026-12-14-llm-briefing/10-development-recommendations.png)

### 기존 벤치마크 기준 활용

![개선 목표별 처리량 지수](/assets/images/2026-12-14-llm-briefing/11-throughput-target-index.png)

기존 처리량을 100으로 정규화한 목표 계산 도표입니다. 0~100% 개선 목표를 5% 단위로 표시했습니다(지수 = 100 × (1 + 개선율/100)). 신규 엔진의 실측 또는 성능 예측이 아니며, 원본 슬라이더의 기본 선택값은 확인되지 않았습니다.

| 개선 목표 | 처리량 지수 |
|---:|---:|
| 0% | 100 |
| 5% | 105 |
| 10% | 110 |
| 15% | 115 |
| 20% | 120 |
| 25% | 125 |
| 30% | 130 |
| 35% | 135 |
| 40% | 140 |
| 45% | 145 |
| 50% | 150 |
| 55% | 155 |
| 60% | 160 |
| 65% | 165 |
| 70% | 170 |
| 75% | 175 |
| 80% | 180 |
| 85% | 185 |
| 90% | 190 |
| 95% | 195 |
| 100% | 200 |

동일 모델, 동일 입력·출력 길이, 동일 동시 요청 조건에서 Prefill TPS, Decode TPS, TTFT, TPOT, P95 Latency 및 전력 소비량을 비교해야 합니다.

### 보완 검토: DeepSeek-V4.1-Flash의 MI300X TP8 mono decode 공개 결과

![MI300X 공개 decode step 벤치마크](/assets/images/2026-12-14-llm-briefing/12-mi300x-decode-benchmark.png)

공개 참고 결과: [vLLM PR #67540](https://github.com/vllm-project/vllm/pull/67540)에 기재된 공개 결과를 별도 보완 도표로 재작성. 동일 8× MI300X, TP8, DSpark 적용, 2,048 입력·256 출력 토큰의 랜덤 요청 조건. 비교한 것은 ROCm 10.0 nightly 기반의 패치/mono 활성화 대 기존 미적용 구성으로, 정식 0.35.0 컨테이너 비교가 아닙니다.

| 동시 요청 | 미적용 | 적용 | 개선 배율 |
|---:|---:|---:|---:|
| 1 | 12.50 ms | 5.80 ms | 2.16배 |
| 4 | 16.73 ms | 9.81 ms | 1.71배 |

시간은 중앙값 decode step이며 전체 처리량이나 Qwen 실측값이 아닙니다. DSpark의 한 스텝에는 여러 토큰이 포함될 수 있습니다. 동일 PR에서는 장문 컨텍스트 구성에서 GPU당 가중치 89.09 → 124.76 GiB, KV cache 69.52 → 33.82 GiB, 서버 시작 8.5 → 24.5분의 비용도 보고했습니다. 저동시성 개선과 고동시성·장문 처리의 안정성을 별도 검증해야 합니다. 이 PR은 2026년 11월 17일 병합된 변경으로, 이번 주 신규 발표가 아닌 MI300X 최적화 참고 사례입니다.

## 7. 최종 사업 전략 판단

이번 주에는 신규 GPU 구매보다 **기존 MI300X의 추론 성능 개선과 기업용 소프트웨어 기능 확대**가 우선입니다.

특히 Palantir의 파인튜닝 기능 확대와 [HPE의 12월 1일 토큰 기반 비용 관리 발표](https://www.hpe.com/us/en/newsroom/press-release/2026/12/hpe-advances-agentic-ai-with-nvidia-to-give-enterprises-control-over-ai-agents-data-and-token-costs.html)를 종합하면, 다음과 같은 제품 패키징을 검토할 가치가 있습니다.

| 제품 패키지 | 주요 기능 | 수익 구조 |
|--------|--------|--------|
| Basic | GPU 서버·LLM·추론 API | 하드웨어 판매 |
| Professional | RAG·Agent·모델 라우팅 | HW + SW 라이선스 |
| Enterprise | 파인튜닝·RBAC·감사·토큰 과금 | HW + 연간 SW 계약 |
| Sovereign | 완전 폐쇄망·보안·오프라인 업데이트 | 구축비 + 장기 유지보수 |

![기업용 AI 어플라이언스 패키지](/assets/images/2026-12-14-llm-briefing/13-product-package.png)

이번 주 가장 중요한 기술 변화는 **vLLM 0.35.0**이며, 가장 중요한 사업적 변화는 **기업용 모델 파인튜닝 기능의 플랫폼 통합 확대**입니다.

다음 주 중점 추적 대상은 vLLM 0.35.0의 MI300X 호환성, SGLang 1.x 안정화, Qwen4 실측 성능, AMD Helios 공급가격 및 기업용 Private AI 플랫폼의 실제 구축 사례입니다.

---

### 자료 해석 안내

본 글은 2026년 12월 14일 회차(조사 기간 12월 7~13일)의 내용을 기준으로 작성했습니다. 공개 가능한 공식 자료와 확인된 원문 표·수치로 시각 자료를 재구성했습니다. 원본 HBM 전체 모델 시리즈, 파인튜닝 도식의 정확한 원본, 대화형 슬라이더 기본값은 확인할 수 없어 원본과 완전히 일치하는 재현으로 표시하지 않았습니다. 정규화 지수와 명목 HBM 계산은 실측 성능이나 실제 구동 보장이 아닙니다.
