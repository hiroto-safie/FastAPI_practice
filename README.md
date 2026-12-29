# FastAPI_practice

FastAPI の学習用リポジトリです。題材として、会議室予約アプリ(API + 簡易画面)を実装しています。

## 会議室予約アプリ

ユーザー・会議室・予約の登録と一覧取得ができる REST API と、そこにデータを登録するための Streamlit 画面で構成されています。

```text
ブラウザ ──> Streamlit (app.py) ──HTTP──> FastAPI (sql_app) ──SQLAlchemy──> SQLite (sql_app.db)
```

| 役割 | 使用技術 |
| --- | --- |
| API | FastAPI / Uvicorn |
| バリデーション | Pydantic v2 |
| ORM / DB | SQLAlchemy / SQLite |
| 画面 | Streamlit |

### ディレクトリ構成

```text
meeting_room_reservation_api/
├── app.py            # Streamlit の登録画面
├── sql_app.db        # SQLite のデータベース
└── sql_app/
    ├── main.py       # FastAPI アプリとエンドポイント
    ├── crud.py       # DB の読み書き
    ├── models.py     # テーブル定義 (SQLAlchemy)
    ├── schemas.py    # リクエスト / レスポンスの型 (Pydantic)
    └── database.py   # DB 接続設定
```

## セットアップ

Python 3.11 で動作を確認しています。

```bash
git clone https://github.com/hiroto-safie/FastAPI_practice.git
cd FastAPI_practice

python -m venv .venv
.venv\Scripts\activate         # Windows
# source .venv/bin/activate    # macOS / Linux

pip install fastapi uvicorn sqlalchemy streamlit requests
```

## 起動方法

API と画面を、別々のターミナルで起動します。どちらも仮想環境を有効にしてから、`meeting_room_reservation_api` ディレクトリで実行してください。DB のパスが実行時のディレクトリからの相対パスなので、別の場所で API を起動すると、そこに新しい `sql_app.db` が作られます。

**1. API**

```bash
cd meeting_room_reservation_api
uvicorn sql_app.main:app --reload
```

**2. 画面**

```bash
cd meeting_room_reservation_api
streamlit run app.py
```

| URL | 内容 |
| --- | --- |
| http://127.0.0.1:8000/docs | API ドキュメント (Swagger UI)。ブラウザから API を試せます |
| http://localhost:8501 | Streamlit の登録画面 |

画面は `http://127.0.0.1:8000` の API に接続します。API のポートを変える場合は、`app.py` の `url` も変更してください。

## API

| メソッド | パス | 内容 | リクエストボディ |
| --- | --- | --- | --- |
| GET | `/users` | ユーザー一覧 | - |
| POST | `/users` | ユーザー登録 | `name` |
| GET | `/rooms` | 会議室一覧 | - |
| POST | `/rooms` | 会議室登録 | `room_name`, `capacity` |
| GET | `/bookings` | 予約一覧 | - |
| POST | `/bookings` | 予約登録 | `user_id`, `room_id`, `booked_num`, `start_datetime`, `end_datetime` |

- 一覧取得では、クエリパラメータ `skip`(既定値 0)と `limit`(既定値 100)で取得範囲を指定できます。
- `name` と `room_name` は 12 文字以内で、重複は登録できません。
- 各データの ID は自動で採番されます。

予約登録のリクエスト例:

```json
{
  "user_id": 1,
  "room_id": 1,
  "booked_num": 4,
  "start_datetime": "2030-01-15T10:00:00",
  "end_datetime": "2030-01-15T11:00:00"
}
```

## 現在の制限事項

- 予約時に、時間帯の重複、会議室の定員、開始と終了の前後関係、ユーザーや会議室の存在をチェックしていません。
- 登録済みの名前を再度登録すると、`500 Internal Server Error` になります。
- 予約画面ではユーザーと会議室を選べず、`user_id` と `room_id` にランダムな値が入ります。
- 更新・削除の API はありません。
