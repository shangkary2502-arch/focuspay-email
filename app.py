import streamlit as st
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# Page configuration
st.set_page_config(page_title="Bulk Email Sender", layout="wide")
st.title("📧 Bulk Email Sender")

# Initialize session history
if "history" not in st.session_state:
    st.session_state.history = []

# Navigation Tabs
tab1, tab2 = st.tabs(["📤 Upload & Send", "📜 Sending History"])

with tab1:
    st.subheader("Step 1: Upload Your Excel File")
    uploaded_file = st.file_uploader("Upload Excel File (.xlsx)", type=["xlsx", "xls"])

    if uploaded_file is not None:
        df = pd.read_excel(uploaded_file)
        st.success("Excel file loaded successfully!")
        
        with st.expander("Preview Uploaded Data"):
            st.dataframe(df.head())

        st.markdown("---")
        st.subheader("Step 2: Map Your Columns")

        col1, col2 = st.columns(2)

        with col1:
            name_col = st.selectbox(
                "Customer Name", 
                df.columns, 
                index=df.columns.get_loc("NAME") if "NAME" in df.columns else 0
            )
            balance_col = st.selectbox(
                "Balance Amount", 
                df.columns, 
                index=df.columns.get_loc("BALANCE") if "BALANCE" in df.columns else 0
            )
            creditor_col = st.selectbox(
                "Creditor", 
                df.columns, 
                index=df.columns.get_loc("CREDITOR") if "CREDITOR" in df.columns else 0
            )

        with col2:
            email_col = st.selectbox(
                "Customer Email", 
                df.columns, 
                index=df.columns.get_loc("CUSTOMER EMAIL") if "CUSTOMER EMAIL" in df.columns else 0
            )
            acc_num_col = st.selectbox(
                "Account Number", 
                df.columns, 
                index=df.columns.get_loc("ACCOUNT NUMBER") if "ACCOUNT NUMBER" in df.columns else 0
            )
            creditor_num_col = st.selectbox(
                "Creditor Number", 
                df.columns, 
                index=df.columns.get_loc("CREDITOR NUMBER") if "CREDITOR NUMBER" in df.columns else 0
            )

        st.markdown("---")
        st.subheader("Step 3: Enter Your Email Credentials")
        
        sender_email = st.text_input("Sender Email", value="shan@focuspaysb.com")
        sender_password = st.text_input("Webmail Password", type="password")

        if st.button("🚀 Send Emails Now", type="primary"):
            if not sender_email or not sender_password:
                st.error("Please enter both your email address and password.")
            else:
                progress_bar = st.progress(0)
                total_rows = len(df)

                for index, row in df.iterrows():
                    recipient = str(row[email_col]).strip()
                    cust_name = str(row[name_col])
                    acc_num = str(row[acc_num_col])
                    balance_val = str(row[balance_col])
                    creditor_name = str(row[creditor_col])
                    creditor_num = str(row[creditor_num_col])

                    # Custom Dual-Language Email Body
                    msg_body = f"""Important Notice: Account Status Update - Focuspay
Notification regarding your account - Focuspay

Attention Required to {recipient}
SEGERA: Makluman Baki Tertunggak & Status Rekod Kredit Anda


Dear {cust_name}
Email address: {recipient}
Account Number: {acc_num}
Balance in account: RM{balance_val}

We hope this email finds you well.

We would like to inform you that there is still an outstanding balance under your account no. {acc_num}.

Please be informed that Focuspay Sdn. Bhd. is the appointed debt recovery agency acting on behalf of {creditor_name} in relation to this account.

Our records indicate that your credit profile is currently reflected under CTOS, RAMCI and Experian due to the overdue status of this account.
We kindly request that you return our call urgently to discuss this matter and explore the available repayment options to resolve the outstanding balance.

Please contact:
Ms. Jasmine Ong at 016-555 8130

Please note that accounts with arrears exceeding 90 days has been placed under Special Attention Account status and reflected in CCRIS records, which may affect future loan or financing applications.
If you are unable to settle the full outstanding amount immediately, we welcome the opportunity to discuss a suitable monthly repayment arrangement.

For further assistance, you may also contact {creditor_name} at {creditor_num} for verification of balance outstanding.

We appreciate your prompt attention to this matter and look forward to hearing from you soon.

Regards,
Jasmine Ong
Focuspay Focus Sdn Bhd
No 71-A Jalan Jejaka 2 Taman Maluri 55100 Cheras Kuala Lumpur
Tel: 603-3319 9091
Mobile : 011-5758 3080
Email: jasmineong@focuspaysb.com

________________________________________________________________________________________________________________________________

Tuan/Puan/Cik {cust_name}
Alamat Emel: {recipient}
Nombor Akaun: {acc_num}

Salam sejahtera,

Kami ingin memaklumkan bahawa anda masih mempunyai baki pinjaman yang tertunggak bagi akaun no. {acc_num}.

Untuk makluman, Focuspay Sdn. Bhd. merupakan agensi perunding hutang yang dilantik untuk bertindak bagi pihak {creditor_name} berhubung akaun ini.

Berdasarkan rekod semasa, nama anda telah direkodkan di dalam CTOS, RAMCI dan Experian berikutan tunggakan akaun tersebut.

Sehubungan itu, kami memohon agar pihak tuan menghubungi kami dengan segera bagi membincangkan perkara ini serta pilihan penyelesaian yang bersesuaian.

Sila hubungi:
Ms. Jasmine Ong di talian 016-555 8130

Untuk makluman, akaun yang mempunyai tunggakan melebihi 90 hari telah diletakkan di bawah status Akaun Pemerhatian Khas dan direkodkan dalam CCRIS, yang boleh menjejaskan permohonan pinjaman atau pembiayaan pada masa hadapan.

Sekiranya tuan/puan tidak dapat menjelaskan keseluruhan baki tertunggak sekaligus, kami bersedia untuk berbincang mengenai pelan bayaran bulanan yang sesuai.

Untuk semakan lanjut, sila hubungi {creditor_name} di talian {creditor_num} untuk membuat pengesahan baki.

Kerjasama dan tindakan segera daripada pihak tuan amat dihargai.

Terima kasih."""

                    # Sending logic via cPanel SSL Port 465
                    try:
                        server = smtplib.SMTP_SSL('mail.focuspaysb.com', 465)
                        server.login(sender_email, sender_password)

                        msg = MIMEMultipart()
                        msg['From'] = sender_email
                        msg['To'] = recipient
                        msg['Subject'] = "SEGERA: Makluman Baki Tertunggak & Status Rekod Kredit Anda - Focuspay"
                        msg.attach(MIMEText(msg_body, 'plain'))

                        server.send_message(msg)
                        server.quit()
                        status = "Success"

                    except Exception as e:
                        status = f"Failed: {str(e)}"

                    # Store in History Log
                    st.session_state.history.append({
                        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "Recipient": recipient,
                        "Name": cust_name,
                        "Account Number": acc_num,
                        "Balance": balance_val,
                        "Creditor": creditor_name,
                        "Creditor Number": creditor_num,
                        "Status": status
                    })

                    progress_bar.progress((index + 1) / total_rows)

                st.success("Done! All emails have been processed.")

with tab2:
    st.subheader("Sent Email History Log")
    if len(st.session_state.history) > 0:
        st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)
    else:
        st.info("No email history recorded yet.")
