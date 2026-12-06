# 생각을 키우고 가치를 더하는 코딩교육 — 연수 소개 영상

학교자율시간 '대흘꿈길' 사례로 배우는 디자인 씽킹과 마이크로비트 활용 수업 연수(1월 21일, 7차시)를 소개하는 70초 영상입니다.

▶ **영상 바로 보기: https://gtranu81.github.io/codingclass/**

- `코딩교육_연수_소개영상.mp4` — 최종 영상 (1920×1080, 30fps, 소리 없음)
- `source/` — 영상을 만든 소스
  - `video.html` — GSAP 타임라인으로 만든 장면 애니메이션 (8개 장면)
  - `img/` — 학생 작품 사진, 학습지 PDF 첫 화면
  - `render.py` — Playwright로 프레임을 찍어 ffmpeg로 인코딩하는 스크립트

## 다시 만들기

```bash
cd source
npm install            # gsap, @fontsource 한글 글꼴
pip install playwright && playwright install chromium
python3 render.py full # out/seg/s0~s7.mp4 생성
printf "file 'out/seg/s%d.mp4'\n" 0 1 2 3 4 5 6 7 > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy 영상.mp4
```

장면 하나만 미리 보려면 `python3 render.py stills 4.5,11,23` (초 단위)처럼 실행하면 `stills/` 폴더에 정지 화면이 저장됩니다.
