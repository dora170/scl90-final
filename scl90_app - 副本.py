import streamlit as st, pandas as pd, datetime
# ===== 新增：内存存储 =====
if 'answers' not in st.session_state:
    st.session_state.answers = {}
if 'total' not in st.session_state:
    st.session_state.total = 0
import streamlit as st
import pandas as pd

st.title("SCL-90 心理自测")

questions = [
    "1. 头痛",
    "2. 神经过敏，心中不踏实",
    "3. 头脑中有不必要的想法或字句盘旋",
    "4. 头昏或昏倒",
    "5. 对异性的兴趣减退",
    "6. 对旁人责备求全",
    "7. 感到别人能控制您的思想",
    "8. 责怪别人制造麻烦",
    "9. 忘记性大",
    "10. 担心自己的衣饰整齐及仪态的端正",
    "11. 容易烦恼和激动",
    "12. 胸痛",
    "13. 害怕空旷的场所或街道",
    "14. 感到自己的精力下降，活动减慢",
    "15. 想结束自己的生命",
    "16. 听到旁人听不到的声音",
    "17. 发抖",
    "18. 感到大多数人都不可信任",
    "19. 胃口不好",
    "20. 容易哭泣",
    "21. 同异性相处时感到害羞不自在",
    "22. 感到受骗，中了圈套或有人想抓住您",
    "23. 无缘无故地突然感到害怕",
    "24. 自己不能控制地大发脾气",
    "25. 怕单独出门",
    "26. 经常责怪自己",
    "27. 腰痛",
    "28. 感到难以完成任务",
    "29. 感到孤独",
    "30. 感到苦闷",
    "31. 过分担忧",
    "32. 对事物不感兴趣",
    "33. 感到害怕",
    "34. 你的感情容易受到伤害",
    "35. 旁人能知道你的私下想法",
    "36. 感到别人不理解您，不同情您",
    "37. 感到人们对您不友好，不喜欢您",
    "38. 做事必须做得很慢以保证做得正确",
    "39. 心跳得很厉害",
    "40. 恶心或胃部不舒服",
    "41. 感到比不上他人",
    "42. 肌肉酸痛",
    "43. 感到有人在监视您，谈论您",
    "44. 难以入睡",
    "45. 做事必须反复检查",
    "46. 难以作出决定",
    "47. 怕乘电车、公共汽车、地铁或火车",
    "48. 呼吸有困难",
    "49. 一阵阵发冷或发热",
    "50. 因为感到害怕而避开某些东西、场合或活动",
    "51. 脑子变空了",
    "52. 身体发麻或刺痛",
    "53. 喉咙有梗塞感",
    "54. 感到前途没有希望",
    "55. 不能集中注意",
    "56. 感到身体的某一部分软弱无力",
    "57. 感到紧张或容易紧张",
    "58. 感到手或脚发重",
    "59. 想到死亡的事",
    "60. 吃得太多",
    "61. 当别人看着您或谈论您时感到不自在",
    "62. 有一些不属于您自己的想法",
    "63. 有想打人或伤害他人的冲动",
    "64. 醒得太早",
    "65. 必须反复洗手、点数目或触摸某些东西",
    "66. 睡得不稳不深",
    "67. 有想摔坏或破坏东西的冲动",
    "68. 有一些别人没有的想法或概念",
    "69. 感到对别人神经过敏",
    "70. 在商店或电影院等人多的地方感到不自在",
    "71. 感到做任何事情都很困难",
    "72. 一阵阵恐惧或惊恐",
    "73. 感到在公共场合吃东西很不舒服",
    "74. 经常与人争论",
    "75. 单独一人时神经很紧张",
    "76. 别人对您的成绩没有作出恰当的评价",
    "77. 即使和别人在一起也感到孤单",
    "78. 感到坐立不安心神不定",
    "79. 感到自己没有什么价值",
    "80. 感到熟悉的东西变成陌生或不像是真的",
    "81. 大叫或摔东西",
    "82. 害怕会在公共场合昏倒",
    "83. 感到别人想占您的便宜",
    "84. 为一些有关‘性’的想法而很苦恼",
    "85. 您认为应该因为自己的过错而受到惩罚",
    "86. 感到要赶快把事情做完",
    "87. 感到自己的身体有严重问题",
    "88. 从未感到和其他人很亲近",
    "89. 感到自己有罪",
    "90. 感到自己的脑子有毛病"
]

options = ["没有", "很轻", "中等", "偏重", "严重"]
scores = [0, 1, 2, 3, 4]

answers = {}
for q in questions:
    answers[q] = st.radio(q, options, horizontal=True, key=q)

if st.button("提交"):
    total = sum(scores[options.index(answers[q])] for q in questions)
    st.success(f"你的总分是：{total} 分")
    df = pd.DataFrame([answers])
    df["总分"] = total
    df.to_csv("answers.csv", index=False, mode='a', header=not pd.io.common.file_exists("answers.csv"))
    st.info("结果已保存到 answers.csv")
    # ===== 把数据写进内存 =====
    st.session_state.answers = answers.copy()
    st.session_state.total   = total
    # ===== 详细报告下载 =====
        if st.button("生成详细 PDF 报告"):
        if st.session_state.answers:          # 有数据才生成
            pdf_path = make_pdf_report(st.session_state.total, st.session_state.answers)
            with open(pdf_path, "rb") as f:
                st.download_button("📥 下载详细报告", data=f, file_name=pdf_path, mime="application/pdf")
        else:
            st.warning("请先提交问卷，再生成报告！")
        with open(pdf_path, "rb") as f:
            st.download_button(
                label="📥 下载详细报告",
                data=f,
                file_name=pdf_path,
                mime="application/pdf"
            )
        st.caption("下载后截图发我，帮你解读！")
    st.write("---")   # 分隔线
    st.info("若报告对你有帮助，可扫码打赏 9.9 元，支持我们继续优化！")
    st.image("pay9_9.jpg", width=200)
# ========== PDF 报告生成 ==========
from docx import Document
from docx2pdf import convert
import os, datetime

def make_pdf_report(total, answers, user_id=""):
    doc = Document()
    doc.add_heading('SCL-90 详细报告', 0)
    doc.add_paragraph(f'生成时间：{datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}')
    doc.add_paragraph(f'总分：{total} 分')

    factors = {
        "躯体化": [1, 4, 12, 27, 40, 42, 48, 49, 52, 53, 56, 58],
        "强迫": [3, 9, 10, 28, 38, 45, 46, 51, 55, 65],
        "人际敏感": [6, 21, 34, 36, 37, 41, 61, 69, 73],
        "抑郁": [5, 14, 15, 20, 22, 26, 29, 30, 31, 32, 54, 71, 79],
        "焦虑": [2, 17, 23, 33, 39, 57, 72, 78, 80, 86]
    }
    doc.add_heading('各因子得分', level=1)
    for name, idx in factors.items():
        score = sum([int(answers[questions[i-1]]) for i in idx if i <= len(questions)])
        doc.add_paragraph(f'{name}：{score} 分', style='List Bullet')

    if total < 30:
        interpret = "整体心理状态良好，继续保持！"
    elif total < 60:
        interpret = "有轻度不适，建议适当放松、运动，必要时与朋友倾诉。"
    else:
        interpret = "感到明显困扰，建议寻求学校心理中心或专业帮助。"
    doc.add_heading('结果解读', level=1)
    doc.add_paragraph(interpret)
    doc.add_heading('自助建议', level=1)
    doc.add_paragraph('1. 每天 30 min 有氧运动\n2. 睡前 10 min 呼吸放松\n3. 记录 3 件今日小确幸\n4. 若 2 周无改善，请联系校心理中心')
    doc.add_paragraph('---')
    doc.add_paragraph('本报告由系统自动生成，仅供参考，不能替代专业诊断。')
    doc.add_paragraph('如遇紧急情况，请拨打 400-161-9995（24h）或联系本校心理中心。')

    filename = f"report_{user_id or datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
    doc.save(f"{filename}.docx")
    convert(f"{filename}.docx")
    return f"{filename}.pdf"