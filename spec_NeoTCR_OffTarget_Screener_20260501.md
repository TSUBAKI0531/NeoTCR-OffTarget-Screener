# 仕様書: NeoTCR Off-Target Toxicity Screener

## 1. 概要
NeoTCR-Genなどで生成されたTCR配列に対して、正常組織ペプチドに対する交差反応リスクをIn silicoで事前評価するツール。

## 2. 主要機能
- TCR CDR3配列の入力
- 正常ペプチドデータベース（モック）との類似性ベースの交差反応リスク算出
- `RNA-seq DEG解析アプリ` を模した組織別発現リスクの可視化

## 3. 技術スタック
- Python, Streamlit, pandas, BioPython
