import streamlit as st
import pandas as pd

st.title("NeoTCR Off-Target Toxicity Screener")
st.write("連携: RNA-seq DEG解析アプリ (正常組織発現DB)")

tcr_seq = st.text_input("TCR CDR3 Sequence", "CASSLVGGTEAFF")

if st.button("リスクスクリーニング"):
    st.write(f"入力配列: {tcr_seq}")
    # Mock database logic
    risk_db = pd.DataFrame({
        "Tissue": ["Heart", "Lung", "Liver", "Brain"],
        "Similar Peptide Match": ["Low", "High", "Low", "Medium"],
        "Risk Score": [10, 85, 5, 45]
    })
    
    st.dataframe(risk_db)
    
    if risk_db["Risk Score"].max() > 80:
        st.error("重大なオフターゲット毒性リスク（肺）が予測されます。配列の再設計を推奨します。")
    else:
        st.success("重大なオフターゲット毒性は予測されません。")
