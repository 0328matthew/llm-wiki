# llm-wiki

기계공학 학부생을 위한 **역학 · 응용수학 학습 위키** (Obsidian + Git).

> 시작은 `00-Index/Home.md` (Obsidian에서 열면 자동으로 `[[Home]]` 링크가 살아 있음).

## 구조

```
llm-wiki/
├── 00-Index/                MOC(Map of Content) — 시작점 허브
│   ├── Home.md
│   ├── Semester-MOC.md      학기별 과목과 교육과정 참고표
│   ├── 학기별 과목.base    학기별 자동 목록 (Obsidian Bases)
│   ├── ME-MOC.md
│   └── Math-MOC.md
├── 20-학기별 과목/
│   ├── 1학년 2학기/
│   │   └── Statics/                 정역학
│   ├── 2학년 1학기/
│   │   ├── DifferentialEquations/   공학미분방정식
│   │   ├── MaterialsScience/        재료공학
│   │   ├── MechanicsOfMaterials/    고체역학
│   │   ├── NuclearEngineering/      원자력공학개론
│   │   ├── NumericalAnalysis/       수치해석
│   │   └── Thermodynamics/          열역학
│   ├── 2학년 2학기/
│   │   ├── AppliedThermodynamics/   응용열역학
│   │   ├── Dynamics/                동역학
│   │   ├── ElectricalEngineering/   전기전자공학개론
│   │   ├── EngineeringDrawing/      전산제도 및 형상모델링
│   │   ├── Fluids/                  유체역학
│   │   ├── LinearAlgebra/           공학선형대수학
│   │   └── ManufacturingProcesses/  기계공작법
│   ├── 3학년 1학기/
│   │   └── Mechanical Vibration/    기계진동
│   └── 학기 미정/
│       └── Kinematics/              기구학
├── 50-Daily/                Daily Notes (자동 생성)
├── 90-Templates/            note · concept · project · paper · daily
├── 99-Attachments/          이미지·PDF 첨부
└── copilot/                 Copilot 플러그인 커스텀 프롬프트
```

## 학기별로 찾기

왼쪽 파일 탐색기에서 `20-학기별 과목 → 2학년 2학기 → Dynamics`처럼 학기를 먼저 선택한다. [학기별 과목](00-Index/Semester-MOC.md)에서 한국어 과목명으로 찾거나 [기계공학](00-Index/ME-MOC.md)과 [응용수학](00-Index/Math-MOC.md)에서 주제별로 찾을 수도 있다.

새 과목은 `20-학기별 과목/<학기>/<과목>/`에 만든다. 예를 들어 `2학년 2학기/LinearAlgebra/`의 과목 허브에 다음 두 속성을 넣는다. 개별 강의 노트에는 넣지 않는다.

```yaml
course_name: "공학선형대수학"
study_term: "2학년 2학기"
```

- `study_term`은 `1학년 1학기`부터 `4학년 2학기`까지 같은 형식으로 쓴다. 근거가 부족하면 `학기 미정`으로 둔다. 강의 연도를 기록하는 기존 `semester` 속성은 그대로 둔다.
- Obsidian의 Bases를 켜면 `학기별 과목.base`가 두 속성을 읽어 자동으로 분류한다. 과목명을 누르면 허브가 열린다.
- 일반 문서에서도 찾을 수 있도록 `Semester-MOC.md`의 해당 학기에 `[[Linear Algebra|공학선형대수학]]`처럼 링크를 추가하고, 과목 허브에는 `[[Semester-MOC#2학년 2학기|2학년 2학기]]`처럼 돌아가는 링크를 단다. 학기를 바꿀 때는 과목 폴더를 옮기고 `study_term`과 두 링크를 함께 갱신한다.

## 다른 볼트로 옮겨간 주제

이 볼트는 **역학과 응용수학만** 다룹니다.

| 주제 | 어디로 |
|---|---|
| C++ · 프로그래밍 · CS | [Programming-Study](https://github.com/0328matthew/Programming-Study) 리포지터리 |
| 철학 · 정치사상 | 보관하지 않음 |
| LLM · 프로젝트 · 논문 | 보관하지 않음 |

지워진 노트는 사라진 게 아니라 **git 히스토리에 그대로 남아 있습니다.**
마지막으로 존재하던 커밋은 `1a120e8` 입니다.

```powershell
# 그 시점의 파일 목록 보기
git ls-tree -r --name-only 1a120e8

# 특정 노트 되살리기
git checkout 1a120e8 -- "60-Philosophy/Western/칸트.md"
```

## 사용법

### Obsidian
1. Obsidian에서 이 폴더를 vault로 열기
2. `Ctrl+P` → `Templates: Insert template` 로 템플릿 적용
3. `Ctrl+O` 로 빠른 노트 전환

### Git 동기화
**Obsidian 내에서** (obsidian-git 플러그인):
- 변경 사항 가져오기 → `Ctrl+P` → `Git: Pull`
- 내 변경 사항 올리기 → `Ctrl+P` → `Git: Commit all changes` / `Git: Push`

**터미널에서**:
```powershell
git add .
git commit -m "feat: add note on X"
git push
```

> ⚠️ obsidian-git 의 자동 백업은 **삭제까지 그대로 커밋해서 푸시합니다.**
> 볼트 폴더를 옮기거나 정리할 때는 Obsidian 을 먼저 닫으세요.

## 강의 노트 양식

[기계진동 1장](20-학기별%20과목/3학년%201학기/Mechanical%20Vibration/1.%20Fundamentals%20of%20Vibration.md)을 기준으로 한다. 새 강의 노트는 `90-Templates/note.md`, 개념 노트는 `90-Templates/concept.md`를 사용한다.

- 속성 아래 첫 줄에 `**Related notes:** [[과목 허브]] · [[관련 노트]]`를 쓴다. 과목 허브와 색인에서는 제목 바로 아래에 둔다.
- 절은 `## 1.4`, 하위 절은 `### 1.4.2`, 세부 항목은 `####`로 쓴다. 교재 번호가 있는 곳은 그대로 따르고, 번호가 없는 강의는 강의 번호와 노트 안의 순서로 구분한다. 개념 노트는 번호를 생략할 수 있다.
- 짧은 예는 `**Example:**`으로 표시한다. 비교는 표에, 풀이 과정은 번호 목록에 정리한다.
- 문장 속 수식은 `$...$`로 감싼다. 독립 수식은 앞뒤의 `$$`를 각각 한 줄에 쓰고, 여러 줄의 등호를 맞출 때는 `aligned`를 사용한다.
- 표 안의 절댓값은 `$\lvert x\rvert$`로 쓴다. 세로줄이 열 구분자로 해석되는 문제를 피할 수 있다.

## 노트 명명 규칙
- 한글 OK. Obsidian wikilink `[[노트 이름]]` 으로 연결
- MOC의 placeholder 링크(`[[새 노트]]`)는 클릭하면 노트가 자동 생성됨
- 태그는 frontmatter `tags: [concept, me]` 식으로

## 시드 노트
**ME**: Free Body Diagram · Newton 운동방정식 · 열역학 제1법칙 · Bernoulli 방정식 · 응력과 변형률 · 자유도와 Grübler 공식 · 결정구조 · 공업 재료와 성질 · 금속 주조
**Math**: 비선형 방정식 풀이 · 1계 ODE 풀이법

→ 각 폴더의 다음 노트는 MOC의 비어있는 `[[링크]]` 를 따라가며 채우면 됨.
