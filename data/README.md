# 데이터 안내

이 저장소는 원본 데이터를 배포하지 않는다. 공식 제공처에서 이용 조건을 확인하여 직접 확보한다.

| 분석 | 원본 파일명 | 내용 |
| --- | --- | --- |
| Health | hn22_all.sas7bdat | 2022 국민건강영양조사 통합자료 |
| Health | hn22_24rc_240111.sas7bdat | 24시간 식품섭취 조사 |
| Environment | meat_consumption_KR.csv | OECD 육류 소비·생산·GHG |
| Environment | Population_KR.csv | 한국 인구 |
| Economy | prices.csv | 월별 육류 소매가격 |
| Economy | OECD.prices.csv | OECD 육류 소비량·가격 자료 |
| Subsidy | discount.json, discount1.json | 상품권 할인 및 구매한도 |
| Subsidy | sale.json | 상품권 판매·충전 |
| Subsidy | age.csv, population.csv | 연령·인구·성비·가구원 수 |
| Subsidy | earning.csv | 개인소득 |

공식 포털: [국민건강영양조사](https://knhanes.kdca.go.kr/), [OECD Data Explorer](https://data-explorer.oecd.org/), [KOSIS](https://kosis.kr/), [주민등록 인구통계](https://jumin.mois.go.kr/), [공공데이터포털](https://www.data.go.kr/). 정확한 데이터셋 버전·라이선스·다운로드 경로는 원본 설명서와 대조해야 한다.

로컬에서 사용할 원자료는 data/raw/에, 개인 단위 가공 결과는 data/processed/에 두고 커밋하지 않는다. 원본 SAS 파일은 약 49.5MB와 642MB이다.

공개 집계 결과 계산 스크립트는 원본 데이터를 필요로 하지 않는다. 모델 학습 재현과는 구분한다.
