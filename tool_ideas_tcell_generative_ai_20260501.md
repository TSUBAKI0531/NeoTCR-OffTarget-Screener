# 研究ツール案: T細胞×生成AI (2026-05-01)

## 提案ツール案（3選）
### 1. NeoTCR Off-Target Toxicity Screener (ネオTCR交差反応性スクリーナー) 【最有力】
- **解決課題**: 生成AIでデザインされたTCRが、正常組織の高発現自己ペプチドと交差反応するオフターゲット毒性リスクの予測。
- **実装コスト**: 中
- **ポートフォリオ連携**: `RNA-seq DEG解析アプリ` の正常組織発現データベースと連携し、交差反応リスクをスコア化。

### 2. Patient-specific Neoepitope to TCR Generator
- **ポートフォリオ連携**: 患者個別ゲノム解析パイプラインとの紐付け。

### 3. AlphaFold-Multimer TCR-pMHC Interface Viewer
- **ポートフォリオ連携**: `CRISPR Structural Pipeline` や Pymol API と連携した3D可視化。
