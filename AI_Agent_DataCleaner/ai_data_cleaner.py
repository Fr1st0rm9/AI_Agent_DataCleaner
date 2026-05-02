import os
import pandas as pd
from fpdf import FPDF
import smtplib
from email.message import EmailMessage
from datetime import datetime

# --- 配置 ---
INPUT_DIR = "input_data"
OUTPUT_DIR = "output_report"
EMAIL_SENDER = "your_email@example.com"
EMAIL_PASSWORD = "your_password"
EMAIL_RECEIVER = "team@example.com"

def clean_data(file_path):
    # 读取 CSV 文件
    df = pd.read_csv(file_path)
    # 简单清理: 去掉空行, 填充缺失值
    df = df.dropna(how='all')
    df = df.fillna("N/A")
    return df

def generate_report(df, output_path):
    # 将清理后的 DataFrame 生成 PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="自动生成数据报表", ln=1, align='C')
    pdf.cell(200, 10, txt=f"生成时间: {datetime.now()}", ln=2, align='C')
    pdf.ln(10)

    # 添加表格数据
    for i in range(len(df)):
        row_text = ", ".join([str(x) for x in df.iloc[i].values])
        pdf.multi_cell(0, 10, row_text)
    pdf.output(output_path)

def send_email(report_path):
    msg = EmailMessage()
    msg['Subject'] = "AI 自动生成报表"
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER
    msg.set_content("请查收今日自动生成的数据报表。")
    with open(report_path, 'rb') as f:
        file_data = f.read()
        file_name = os.path.basename(report_path)
    msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)
    # 发送邮件
    with smtplib.SMTP_SSL('smtp.example.com', 465) as smtp:
        smtp.login(EMAIL_SENDER, EMAIL_PASSWORD)
        smtp.send_message(msg)
    print(f"报表已发送: {report_path}")

def main():
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith('.csv')]
    for file in files:
        file_path = os.path.join(INPUT_DIR, file)
        df = clean_data(file_path)
        report_name = file.replace('.csv', '_report.pdf')
        report_path = os.path.join(OUTPUT_DIR, report_name)
        generate_report(df, report_path)
        send_email(report_path)

if __name__ == "__main__":
    main()
