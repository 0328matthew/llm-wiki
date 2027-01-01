---
title: Bernoulli 방정식
tags: [concept, me, fluids]
domain: ME
subject: Fluid Mechanics
created: 2026-05-19
---

**Related notes:** [[Fluid Mechanics]]

## 정의

> 정상·비점성·비압축성·유선상에서 에너지 보존을 표현한 식.

$$
\frac{p}{\rho g} + \frac{V^2}{2g} + z = \text{const.}
$$

(압력수두 + 속도수두 + 위치수두 = 일정)

## 직관

- 빠른 곳일수록 압력이 낮다 (베르누이 효과)
- 유관 단면이 좁아지면 → 속도↑ → 압력↓
- 비행기 양력, 카뷰레터, 피토관, 벤투리 등

## 가정 (잘 잊음!)

1. **정상 유동** (steady)
2. **비점성** (점성 무시)
3. **비압축성** ($\rho$ 일정, Ma < 0.3)
4. **같은 유선** 위 두 점 사이 적용
5. 외부 일(펌프/터빈)·열 없음

→ 가정 깨지면 수정 (Modified Bernoulli, 펌프수두·손실수두 추가)

## 확장: 에너지 방정식

$$
\frac{p_1}{\rho g} + \frac{V_1^2}{2g} + z_1 + h_\text{pump} =
\frac{p_2}{\rho g} + \frac{V_2^2}{2g} + z_2 + h_\text{turbine} + h_L
$$

## 응용 예

- **피토관**: 정체점($V=0$)에서 압력 = 전압 → 유속 측정
- **벤투리관**: 단면적 변화로 유량 측정
- **사이펀**: 위치차로 흐름

## 한계 / 함정

- **점성 손실** 무시 → 긴 관로엔 부적합 (Darcy-Weisbach 식 병용)
- **압축성 유동** ($Ma > 0.3$) — 이상기체 베르누이로 수정 필요
- 다른 유선의 두 점에 무작정 적용 ❌

## LLM × 이 주제

- 유체 문제 입력 → 가정 점검 체크리스트 자동 출력
- 단위 일관성 검사 (SI vs FPS 혼용 방지)
- CFD 결과의 단순 검증용 비교

## 관련 개념

- [[Reynolds 수와 유동 영역]]
- [[Navier–Stokes 방정식]]

## 참고

- White, *Fluid Mechanics*, Ch. 3
