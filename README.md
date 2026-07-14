# かんたん家計簿

Python (Flask) で作った、シンプルな家計簿Webアプリです。
データベースは使わず、`data.json` に記録を保存します。

## 機能
- 収入・支出の記録（日付・種類・カテゴリ・金額・メモ）
- 収入 / 支出 / 残高の合計表示
- 記録の削除

## 使っているもの
- Python 3
- Flask（Webフレームワーク）
- gunicorn（本番サーバー / Render用）

## ローカルで動かす

```bash
# 1. 必要なパッケージを入れる
pip install -r requirements.txt

# 2. アプリを起動
python app.py
```

起動したら、ブラウザで http://localhost:5000 を開きます。

## Render で公開する

1. このフォルダを GitHub にプッシュする
2. Render で「New +」→「Web Service」を選び、そのリポジトリを連携
3. 設定を以下のようにする
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
4. 「Create Web Service」で公開完了

> メモ: Render の無料プランはファイルが再起動時にリセットされることがあります。
> 課題としての動作確認には十分ですが、記録を永続化したい場合はDBの利用を検討してください。

## ファイル構成

```
kakeibo-web/
├── app.py              # アプリ本体
├── data.json           # 記録の保存先（自動で更新される）
├── requirements.txt    # 必要なパッケージ
├── Procfile            # Render起動用
├── templates/
│   └── index.html      # 画面
└── static/
    └── style.css       # デザイン
```
