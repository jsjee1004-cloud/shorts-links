# 하루1시간 · 유튜브 숏츠 링크 모음

유튜브 채널 `하루1시간`(`@JSKim84`)의 숏츠에서 소개한 상품을 한 페이지에 모은 링크 페이지(Linktree 대체).
유튜브 프로필 링크는 14개까지만 넣을 수 있어서, 프로필 맨 위에 이 페이지 주소 하나만 두고
새 상품은 이 페이지 안에서 갱신한다.

- 주소: https://jsjee1004-cloud.github.io/shorts-links/
- 저장소: https://github.com/jsjee1004-cloud/shorts-links
- 정적 페이지(GitHub Pages, `main` 브랜치 `/` 루트). 빌드 과정 없음.

## 파일

| 파일 | 설명 |
|---|---|
| `index.html` | 페이지 전체(디자인·검색·카드 렌더링). `links.json`을 읽어서 그린다. |
| `links.json` | 상품 목록. **이 파일만 고치면 페이지가 바뀐다.** |
| `add_item.py` | 새 상품을 `links.json` 맨 앞에 추가하고 형식을 검사하는 도우미 |
| `.nojekyll` | GitHub Pages가 파일을 그대로 서빙하도록 |

## 새 숏츠를 올린 뒤 갱신하는 방법 (매 회차)

1. `new_item.json` 을 만든다. (아래 형식)
2. `python3 add_item.py new_item.json` → 형식 검사 후 최신순으로 추가됨
3. `git add -A && git commit -m "add: 2026-12-09 오전 OOO" && git push`
4. 1~2분 뒤 https://jsjee1004-cloud.github.io/shorts-links/ 확인

### `links.json` 항목 형식

```json
{
  "id": "2026-12-09-am-some-product",   // 필수 · 겹치지 않게 "날짜-회차-상품"
  "date": "2026-12-09",                  // 필수 · YYYY-MM-DD (정렬 기준)
  "time": "08:05",                       // 선택 · 공개 시각 HH:MM (같은 날 정렬)
  "category": "생활가전",                 // 필수 · 생활가전 | 주방 | 건강 | 가구
  "product": "브랜드 제품명 모델명",         // 필수 · 카드 제목
  "brand": "브랜드",                      // 선택 · 검색에 포함됨
  "originalPrice": 99000,                // 선택 · 정가(원). 없으면 null
  "price": 59000,                        // 선택 · 현재가(원)
  "discount": 40,                         // 선택 · 할인율(%). 없으면 null
  "wowPrice": null,                      // 선택 · 쿠팡 와우 쿠폰가(원). price보다 낮을 때만 표시
  "hook": "영상 제목에서 #shorts 뺀 한 줄",  // 선택 · 카드에 인용문으로 표시
  "coupangUrl": "https://link.coupang.com/a/XXXX",  // 필수 · 쿠팡 파트너스 수익 링크
  "youtubeUrl": "https://youtube.com/shorts/YYYY"   // 필수 · 그 상품 숏츠 주소
}
```

맨 위의 `channel` / `updatedAt` / `priceNotice` 는 페이지 헤더와 안내 문구에 쓰인다.
`updatedAt` 은 마지막 갱신 시각(ISO 8601, +09:00)으로 맞춰 둔다.

## 페이지에 반드시 남아야 하는 것

- 상단·하단의 **제휴 대가성 문구**(쿠팡 파트너스 · 토스쇼핑 쉐어링크 · 네이버 쇼핑 커넥트):
  `이 페이지의 구매 링크는 쿠팡 파트너스·토스쇼핑 쉐어링크·네이버 쇼핑 커넥트 활동의 일환으로, 구매 시 일정액의 수수료를 제공받습니다.`
- 구매 링크는 `rel="noopener sponsored nofollow"` 유지 (검색엔진에 유료 링크로 알림)
- 가격은 **영상 공개일 기준**이며 지금은 다를 수 있다는 안내

## 배포 상태 메모

2026-12-08 기준, 이 작업을 한 GitHub 연결(App) 토큰에는 **저장소 생성 권한이 없다**
(`Resource not accessible by integration`). 저장소는 사용자가 GitHub에서 직접
`shorts-links`(Public)로 만들고 Settings → Pages 에서 `main` / `/ (root)` 를 지정해야 하며,
그 뒤에는 이 폴더에서 `git push` 로 갱신할 수 있다.
