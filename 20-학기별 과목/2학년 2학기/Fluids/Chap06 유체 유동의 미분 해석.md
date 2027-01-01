---
title: "Chap06 — 유체 유동의 미분 해석"
tags: [note, me, fluids, lecture]
domain: ME
subject: Fluids
created: 2027-01-01
source_pdf: "https://drive.google.com/file/d/1HKbR8pEX8iDTsl_ojS1Y3KI3lPs4i23l/view"
---

**Related notes:** [[Fluid Mechanics]] · [[Chap05 유한 검사체적 해석]] · [[Chap03 유체 운동학]]

> [!abstract]- 이 노트의 목차
> - [[#6.1 유체 요소의 변형과 회전]]
> - [[#6.2 미분형 연속방정식]]
> - [[#6.3 미분형 선운동량 방정식]]
> - [[#6.8 나비에–스토크스 방정식]]
> - [[#6.9 완전 발달한 층류의 해]]

5장에서는 관 입구와 출구를 지나는 유량을 비교했다. 여기서는 **관 안의 각 위치에서 속도가 얼마인지** 구한다. 미소 유체 요소에 질량·운동량 보존을 적용하고 벽의 속도와 대칭 조건을 사용한다.

## 6.1 유체 요소의 변형과 회전

유체 요소의 중심은 속도 $\mathbf V=(u,v,w)$로 이동한다. 이웃한 점의 속도 차이 때문에 요소의 길이와 각도도 변할 수 있다.

- $x$방향 선분의 단위 길이당 신장률은 $\partial u/\partial x$다.
- 세 방향 신장률의 합은 단위 체적당 부피 변화율이다.

$$
\frac{1}{\delta\mathcal V}\frac{D(\delta\mathcal V)}{Dt}
=\frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}+\frac{\partial w}{\partial z}
=\nabla\cdot\mathbf V
$$

### 6.1.1 회전과 전단변형의 구별

$xy$평면에서 처음에 직각인 두 선분을 추적한다. 두 선분의 각속도를 평균하면 요소의 회전속도, 두 선분이 이루는 직각의 감소율을 구하면 공학 전단변형률 속도가 된다.

$$
\omega_z=\frac12\left(\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\right),\qquad
\dot\gamma_{xy}=\frac{\partial v}{\partial x}+\frac{\partial u}{\partial y}
$$

와도는 $\boldsymbol\zeta=\nabla\times\mathbf V=2\boldsymbol\omega$다. 비회전 유동에서는 와도가 0이다.

**Example:** 강체 회전 $u=-\Omega y,\ v=\Omega x$를 대입하면 $\omega_z=\Omega$이지만 $\dot\gamma_{xy}=0$이다. 반대로 $u=ay,\ v=ax$이면 $\omega_z=0$이고 $\dot\gamma_{xy}=2a$다. 이 두 속도장을 대입하면 어느 식이 합이고 어느 식이 차인지 확인할 수 있다.

## 6.2 미분형 연속방정식

미소 검사체적의 각 면에서 질량유량을 계산하고 체적으로 나눈 뒤 극한을 취한다.

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf V)=0
\quad\Longleftrightarrow\quad
\frac{D\rho}{Dt}+\rho\nabla\cdot\mathbf V=0
$$

비압축성일 때 $D\rho/Dt=0$이므로 $\nabla\cdot\mathbf V=0$이다. 정상 조건만으로는 밀도 변화를 없앨 수 없다. 원통좌표의 비압축성 연속식은

$$
\frac{1}{r}\frac{\partial(ru_r)}{\partial r}
+\frac{1}{r}\frac{\partial u_\theta}{\partial\theta}
+\frac{\partial u_z}{\partial z}=0.
$$

**Example:** 나머지 속도 성분 구하기 (필기 3쪽)

$u=a(x^2-y^2)$, $w=b$이고 $a,b$가 상수라면 $\partial v/\partial y=-2ax$다. $y$에 대해 적분하면

$$
v=-2axy+f(x,z,t).
$$

적분할 때 고정한 다른 변수들은 함수 $f$에 남는다. 예를 들어 모든 $x,z,t$에서 $v(x,0,z,t)=0$이 주어져야 $f=0$으로 정할 수 있다.

### 6.2.3 유선함수

2차원 비압축성 유동에서 유선함수 $\psi$를 다음과 같이 정의하면 혼합편미분이 서로 상쇄되어 연속식을 자동으로 만족한다.

$$
u=\frac{\partial\psi}{\partial y},\qquad v=-\frac{\partial\psi}{\partial x},\qquad
d\psi=u\,dy-v\,dx
$$

시각을 고정하면 유선 위에서 $dy/dx=v/u$이므로 $d\psi=0$이다. 따라서 $\psi$의 등고선이 유선이고, 두 유선 사이 단위 폭당 체적유량의 크기는 $\lvert\psi_2-\psi_1\rvert$이다. 극좌표에서는 $u_r=(1/r)\partial_\theta\psi$, $u_\theta=-\partial_r\psi$다.

[[Chap03 유체 운동학#3.2 물질미분과 가속도|3장의 정체점 예제]]에 $\psi=-axy$를 대입하면 $u=-ax,\ v=ay$와 유선 $xy=C$를 동시에 얻는다.

## 6.3 미분형 선운동량 방정식

미소체적에 작용하는 외력은 체적력과 표면력으로 나뉜다. 법선이 $\mathbf n$인 면의 단위 면적당 힘은 $\boldsymbol\sigma\mathbf n$이다. 응력 텐서를 등방 압력과 점성 응력으로 나누면

$$
\boldsymbol\sigma=-p\mathbf I+\boldsymbol\tau,\qquad
\rho\frac{D\mathbf V}{Dt}=\rho\mathbf g-\nabla p+\nabla\cdot\boldsymbol\tau.
$$

이 식이 코시 운동방정식이다. 점성 응력을 무시하면 [[Chap04 베르누이 방정식과 응용#4.1 오일러 운동방정식|오일러 운동방정식]]이 된다. 점성 응력을 남기면 응력과 변형률 속도를 연결하는 물성 관계가 필요하다.

> [!note] 원본의 절 번호
> 필기 4쪽의 6.3절 다음은 5쪽의 6.8절이다. 6.4~6.7절은 이 PDF에 수록되어 있지 않다.

## 6.8 나비에–스토크스 방정식

비압축성 뉴턴 유체에서는 $\tau_{xx}=2\mu\,\partial u/\partial x$, $\tau_{xy}=\mu(\partial u/\partial y+\partial v/\partial x)$다. 점성계수 $\mu$가 일정하면 다음 식을 얻는다.

$$
\rho\left[\frac{\partial\mathbf V}{\partial t}+(\mathbf V\cdot\nabla)\mathbf V\right]
=-\nabla p+\mu\nabla^2\mathbf V+\rho\mathbf g,\qquad
\nabla\cdot\mathbf V=0
$$

세 방향 운동량 식과 연속식으로 $u,v,w,p$를 구한다. 벽에서는 유체 속도를 벽 속도와 같게 두고, 대칭면에서는 대칭 조건을 쓴다. 비정상 문제라면 초기 속도장도 필요하다.

## 6.9 완전 발달한 층류의 해

정상·비압축성 뉴턴 유체가 수평 직선 유로를 따라 흐르고 $\mu$가 일정하다고 둔다. 완전 발달한 일방향 유동은 축방향으로 속도 분포가 바뀌지 않아 대류가속도가 사라진다. 축방향 좌표를 $s$라 하고 $G=-dp/ds=(p_{\rm in}-p_{\rm out})/L$로 둔다.

### 6.9.1 고정 평행판 사이의 포아죄유 유동

벽이 $y=\pm h$에 있다. $0=G+\mu\,d^2u/dy^2$를 두 번 적분하고 $u(-h)=u(h)=0$을 적용한다. 폭을 $b$라 하면

$$
u(y)=\frac{G}{2\mu}(h^2-y^2),\qquad
\frac Qb=\int_{-h}^{h}u\,dy=\frac{2Gh^3}{3\mu},\qquad
\bar V=\frac{Gh^2}{3\mu}.
$$

중심에서 $u_{\max}=1.5\bar V$이고 전단응력 $\mu\,du/dy=-Gy$는 0이다. 벽에서는 속도가 0이고 전단응력의 크기는 최대다.

### 6.9.2 한쪽 벽이 움직이는 쿠에트 유동

이 절에서는 판 간격을 $b$로 둔다. 아래 벽 $u(0)=0$, 위 벽 $u(b)=U$를 적용한다.

$$
u(y)=U\frac{y}{b}+\frac{G}{2\mu}y(b-y)
$$

첫 항은 벽이 끌고 가는 선형 분포, 둘째 항은 압력 차가 만드는 포물선 분포다. $G=0$이면 순수 쿠에트 유동으로 $\tau_{xy}=\mu U/b$가 일정하다. $U>0$인데 $G<-2\mu U/b^2$이면 아래 벽에서 속도 기울기가 음수가 되어 벽 부근에서 역류한다.

### 6.9.3 원관의 층류

반지름 $R$인 원관의 축대칭 유동에서는 원통좌표의 점성항을 쓴다.

$$
\frac{1}{r}\frac{d}{dr}\left(r\frac{du}{dr}\right)=-\frac{G}{\mu}
$$

한 번 적분하면 $du/dr=-Gr/(2\mu)+C_1/r$이다. 중심에서 기울기가 유한해야 하므로 $C_1=0$이고 벽에서 $u(R)=0$이다.

$$
u(r)=\frac{G}{4\mu}(R^2-r^2),\qquad
Q=\frac{\pi R^4\Delta p}{8\mu L},\qquad
\bar V=\frac{GR^2}{8\mu}=\frac{u_{\max}}2
$$

**Example:** 압력 차와 길이, 점성계수가 같을 때 반지름을 두 배로 하면 유량은 16배, 평균속도는 4배가 된다. 관경 기준 레이놀즈 수 $Re_D=\rho\bar V D/\mu$도 8배가 된다. 필기의 원관 층류 기준 $Re_D<2100$을 여전히 만족하는지 먼저 확인한다.

### 6.9.4 동심 이중관의 축방향 층류

내관 바깥 반지름을 $R_i$, 외관 안쪽 반지름을 $R_o$로 둔다. 원관과 달리 중심이 유동 영역에 없으므로 적분 후 $\ln r$ 항이 남는다. 두 벽에서 모두 유속은 0이다.

$$
u(r)=\frac{G}{4\mu}\left[
R_o^2-r^2-\frac{R_o^2-R_i^2}{\ln(R_o/R_i)}\ln\frac{R_o}{r}
\right]
$$

$$
Q=\frac{\pi G}{8\mu}\left[
R_o^4-R_i^4-\frac{(R_o^2-R_i^2)^2}{\ln(R_o/R_i)}
\right]
$$

$du/dr=0$을 풀면 최대속도 위치는 $r_m=\sqrt{(R_o^2-R_i^2)/[2\ln(R_o/R_i)]}$다. 수력직경은 유로 단면적 $A$와 유체가 닿는 둘레 $P$로 계산한다.

$$
D_h=\frac{4A}{P}=\frac{4\pi(R_o^2-R_i^2)}{2\pi(R_o+R_i)}=2(R_o-R_i)
$$

## 자주 하는 실수

- 비압축성 조건을 각 방향 신장률이 모두 0이라는 뜻으로 해석하는 것.
- 완전 발달 조건을 적용하면서 축방향 압력 구배까지 지우는 것.
- 평행판과 원관의 최대속도 비를 혼동하거나, 이중관에서 내벽의 젖은 둘레를 빠뜨리는 것.

## 참고

- [유체역학 6장 필기 PDF](https://drive.google.com/file/d/1HKbR8pEX8iDTsl_ojS1Y3KI3lPs4i23l/view) · Ch. 6 (12-7).pdf
- 1~2쪽 변형률과 와도, 2~3쪽 연속식과 유선함수, 3~4쪽 운동량, 5~6쪽 점성 유동과 완전 발달한 층류
