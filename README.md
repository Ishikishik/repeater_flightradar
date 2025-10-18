
---

# FlightRadar Display Server

このリポジトリは、[FlightRadarDisplay](https://github.com/Ishikishik/flightradardisplay) を **屋外（つまり ADS-B receiver と異なるネットワーク環境）** で動作させるためのサーバーコードです。

---

## 🛰 概要

`FlightRadarDisplay` は、[ADS-B receiver](https://www.flightradar24.com/share-your-data)（1090 MHz の信号を受信するアンテナ＋Raspberry Pi）から取得した航空機データを表示するための小型ディスプレイです。

通常、このシステムはローカルネットワーク上の以下の URL からデータを取得します：

```
http://<feed-system-ip>:8754/flights.json
```

しかし、このままでは **同一ネットワーク外** からアクセスできません。
そこで Flask サーバーと Cloudflare Tunnel を組み合わせ、どこからでも `flights.json` にアクセスできるようにします。

---

## 🔁 通信構成図

![通信構成図](https://github.com/user-attachments/assets/4a06857d-7a0a-41b7-9abd-190dee444b6a)
---

## ⚙️ 必要なもの

* Python 3.x
* Flask
* Cloudflare Tunnel（`cloudflared`）
* ドメイン
* `.env` ファイル（後述）

---

## 📂 ファイル構成

```
server.py     # メインの Flask サーバー
.env          # ローカル環境設定（手動作成）
README.md     # このファイル
```

---

## 🧾 .env の作成

ルートディレクトリに `.env` ファイルを作成し、以下のように設定してください：

```
LOCAL_JSON_URL="http://100.x.x.x:8754/flights.json"
```

※ `100.x.x.x` には FlightRadarFeedSystem 側の **Tailscale IP** を入力します。

---

## 🚀 起動方法

1. 依存ライブラリをインストール：

   ```bash
   pip install flask python-dotenv requests
   ```

2. サーバーを起動：

   ```bash
   python server.py
   ```

3. 別のターミナルで Cloudflare Tunnel を開通：
---

## 🔒 セキュリティについて

初回アクセス時に Raspberry Pi 側でセキュリティ警告や許可要求が表示される場合があります。
その際は、指示に従ってアクセス許可を行ってください。

---

## 📘 参考リンク

* FlightRadarFeedSystem（公式）
  👉 [https://www.flightradar24.com/share-your-data](https://www.flightradar24.com/share-your-data)

* FlightRadarDisplay（開発者: カワウソ）
  👉 [https://github.com/Ishikishik/flightradardisplay](https://github.com/Ishikishik/flightradardisplay)


