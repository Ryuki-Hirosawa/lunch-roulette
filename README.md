# 今日の昼食ルーレット

予算に合った昼食候補をランダムに選ぶWebアプリです。  
料理名と目安価格を登録し、予算スライダーで上限金額を指定してルーレットを回せます。

## 作成目的

昼食を決める際に、複数の候補から選べず迷うことがあります。

このアプリは、登録した候補から予算以下の料理を絞り込み、ランダムに1件を選ぶことで、昼食選びを支援することを目的としています。

## 主な機能

- 昼食候補のランダム抽選
- 予算スライダーによる上限金額の設定
- 予算以下の候補だけを対象とした抽選
- 料理名と目安価格の登録
- 登録済み候補の一覧表示
- 候補の削除
- SQLiteによるデータ保存
- 条件に合う候補がない場合の案内
- スマートフォン画面への対応
- Docker Composeによる起動

## 使用技術

- Python 3.12
- Flask 3.1
- SQLite
- HTML
- CSS
- JavaScript
- Docker
- Docker Compose

## 起動方法

### 1. リポジトリを取得する

SSHを使用する場合：

```bash
git clone git@github.com:Ryuki-Hirosawa/lunch-roulette.git
cd lunch-roulette
```

HTTPSを使用する場合：

```bash
git clone https://github.com/Ryuki-Hirosawa/lunch-roulette.git
cd lunch-roulette
```

### 2. Dockerコンテナを起動する

```bash
docker compose up --build
```

バックグラウンドで起動する場合：

```bash
docker compose up -d --build
```

### 3. ブラウザで開く

```text
http://localhost:5000
```

## 停止方法

通常起動の場合は、ターミナルで `Ctrl+C` を押します。

バックグラウンドで起動している場合：

```bash
docker compose down
```

## 操作方法

### 昼食を抽選する

1. スライダーで予算上限を設定します。
2. 「ルーレットを回す」を押します。
3. 予算以下の候補から1件がランダムに選ばれます。
4. 選ばれた料理名と目安価格が表示されます。

### 候補を追加する

1. 料理名を入力します。
2. 目安価格を円単位で入力します。
3. 「追加」を押します。

同じ料理名は重複して登録されません。

### 候補を削除する

候補一覧で、削除したい料理の「削除」を押します。

## データベース

SQLiteを使用して候補を保存しています。

```sql
CREATE TABLE foods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    price INTEGER NOT NULL DEFAULT 1000
);
```

予算以下の候補は、次のSQLで取得します。

```sql
SELECT id, name, price
FROM foods
WHERE price <= ?
ORDER BY id;
```

候補を追加するSQL：

```sql
INSERT OR IGNORE INTO foods (name, price)
VALUES (?, ?);
```

候補を削除するSQL：

```sql
DELETE FROM foods
WHERE id = ?;
```

データベースファイルは次の場所に保存されます。

```text
data/lunch.db
```

データベースファイルはGitHubへ登録せず、アプリの初回起動時に自動作成されます。

## ディレクトリ構成

```text
lunch-roulette/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
├── static/
│   └── style.css
├── templates/
│   └── index.html
└── data/
    └── lunch.db
```

## 工夫した点

- 料理名と目安価格をセットで管理できるようにしました。
- スライダーを動かすと、予算がリアルタイムで表示されます。
- SQLのWHERE句を使い、予算以下の候補だけを抽選対象にしました。
- SQLではプレースホルダーを使用し、入力値を直接SQL文へ埋め込まないようにしました。
- SQLiteファイルをdataディレクトリへ保存し、Dockerを再起動してもデータが残るようにしました。
- 条件に合う候補がない場合は、エラーではなく案内を表示します。
- パソコンとスマートフォンの両方で利用しやすい画面にしました。

## 生成AIの利用

生成AIは、次の作業に利用しました。

- Webアプリ案の比較
- Flaskの基本構成の作成
- Dockerの設定
- SQLiteのテーブル設計
- SQL文の作成と確認
- HTMLとCSSの改善案の生成
- 不具合の原因調査
- READMEの構成整理

生成されたコードはそのまま提出せず、Docker上で実行し、抽選、登録、削除、価格による絞り込み、データ保存を手動で確認しました。

開発中には、HTMLタグの欠落、フォーム設定の誤り、SQLiteの行オブジェクトが画面へ表示される問題などが発生しました。画面表示、ログ、データベースの内容を確認しながら人間が修正しました。

## 今後の改善案

- カテゴリによる絞り込み
- 店名や場所の登録
- お気に入り機能
- 抽選履歴の保存
- 最近選ばれた候補の一時除外
- ルーレットアニメーション
- 非同期通信による画面更新なしの抽選
- 入力エラーや重複登録時のメッセージ表示

## 注意事項

登録されている価格は目安です。実際の販売価格とは異なる場合があります。

このアプリは学習目的で作成しました。
