import logging
from typing import Tuple

import pandas as pd
import streamlit as st

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

_HIGH_RISK_THRESHOLD = 80
_MEDIUM_RISK_THRESHOLD = 40

_MOCK_RISK_DB = pd.DataFrame(
    {
        "Tissue": ["Heart", "Lung", "Liver", "Brain"],
        "Similar Peptide Match": ["Low", "High", "Low", "Medium"],
        "Risk Score": [10, 85, 5, 45],
    }
)


def screen_tcr(cdr3_seq: str) -> pd.DataFrame:
    """TCR CDR3配列に対して正常組織への交差反応リスクをスクリーニングする。

    現実装はモックデータベースを使用する。実運用時は実際のペプチドデータベース
    （IEDB 等）との類似性計算に置き換えること。

    Args:
        cdr3_seq: TCR CDR3アミノ酸配列（一文字表記）。

    Returns:
        "Tissue", "Similar Peptide Match", "Risk Score" 列を持つDataFrame。

    Raises:
        ValueError: CDR3配列が空の場合。
    """
    cleaned = cdr3_seq.strip().upper()
    if not cleaned:
        raise ValueError("CDR3配列が空です。有効な配列を入力してください。")

    logger.info("スクリーニング開始: CDR3=%s", cleaned)
    risk_db = _MOCK_RISK_DB.copy()
    logger.info(
        "スクリーニング完了: 最大リスクスコア=%d (組織: %s)",
        risk_db["Risk Score"].max(),
        risk_db.loc[risk_db["Risk Score"].idxmax(), "Tissue"],
    )
    return risk_db


def assess_toxicity_risk(risk_db: pd.DataFrame) -> Tuple[str, str]:
    """スクリーニング結果から毒性リスクレベルを判定する。

    Args:
        risk_db: screen_tcr() が返すDataFrame。"Risk Score" 列が必須。

    Returns:
        (リスクメッセージ, リスクレベル) のタプル。
        リスクレベルは "high", "medium", "low" のいずれか。
    """
    max_score = risk_db["Risk Score"].max()
    high_risk_tissue = risk_db.loc[risk_db["Risk Score"].idxmax(), "Tissue"]

    if max_score > _HIGH_RISK_THRESHOLD:
        msg = (
            f"⚠ 重大なオフターゲット毒性リスク（{high_risk_tissue}、スコア={max_score}）が"
            " 予測されます。配列の再設計を推奨します。"
        )
        logger.warning("高リスク判定: %s Score=%d", high_risk_tissue, max_score)
        return msg, "high"
    elif max_score > _MEDIUM_RISK_THRESHOLD:
        msg = (
            f"注意: 中程度のオフターゲットリスク（{high_risk_tissue}、スコア={max_score}）が"
            " 検出されました。追加の in vitro 評価を推奨します。"
        )
        logger.warning("中リスク判定: %s Score=%d", high_risk_tissue, max_score)
        return msg, "medium"
    else:
        msg = f"重大なオフターゲット毒性は予測されません（最大スコア={max_score}）。"
        logger.info("低リスク判定: 最大スコア=%d", max_score)
        return msg, "low"


def main() -> None:
    """NeoTCR Off-Target Toxicity ScreenerのStreamlitアプリエントリポイント。"""
    st.title("NeoTCR Off-Target Toxicity Screener")
    st.write("連携: RNA-seq DEG解析アプリ (正常組織発現DB)")

    st.caption(
        f"リスク判定閾値: 高リスク > {_HIGH_RISK_THRESHOLD} /"
        f" 中リスク > {_MEDIUM_RISK_THRESHOLD}"
    )

    tcr_seq = st.text_input("TCR CDR3 Sequence", "CASSLVGGTEAFF")

    if st.button("リスクスクリーニング"):
        logger.info("スクリーニングボタンが押されました")

        try:
            risk_db = screen_tcr(tcr_seq)
        except ValueError as e:
            st.error(str(e))
            return

        st.subheader("スクリーニング対象配列")
        st.code(tcr_seq.strip().upper(), language=None)

        st.subheader("組織別リスクスコア")
        st.dataframe(risk_db, use_container_width=True)

        message, level = assess_toxicity_risk(risk_db)
        if level == "high":
            st.error(message)
        elif level == "medium":
            st.warning(message)
        else:
            st.success(message)


main()
