# 🎬 ShopStream Intelligence
## ショッパブル動画配信プラットフォーム - 統合監視・最適化システム

> Gemini Live / Google Lens を活用したAI物体認識と、Elasticsearchによるリアルタイム分析で、「視聴からインスピレーション→購入」を最短化するショッパブル動画配信の統合監視システム

---

## 🎯 プロジェクト概要

動画視聴中にAIが商品を自動検出し、視聴者がワンタップで購入できる**ショッパブル動画配信プラットフォーム**の監視・分析基盤です。

### 解決する課題
- AI物体認識（Gemini Live / Google Lens）のレイテンシ・精度をリアルタイム監視
- 視聴→インタラクション→購入のコンバージョンファネルを可視化
- ZOZOTOWN / メルカリ / Uber Eats等の外部APIスクレイピングの健全性監視
- クリエイター別収益・コミッションのリアルタイム追跡

---

## 🏗️ システム構成

```
ユーザー（視聴者）
    ↓
動画プレイヤー（ショッパブル機能）
    ├─ Gemini Live API（物体認識）
    ├─ Google Lens API（ビジュアル検索）
    └─ 外部EC API（ZOZOTOWN / メルカリ / Uber Eats）
    ↓
Elasticsearch（データ収集・分析）
    ↓
Kibana（ダッシュボード・可視化）
    ├─ 統合監視ダッシュボード
    ├─ コンバージョンファネル分析
    ├─ AI検出パフォーマンス詳細分析
    └─ クリエイター収益ダッシュボード
```

---

## 📊 データインデックス構成

| インデックス名 | 説明 | 主要フィールド |
|--------------|------|--------------|
| `video-playback-metrics` | 動画再生パフォーマンス | startup_time_ms, buffer_events, completion_rate |
| `shoppable-interactions` | ショッパブル機能のインタラクション | detection.method, detection.confidence, user.action |
| `ai-detection-performance` | Gemini Live / Google Lens API性能 | api.service, api.latency_ms, detection.confidence_avg |
| `external-api-scraping` | 外部ECサイトスクレイピング | api.target, scraping.success, rate_limit.hit |
| `commerce-transactions` | 購買トランザクション | transaction.status, transaction.amount, commerce.platform |
| `revenue-attribution` | クリエイター収益アトリビューション | revenue.commission_amount, attribution.touchpoint |

---

## 🚀 セットアップ手順

### 1. 前提条件
- Python 3.8+
- Elasticsearch 8.x
- Kibana 8.x（Elastic Cloud推奨）

### 2. サンプルデータ生成

```bash
# リポジトリをクローン
git clone https://github.com/YOUR_USERNAME/shopstream-intelligence.git
cd shopstream-intelligence

# 依存関係インストール
pip install elasticsearch

# サンプルデータ生成
python generate_sample_data.py
```

### 3. Elasticsearchにインデックス作成

Kibana Dev Toolsで `mappings/index_mappings.txt` の内容を実行してください。

### 4. データインポート

```bash
# Bulk APIでデータインポート
curl -X POST "https://YOUR_ES_URL/_bulk" \
  -H "Content-Type: application/x-ndjson" \
  --data-binary @sample_data/bulk_import.ndjson
```

---

## 📁 ファイル構成

```
shopstream-intelligence/
├── README.md
├── generate_sample_data.py      # サンプルデータ生成スクリプト
├── mappings/
│   └── index_mappings.txt       # Elasticsearchインデックスマッピング定義
├── sample_data/
│   ├── video_playback_metrics.json
│   ├── shoppable_interactions.json
│   ├── ai_detection_performance.json
│   ├── external_api_scraping.json
│   ├── commerce_transactions.json
│   ├── revenue_attribution.json
│   └── bulk_import.ndjson
└── dashboards/
    └── README.md                # ダッシュボード説明
```

---

## 📈 主要メトリクス

### 動画パフォーマンス
- 平均起動時間: ~850ms
- 平均バッファリング回数: ~1.2回
- 平均視聴完了率: ~83%

### AI検出パフォーマンス
- Gemini Live 平均レイテンシ: ~110ms
- Google Lens 平均レイテンシ: ~162ms
- 平均信頼度スコア: ~0.92

### コンバージョン
- 視聴→インタラクション率: ~50%
- インタラクション→購入率: ~87%
- 平均コンバージョン時間: ~75秒

---

## 🛠️ 技術スタック

| 技術 | 用途 |
|------|------|
| **Elasticsearch** | データ収集・検索・分析 |
| **Kibana** | ダッシュボード・可視化 |
| **ES|QL** | データ分析クエリ |
| **Gemini Live API** | リアルタイム物体認識 |
| **Google Lens API** | ビジュアル検索 |
| **Python** | サンプルデータ生成 |

---

## 🏆 ハッカソン情報

- **イベント**: Findy Hackathon
- **タグ**: `findy_hackathon`
- **チーム**: ShopStream Intelligence

---

## 📄 ライセンス

MIT License
