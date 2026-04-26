# 정처산기 V3 patch backlog

> Spec E (정처기 필기) 작성 중 발견된 정처산기 70 토픽의 누락·보강 후보.
> Spec E 완료 후 사용자 결정에 따라 batch patch 진행.

## 발견 기준

- 정처기 토픽 작성 중 정처산기 매칭 토픽에 다음이 없으면 추가:
  - C 언어 데이터 타입 크기 (long long 8바이트 등)
  - 포인터 동작 원리
  - 시험에서 자주 나오는 keyword 인데 정처산기에 빠진 것

## 누적 항목 (Spec E 작성 중 자동 추가)

(Spec E batch 진행하며 subagent 가 발견 시 이 파일에 append. 각 항목:
slug, 누락 내용 요약, 정처기 토픽 참조)

현재까지 발견된 항목: 없음 (subagent 들이 명시적 누락 보고하지 않음).

향후 사용자 review 또는 spot-check 시 추가 발견 항목은 아래에 append.

## Spec E 완료 후 처리

1. backlog list 검토
2. 각 항목 정처산기 토픽에 patch 작업 (별도 mini-spec 또는 직접)
3. patch 완료 후 backlog 클로즈
