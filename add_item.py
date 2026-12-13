#!/usr/bin/env python3
"""links.json 에 새 상품을 맨 앞(최신)으로 추가하는 도우미.

사용법
  python3 add_item.py new_item.json          # 새 항목을 맨 앞에 추가
  python3 add_item.py --check                # links.json 형식만 검사

new_item.json 예시 (위 항목이 2026-12-09 08:00 회차 숏츠라면):
{
  "id": "2026-12-09-am-some-product",
  "date": "2026-12-09",
  "time": "08:05",
  "category": "생활가전",
  "product": "브랜드 제품명 모델명",
  "brand": "브랜드",
  "originalPrice": 99000,
  "price": 59000,
  "discount": 40,
  "wowPrice": null,
  "hook": "영상 제목에서 #shorts 를 뺀 한 줄",
  "coupangUrl": "https://link.coupang.com/a/XXXX",
  "youtubeUrl": "https://youtube.com/shorts/YYYY"
}
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "links.json"

REQUIRED = ["id", "date", "category", "product", "coupangUrl", "youtubeUrl"]
OPTIONAL = ["time", "brand", "originalPrice", "price", "discount", "wowPrice", "hook", "store"]
CATEGORIES = ["생활가전", "주방", "건강", "가구", "식품", "뷰티"]
PARTNERS = ["link.coupang.com", "toss.shopping", "naver.me"]


def load():
    with DATA.open(encoding="utf-8") as f:
        return json.load(f)


def save(data):
    # ensure_ascii=False 로 한글을 그대로 두고, 파일 끝에 개행을 넣는다.
    with DATA.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def validate(item, data):
    problems = []
    for key in REQUIRED:
        if not item.get(key):
            problems.append(f"필수 항목 없음: {key}")
    for key in item:
        if key not in REQUIRED and key not in OPTIONAL:
            problems.append(f"알 수 없는 항목: {key}")
    if item.get("category") and item["category"] not in CATEGORIES:
        problems.append(f"category 는 {CATEGORIES} 중 하나여야 함: {item['category']}")
    if item.get("coupangUrl") and not any(p in item["coupangUrl"] for p in PARTNERS):
        problems.append("coupangUrl 은 link.coupang.com 또는 toss.shopping 또는 naver.me 링크여야 함")
    if item.get("youtubeUrl") and "youtu" not in item["youtubeUrl"]:
        problems.append("youtubeUrl 이 유튜브 주소가 아님")
    for key in ("originalPrice", "price", "wowPrice"):
        if item.get(key) is not None and not isinstance(item[key], int):
            problems.append(f"{key} 는 숫자(원) 또는 null 이어야 함")
    if item.get("discount") is not None and not isinstance(item["discount"], int):
        problems.append("discount 는 정수(%) 또는 null 이어야 함")
    if any(x["id"] == item.get("id") for x in data["items"]):
        problems.append(f"이미 있는 id: {item['id']}")
    return problems


def main(argv):
    data = load()
    if "--check" in argv:
        bad = 0
        for it in data["items"]:
            p = validate(it, {"items": [x for x in data["items"] if x is not it]})
            if p:
                bad += 1
                print(f"[{it.get('id')}] " + " / ".join(p))
        print(f"검사 완료: {len(data['items'])}개 중 문제 {bad}개")
        return 0 if bad == 0 else 1

    if len(argv) != 1:
        print(__doc__)
        return 2

    with open(argv[0], encoding="utf-8") as f:
        item = json.load(f)

    problems = validate(item, data)
    if problems:
        print("추가하지 않았습니다:")
        for p in problems:
            print(" -", p)
        return 1

    item.setdefault("time", "")
    data["items"].insert(0, {k: item[k] for k in REQUIRED + OPTIONAL if k in item})
    data["items"] = sorted(
        data["items"], key=lambda x: (x.get("date", ""), x.get("time", "")), reverse=True
    )
    save(data)
    print(f"추가 완료: {item['product']} (총 {len(data['items'])}개)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
