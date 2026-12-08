# Sustainable Diet Optimization

> 영양·환경·경제 데이터를 활용한 지속 가능한 육류 섭취량 최적화 및 밀키트 보조금 정책 분석

**2024년 2학기 · 한양대학교 데이터사이언스프로젝트 · 팀 프로젝트 (Group 3)**  
원제: *Sustainable Diet: From the Perspective of Generational Continuity*

## 1. 프로젝트 개요

건강과 환경, 경제적 접근성을 함께 고려한 지속 가능한 식생활을 탐색했다. 국민건강영양조사로 개인별 육류 섭취량을 산출하고 선형계획법으로 영양 제약을 만족하는 대안을 계산했다. OECD 및 소매가격 데이터를 이용해 환경·경제적 영향을 추정하고, 지역사랑상품권 데이터를 기반으로 밀키트 할인 바우처의 정책 시나리오를 검토했다.

## 2. 분석 흐름

```mermaid
flowchart TD
    A["국민건강영양조사"] --> B["개인별 영양 목표 및 육류 섭취량"]
    B --> C["선형계획법: 소고기 섭취량 최소화"]
    C --> D["환경: 육류별 배출량 회귀"]
    C --> E["경제: 월간 육류 비용 비교"]
    F["상품권 정책·판매·인구·소득 데이터"] --> G["랜덤포레스트 회귀 및 할인율 시나리오"]
    D --> H["지속 가능한 식단 및 밀키트 정책 제안"]
    E --> H
    G --> H
```

| 분석 | 방법 | 데이터 |
| --- | --- | --- |
| 건강 | 선형계획법 (SciPy HiGHS) | 2022 국민건강영양조사 및 24시간 식품섭취조사 |
| 환경 | Pearson/Spearman 상관분석, 육류별 선형회귀 | OECD-FAO Agricultural Outlook, 한국 인구 |
| 경제 | 다중선형회귀, 시나리오별 비용 계산 | 월별 육류 소매가격, OECD 소비량 |
| 정책 | Random Forest Regression, 변수 중요도, 할인율 시나리오 | 지역사랑상품권, 인구·연령·소득 데이터 |

## 3. 주요 결과

### 영양 제약을 만족하는 육류 섭취량

단위: g/인/일. 기존 평균은 발표 자료, 최적화 평균은 원본 노트북 저장 출력 기준이다.

| 시나리오 | 소고기 | 돼지고기 | 닭고기 |
| --- | ---: | ---: | ---: |
| 기존 | 23.11 | 37.22 | 18.46 |
| 영양 제약 충족 (목적함수 0) | 0.71 | 42.81 | 23.07 |
| 소고기 최소화 | 0.05 | 20.75 | 45.75 |

두 최적화 시나리오 모두 성공한 해 1,065개가 기록되어 있다. 기존 평균과 성공 표본의 모집단은 동일한지 확인이 필요하다.

![육류 섭취량 비교](results/meat-intake.svg)

### 환경·경제

| 지표 | 기존 | 소고기 최소화 시나리오 |
| --- | ---: | ---: |
| 추정 배출량 (발표 표기 단위, 미검증) | 368.3003 | 195.5696 |
| 월 육류 비용 (원) | 61,104.84 | 24,730.36 |

배출량은 모델 추정값(약 46.9% 감소), 육류 원재료 비용은 동일 단가로 계산한 시나리오(월 36,374.48원, 약 59.5% 절감)이다. 실제 정책 효과나 총 식비 절감액이 아니다.

![월 육류 비용 비교](results/monthly-meat-cost.svg)

![배출량 추정 비교](results/estimated-ghg.svg)

### 지역사랑상품권 예측

- 모델: RandomForestRegressor, 트리 500개, random_state=42
- 입력: 인구수, 성비, 평균연령, 평균소득, 할인율, 가구원 수
- 타깃: 모바일 상품권 충전금액(mbl_chg_amt)
- 입력·타깃 모두 log1p 변환, 무작위 80:20 학습/테스트 분할
- 저장된 테스트 결과: R² 0.50, MSE 1.24 (로그 공간)
- 인구수와 평균연령이 중요도 상위 변수. 할인율 2.5~12.5% 시나리오를 비교했다.

![랜덤포레스트 변수 중요도](results/subsidy-feature-importance.svg)

> 그래프는 기존 발표와 노트북 저장 출력의 집계 수치를 다시 시각화한 것으로, 모델을 재실행한 결과가 아니다.

## 4. 한계

- 영양 제약 방향, 영양소 단위 및 조사 가중치 확인 필요.
- OECD 배출량 단위와 관측/전망 자료 구분 확인 필요.
- 실제 건강 개선이나 밀키트 보조금의 인과효과를 측정하지 않았다.
- 지역별 예측 셀에서 로그 변환 불일치가 발견되어 전국 예산 추정치는 검증 전 성과로 제시하지 않는다.
- 전체 노트북의 원자료 기반 재실행은 아직 완료하지 않았다.

## 5. 저장소 안내

| 파일 | 설명 |
| --- | --- |
| [docs/project-report.md](docs/project-report.md) | 배경, 연구 과정, 피드백, 결과와 한계 |
| [docs/methodology.md](docs/methodology.md) | 모델 구현 및 평가, 코드 검토 |
| [data/README.md](data/README.md) | 원본 데이터 명세 및 제공처 |
| [scripts/reproduce_summary.py](scripts/reproduce_summary.py) | 집계 수치 재계산용 Python 스크립트 (새로 작성) |
| [requirements.txt](requirements.txt) | 원본 분석에 사용된 라이브러리 목록 |

원본 데이터는 포함하지 않는다. 원본 노트북은 팀 분석 기록으로 정리하여 보관하며, 개인별 역할과 저작권은 임의로 확정하지 않는다. 별도 라이선스를 지정하지 않았다.

### 분석 노트북

| Notebook | 내용 |
| --- | --- |
| [01_health_optimization.ipynb](notebooks/01_health_optimization.ipynb) | 개인별 영양 및 선형계획법 |
| [02_environment_analysis.ipynb](notebooks/02_environment_analysis.ipynb) | 배출량 전처리, 상관분석, 회귀 |
| [03_economy_analysis.ipynb](notebooks/03_economy_analysis.ipynb) | 가격 분석 및 비용 추정 |
| [04_subsidy_prediction.ipynb](notebooks/04_subsidy_prediction.ipynb) | 지역별 상품권 데이터 결합, 랜덤포레스트 |
| [results/](results/) | 기존 결과의 요약 그래프 |

원본 코드의 분석 로직과 알려진 한계를 보존했다. Colab 연결, 저장된 출력, 개인 메타데이터는 제거했으며, 데이터 경로를 data/raw/로 통일했다. 개인 단위 중간 결과는 data/processed/에 생성된다. 모델 재실행은 하지 않았다. 원자료를 별도로 확보한 경우에만 노트북을 실행할 수 있다.

### 저장소 구조

```text
sustainable-diet-optimization/
├── README.md
├── notebooks/          # 원본 분석 노트북 4개 (정리본)
├── docs/               # 프로젝트 기록 및 방법론
├── data/               # 데이터 안내 (원자료 미포함)
├── results/            # 기존 집계 결과 시각화
├── scripts/            # 집계 결과 재계산 코드
├── requirements.txt
└── .gitignore
```

### 집계 결과 재계산

```bash
git clone https://github.com/mlm577373/sustainable-diet-optimization.git
cd sustainable-diet-optimization
python scripts/reproduce_summary.py
```

이 스크립트는 추가 의존성 없이 발표의 평균 섭취량, 가격 및 저장된 회귀계수로 비용과 배출량 추정값을 계산한다. 원본 모델의 재학습이나 성능 검증을 수행하는 코드는 아니다.

## 6. 기술 스택

Python · pandas · NumPy · SciPy · scikit-learn · Matplotlib · seaborn · Jupyter Notebook

## 7. 참고 자료

[국민건강영양조사](https://knhanes.kdca.go.kr/) · [OECD Data Explorer](https://data-explorer.oecd.org/) · [KOSIS](https://kosis.kr/) · [주민등록 인구통계](https://jumin.mois.go.kr/) · [공공데이터포털](https://www.data.go.kr/)

이 문서는 2024년 팀 발표, 프로젝트 기록 및 원본 분석 노트북에 근거하여 작성한 포트폴리오 기록이다. 영양·의료 또는 정책 처방을 목적으로 하지 않는다.
