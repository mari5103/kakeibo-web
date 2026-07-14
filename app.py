"""シンプルな家計簿Webアプリ (Flask + JSON)

DBは使わず、data.json に読み書きするだけの構成です。
初心者向けに、処理の流れがそのまま読めるように書いています。
"""

import json
import os
from datetime import date

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# データを保存するJSONファイルのパス（このapp.pyと同じ場所）
DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

# カテゴリの選択肢（好きに増やしてOK）
CATEGORIES = ["食費", "日用品", "交通費", "趣味", "給料", "お小遣い", "その他"]


def load_entries():
    """JSONファイルから家計簿の記録一覧を読み込む。ファイルが無ければ空リスト。"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_entries(entries):
    """家計簿の記録一覧をJSONファイルに書き込む。"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)


@app.route("/")
def index():
    """トップページ。記録の一覧と合計金額を表示する。"""
    entries = load_entries()
    # 新しい記録が上に来るように、日付→id の順で並べ替え
    entries.sort(key=lambda e: (e["date"], e["id"]), reverse=True)

    income = sum(e["amount"] for e in entries if e["type"] == "income")
    expense = sum(e["amount"] for e in entries if e["type"] == "expense")
    balance = income - expense

    return render_template(
        "index.html",
        entries=entries,
        income=income,
        expense=expense,
        balance=balance,
        categories=CATEGORIES,
        today=date.today().isoformat(),
    )


@app.route("/add", methods=["POST"])
def add():
    """フォームから送られた記録を1件追加する。"""
    entries = load_entries()

    # 金額は数字に変換。おかしな値なら追加せずトップに戻す
    try:
        amount = int(request.form.get("amount", ""))
    except ValueError:
        return redirect(url_for("index"))
    if amount <= 0:
        return redirect(url_for("index"))

    # idは「今ある最大id + 1」。空なら1から
    next_id = max((e["id"] for e in entries), default=0) + 1

    entries.append({
        "id": next_id,
        "date": request.form.get("date") or date.today().isoformat(),
        "type": "income" if request.form.get("type") == "income" else "expense",
        "category": request.form.get("category", "その他"),
        "amount": amount,
        "memo": request.form.get("memo", "").strip(),
    })
    save_entries(entries)
    return redirect(url_for("index"))


@app.route("/delete/<int:entry_id>", methods=["POST"])
def delete(entry_id):
    """指定したidの記録を削除する。"""
    entries = load_entries()
    entries = [e for e in entries if e["id"] != entry_id]
    save_entries(entries)
    return redirect(url_for("index"))


if __name__ == "__main__":
    # ローカル実行用。Renderではgunicornが起動するのでここは通らない。
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
