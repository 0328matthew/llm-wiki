# 연결 — 선형대수 개념 실험실

개념 사이의 연결을 중심으로 복습하는 한국어 선형대수 학습 웹페이지입니다.

- 7개 단원: 연립방정식, 선형결합, 생성공간, 선형독립, 기저와 차원, 열공간·영공간·계수, 선형변환
- 해설을 제공하는 개념 퀴즈 14개
- SVG 좌표평면과 슬라이더를 이용한 벡터 실험
- Manim 설명 영상 및 한국어 자막
- 브라우저 localStorage를 이용한 단원·진도·회상 노트 저장

## 실행

HTML, CSS, JavaScript로 구성되어 별도 빌드가 필요하지 않습니다.

```bash
python -m http.server 8000
```

브라우저에서 http://localhost:8000 을 여세요. 다른 저장소의 하위 폴더에 설치했다면 이 폴더에서 명령을 실행하세요.

## Manim 영상 다시 만들기

Python 3.12, Manim Community 0.22.0을 사용했습니다. 운영체제에 Cairo·Pango 개발 라이브러리와 컴파일 도구가 필요할 수 있습니다.

```bash
python -m pip install manim==0.22.0
manim -ql connections.py Connections
```

생성된 `media/videos/connections/480p15/Connections.mp4`를 `connections.mp4`로 복사합니다. 영상 내용을 바꾸면 `connections.vtt`의 한국어 자막 시간도 조정하세요.

## 파일

- `index.html`: 학습 화면
- `style.css`: 반응형 스타일
- `app.js`: 개념·퀴즈·실험·로컬 저장
- `connections.py`: Manim 영상 원본
- `connections.mp4`: 렌더링한 영상
- `connections.vtt`: 한국어 자막

학습 기록은 사용 중인 브라우저에만 저장되며 기기 간 동기화되지 않습니다.
