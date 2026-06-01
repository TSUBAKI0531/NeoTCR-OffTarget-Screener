# NeoTCR OffTarget Screener

**テーマ**: T細胞×生成AI

## 概要

がん抗原（ネオアンチゲン）を標的とするTCR配列が、正常自己組織のpMHCと交差反応するオフターゲット毒性リスク（MAGE-A3様致死的毒性）を設計段階でスクリーニングするツールです。BioPythonで算出した物理化学的特性から標的pMHC結合親和性と自己pMHC交差反応リスクをシミュレーション算出します。結果はPass/Alert 2段階で判定し、安全性評価の一次スクリーニングを支援します。

## 入力

- アミノ酸配列（VH/VL または CDR3）
- 形式: FASTAまたはプレーンテキスト

## 出力

| スコア | 説明 |
|--------|------|
| Target pMHC binding affinity | 標的pMHC結合親和性スコア |
| Self-pMHC cross-reactivity risk | 自己pMHC交差反応リスクスコア |

判定: **Pass / Alert** 2段階（アラート閾値はサイドバーで調整可能）

## 使用技術

- Python
- Streamlit
- BioPython（ProteinAnalysis: MW / pI / Aromaticity / GRAVY 算出）

## ローカル起動方法

```bash
pip install -r requirements.txt
streamlit run app.py
```
