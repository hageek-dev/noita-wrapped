# Noita Wrapped

**English:** https://hageek-dev.github.io/noita-wrapped/en/ · **한국어:** https://hageek-dev.github.io/noita-wrapped/

Connect your Noita save folder and get a Wrapped-style recap of your year: how often you died, what and who killed you, where, your god run, and more. Every card can be saved as a 1080×1920 PNG. Unofficial fan project; save files are read only inside your browser and never uploaded.

노이타 세이브 폴더를 연결하면 한 해의 런을 정산해 주는 비공식 팬메이드 페이지입니다.

- 몇 번 죽었는지, 무엇이/누가 죽였는지, 어느 층에서 죽었는지
- 죽음의 지도, 갓런, 최단 사망, 생존 깔때기, 나의 노이타 유형
- 모든 카드는 1080×1920 PNG로 저장·복사 가능

## 사용법

1. 페이지를 열고 **세이브 폴더 연결**을 누릅니다.
2. 아래 경로의 `save00` 폴더를 고릅니다.

```
%USERPROFILE%\AppData\LocalLow\Nolla_Games_Noita\save00
```

세이브 파일은 브라우저 안에서만 읽으며 어디에도 업로드되지 않습니다. Chrome / Edge 권장.

방문 수 집계를 위해 [GoatCounter](https://www.goatcounter.com)를 씁니다. 쿠키 없이 페이지 방문 사실(시각, 유입 경로, 브라우저 종류)만 기록하며 세이브 내용은 보내지 않습니다.

Noita는 Nolla Games의 게임이며, 이 프로젝트는 Nolla Games와 무관합니다.

## 개발 메모

영문판 `en/index.html`은 `index.html`에서 만들어집니다. `index.html`을 고친 뒤 `python build_en.py`를 실행하세요.
