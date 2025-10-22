import streamlit as st
import pandas as pd
import datetime
import os
import base64
from io import BytesIO

# ========== PDF 报告生成函数（必须放在最前面！） ==========
def make_pdf_report(total_score, answers):
    """
    生成SCL-90 PDF报告 - 完整版本
    """
    try:
        # 创建报告内容
        timestamp = datetime.datetime.now().strftime("%Y年%m月%d日 %H:%M")
        
        report_content = f"""
        SCL-90 心理健康测评详细报告
        {'=' * 50}
        
        基本信息：
        • 报告生成时间：{timestamp}
        • 测评总分：{total_score} 分
        • 题目数量：90题
        • 完成状态：已完成
        
        {'=' * 50}
        各因子维度得分分析：
        {'-' * 50}
        """
        
        # SCL-90 标准因子分类
        factors = {
            "躯体化": [1, 4, 12, 27, 40, 42, 48, 49, 52, 53, 56, 58],
            "强迫症状": [3, 9, 10, 28, 38, 45, 46, 51, 55, 65],
            "人际关系敏感": [6, 21, 34, 36, 37, 41, 61, 69, 73],
            "抑郁": [5, 14, 15, 20, 22, 26, 29, 30, 31, 32, 54, 71, 79],
            "焦虑": [2, 17, 23, 33, 39, 57, 72, 78, 80, 86],
            "敌对": [11, 24, 63, 67, 74, 81],
            "恐怖": [13, 25, 47, 50, 70, 75, 82],
            "偏执": [8, 18, 43, 68, 76, 83],
            "精神病性": [7, 16, 35, 62, 77, 84, 85, 87, 88, 90],
            "其他": [19, 44, 59, 60, 64, 66, 89]
        }
        
        # 完整的90个问题列表（函数内部也需要定义）
        questions = [
            "1. 头痛", "2. 神经过敏，心中不踏实", "3. 头脑中有不必要的想法或字句盘旋",
            "4. 头昏或昏倒", "5. 对异性的兴趣减退", "6. 对旁人责备求全",
            "7. 感到别人能控制您的思想", "8. 责怪别人制造麻烦", "9. 忘记性大",
            "10. 担心自己的衣饰整齐及仪态的端正", "11. 容易烦恼和激动", "12. 胸痛",
            "13. 害怕空旷的场所或街道", "14. 感到自己的精力下降，活动减慢", "15. 想结束自己的生命",
            "16. 听到旁人听不到的声音", "17. 发抖", "18. 感到大多数人都不可信任",
            "19. 胃口不好", "20. 容易哭泣", "21. 同异性相处时感到害羞不自在",
            "22. 感到受骗，中了圈套或有人想抓住您", "23. 无缘无故地突然感到害怕", "24. 自己不能控制地大发脾气",
            "25. 怕单独出门", "26. 经常责怪自己", "27. 腰痛", "28. 感到难以完成任务",
            "29. 感到孤独", "30. 感到苦闷", "31. 过分担忧", "32. 对事物不感兴趣",
            "33. 感到害怕", "34. 你的感情容易受到伤害", "35. 旁人能知道你的私下想法",
            "36. 感到别人不理解您，不同情您", "37. 感到人们对您不友好，不喜欢您", "38. 做事必须做得很慢以保证做得正确",
            "39. 心跳得很厉害", "40. 恶心或胃部不舒服", "41. 感到比不上他人", "42. 肌肉酸痛",
            "43. 感到有人在监视您，谈论您", "44. 难以入睡", "45. 做事必须反复检查", "46. 难以作出决定",
            "47. 怕乘电车、公共汽车、地铁或火车", "48. 呼吸有困难", "49. 一阵阵发冷或发热",
            "50. 因为感到害怕而避开某些东西、场合或活动", "51. 脑子变空了", "52. 身体发麻或刺痛",
            "53. 喉咙有梗塞感", "54. 感到前途没有希望", "55. 不能集中注意", "56. 感到身体的某一部分软弱无力",
            "57. 感到紧张或容易紧张", "58. 感到手或脚发重", "59. 想到死亡的事", "60. 吃得太多",
            "61. 当别人看着您或谈论您时感到不自在", "62. 有一些不属于您自己的想法", "63. 有想打人或伤害他人的冲动",
            "64. 醒得太早", "65. 必须反复洗手、点数目或触摸某些东西", "66. 睡得不稳不深",
            "67. 有想摔坏或破坏东西的冲动", "68. 有一些别人没有的想法或概念", "69. 感到对别人神经过敏",
            "70. 在商店或电影院等人多的地方感到不自在", "71. 感到做任何事情都很困难", "72. 一阵阵恐惧或惊恐",
            "73. 感到在公共场合吃东西很不舒服", "74. 经常与人争论", "75. 单独一人时神经很紧张",
            "76. 别人对您的成绩没有作出恰当的评价", "77. 即使和别人在一起也感到孤单", "78. 感到坐立不安心神不定",
            "79. 感到自己没有什么价值", "80. 感到熟悉的东西变成陌生或不像是真的", "81. 大叫或摔东西",
            "82. 害怕会在公共场合昏倒", "83. 感到别人想占您的便宜", "84. 为一些有关'性'的想法而很苦恼",
            "85. 您认为应该因为自己的过错而受到惩罚", "86. 感到要赶快把事情做完", "87. 感到自己的身体有严重问题",
            "88. 从未感到和其他人很亲近", "89. 感到自己有罪", "90. 感到自己的脑子有毛病"
        ]
        
        options = ["没有", "很轻", "中等", "偏重", "严重"]
        scores = [0, 1, 2, 3, 4]
        
        # 计算各因子得分
        factor_scores = {}
        for factor_name, indices in factors.items():
            factor_total = 0
            for idx in indices:
                if idx <= len(questions):
                    question_text = questions[idx-1]
                    answer_text = answers.get(question_text, "没有")
                    score_value = scores[options.index(answer_text)]
                    factor_total += score_value
            
            factor_scores[factor_name] = factor_total
            report_content += f"\n【{factor_name}】: {factor_total}分"
        
        report_content += f"\n{'-' * 50}"
        
        # 专业结果解读
        report_content += f"\n\n专业结果解读："
        if total_score < 160:
            report_content += """
            您的SCL-90总分在正常范围内（<160分），表明当前心理状态总体良好。
            各因子得分均处于正常水平，没有明显的心理症状表现。
            """
        elif total_score < 200:
            report_content += """
            您的SCL-90总分显示存在轻度心理不适（160-199分）。
            建议关注压力管理，适当调整生活方式，如症状持续可寻求专业咨询。
            """
        else:
            report_content += """
            您的SCL-90总分显示存在明显心理困扰（≥200分）。
            建议尽快寻求专业心理咨询或到医院心理科进行详细评估。
            """
        
        # 个性化建议
        report_content += f"""
        
        个性化建议：
        1. 建立健康作息：每天保证7-8小时睡眠，固定作息时间
        2. 坚持体育锻炼：每周至少3次，每次30分钟有氧运动
        3. 学习放松技巧：深呼吸、正念冥想、渐进式肌肉放松
        4. 社会支持系统：与家人朋友保持良好沟通，建立支持网络
        5. 专业求助意识：如症状持续2周以上，请及时寻求专业帮助
        
        {'=' * 50}
        重要声明：
        本报告基于SCL-90自评量表生成，结果仅供参考，不能替代专业医疗诊断。
        如遇紧急情况，请立即寻求专业帮助。
        
        心理援助资源：
        • 全国心理援助热线：400-161-9995（24小时）
        • 希望24热线：400-161-9995
        • 北京心理危机干预中心：010-82951332
        
        报告生成系统：SCL-90心理健康测评平台
        生成时间：{timestamp}
        """
        
        # 创建文件名
        filename = f"SCL90_详细报告_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        return filename, report_content
        
    except Exception as e:
        st.error(f"生成报告时出现错误：{str(e)}")
        return None, None

# ===== 内存状态管理 =====
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'answers' not in st.session_state:
    st.session_state.answers = {}
if 'total' not in st.session_state:
    st.session_state.total = 0

# ===== 页面标题和配置 =====
st.set_page_config(
    page_title="SCL-90心理健康测评",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 SCL-90 心理健康自评量表")
st.markdown("---")

# ===== 完整的90个问题列表 =====
questions = [
    "1. 头痛", "2. 神经过敏，心中不踏实", "3. 头脑中有不必要的想法或字句盘旋",
    "4. 头昏或昏倒", "5. 对异性的兴趣减退", "6. 对旁人责备求全",
    "7. 感到别人能控制您的思想", "8. 责怪别人制造麻烦", "9. 忘记性大",
    "10. 担心自己的衣饰整齐及仪态的端正", "11. 容易烦恼和激动", "12. 胸痛",
    "13. 害怕空旷的场所或街道", "14. 感到自己的精力下降，活动减慢", "15. 想结束自己的生命",
    "16. 听到旁人听不到的声音", "17. 发抖", "18. 感到大多数人都不可信任",
    "19. 胃口不好", "20. 容易哭泣", "21. 同异性相处时感到害羞不自在",
    "22. 感到受骗，中了圈套或有人想抓住您", "23. 无缘无故地突然感到害怕", "24. 自己不能控制地大发脾气",
    "25. 怕单独出门", "26. 经常责怪自己", "27. 腰痛", "28. 感到难以完成任务",
    "29. 感到孤独", "30. 感到苦闷", "31. 过分担忧", "32. 对事物不感兴趣",
    "33. 感到害怕", "34. 你的感情容易受到伤害", "35. 旁人能知道你的私下想法",
    "36. 感到别人不理解您，不同情您", "37. 感到人们对您不友好，不喜欢您", "38. 做事必须做得很慢以保证做得正确",
    "39. 心跳得很厉害", "40. 恶心或胃部不舒服", "41. 感到比不上他人", "42. 肌肉酸痛",
    "43. 感到有人在监视您，谈论您", "44. 难以入睡", "45. 做事必须反复检查", "46. 难以作出决定",
    "47. 怕乘电车、公共汽车、地铁或火车", "48. 呼吸有困难", "49. 一阵阵发冷或发热",
    "50. 因为感到害怕而避开某些东西、场合或活动", "51. 脑子变空了", "52. 身体发麻或刺痛",
    "53. 喉咙有梗塞感", "54. 感到前途没有希望", "55. 不能集中注意", "56. 感到身体的某一部分软弱无力",
    "57. 感到紧张或容易紧张", "58. 感到手或脚发重", "59. 想到死亡的事", "60. 吃得太多",
    "61. 当别人看着您或谈论您时感到不自在", "62. 有一些不属于您自己的想法", "63. 有想打人或伤害他人的冲动",
    "64. 醒得太早", "65. 必须反复洗手、点数目或触摸某些东西", "66. 睡得不稳不深",
    "67. 有想摔坏或破坏东西的冲动", "68. 有一些别人没有的想法或概念", "69. 感到对别人神经过敏",
    "70. 在商店或电影院等人多的地方感到不自在", "71. 感到做任何事情都很困难", "72. 一阵阵恐惧或惊恐",
    "73. 感到在公共场合吃东西很不舒服", "74. 经常与人争论", "75. 单独一人时神经很紧张",
    "76. 别人对您的成绩没有作出恰当的评价", "77. 即使和别人在一起也感到孤单", "78. 感到坐立不安心神不定",
    "79. 感到自己没有什么价值", "80. 感到熟悉的东西变成陌生或不像是真的", "81. 大叫或摔东西",
    "82. 害怕会在公共场合昏倒", "83. 感到别人想占您的便宜", "84. 为一些有关'性'的想法而很苦恼",
    "85. 您认为应该因为自己的过错而受到惩罚", "86. 感到要赶快把事情做完", "87. 感到自己的身体有严重问题",
    "88. 从未感到和其他人很亲近", "89. 感到自己有罪", "90. 感到自己的脑子有毛病"
]

options = ["没有", "很轻", "中等", "偏重", "严重"]
scores = [0, 1, 2, 3, 4]

# ===== 第1步：填写问卷（显示所有90个问题） =====
if st.session_state.step == 1:
    st.header("📝 请根据最近一周的感受选择相应选项")
    st.info("请仔细阅读每个问题，根据最近一周内的实际感受选择最符合的选项")
    
    # 使用容器显示所有问题
    answers = {}
    
    # 创建进度条
    progress_bar = st.progress(0)
    
    # 显示所有90个问题
    for i, question in enumerate(questions):
        # 更新进度
        progress_bar.progress((i + 1) / len(questions))
        
        st.write(f"**{question}**")
        answers[question] = st.radio(
            "",
            options,
            index=0,
            horizontal=True,
            key=f"q_{i}",
            label_visibility="collapsed"
        )
        
        # 在问题之间添加分隔线（最后一个问题后不添加）
        if i < len(questions) - 1:
            st.markdown("---")
    
    # 提交按钮
    if st.button("✅ 提交问卷", type="primary"):
        # 计算总分
        total_score = 0
        for question in questions:
            answer_text = answers.get(question, "没有")
            score_value = scores[options.index(answer_text)]
            total_score += score_value
        
        # 保存到session state
        st.session_state.answers = answers
        st.session_state.total = total_score
        
        # 保存到CSV文件
        try:
            csv_data = {
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total_score": total_score
            }
            
            # 添加每个问题的得分
            for i, question in enumerate(questions, 1):
                answer_text = answers.get(question, "没有")
                csv_data[f"q{i}"] = scores[options.index(answer_text)]
            
            df = pd.DataFrame([csv_data])
            csv_filename = "scl90_results.csv"
            file_exists = os.path.exists(csv_filename)
            
            df.to_csv(csv_filename, mode='a', header=not file_exists, index=False)
            
        except Exception as e:
            st.warning(f"数据保存警告：{str(e)}")
        
        st.session_state.step = 2
        st.rerun()

# ===== 第2步：显示结果 =====
elif st.session_state.step == 2:
    total_score = st.session_state.total
    answers = st.session_state.answers
    
    st.header("📊 测评结果")
    
    # 显示总分
    st.success(f"## 您的SCL-90总分是：{total_score} 分")
    
    # 专业结果解读
    st.subheader("🔍 专业解读")
    if total_score < 160:
        st.info("""
        **心理状态良好** 🔵
        - 总分在正常范围内（<160分）
        - 各因子得分处于正常水平
        - 继续保持健康的生活方式
        """)
    elif total_score < 200:
        st.warning("""
        **轻度心理不适** 🟡
        - 总分显示存在轻度不适（160-199分）
        - 建议关注压力管理，适当调整
        - 如症状持续可寻求专业咨询
        """)
    else:
        st.error("""
        **明显心理困扰** 🔴
        - 总分显示存在明显困扰（≥200分）
        - 建议尽快寻求专业帮助
        - 可联系心理援助热线或专业机构
        """)
    
    st.markdown("---")
    
    # PDF报告生成（修复后的调用）
    st.subheader("📄 生成详细报告")
    
    if st.button("🖨️ 生成详细PDF报告", type="primary"):
        with st.spinner("正在生成专业报告，请稍候..."):
            # 调用修复后的函数（现在函数已正确定义）
            filename, report_content = make_pdf_report(total_score, answers)
            
            if report_content:
                st.success("✅ 专业报告生成成功！")
                
                # 显示报告预览
                with st.expander("📋 点击查看报告详细内容", expanded=True):
                    st.text_area(
                        "报告内容预览",
                        report_content,
                        height=400,
                        key="report_preview"
                    )
                
                # 下载按钮
                st.download_button(
                    label="📥 下载详细报告",
                    data=report_content.encode('utf-8'),
                    file_name=filename,
                    mime="text/plain",
                    help="下载后可另存为.txt或.pdf格式",
                    type="primary"
                )
                
                st.info("💡 提示：下载的文件包含完整的专业分析，建议保存参考")
            else:
                st.error("❌ 报告生成失败，请重试或联系技术支持")
    
    st.markdown("---")
    
    # 重新测试按钮
    if st.button("🔄 重新开始测试", type="secondary"):
        st.session_state.step = 1
        st.session_state.answers = {}
        st.session_state.total = 0
        st.rerun()

# ===== 页脚信息 =====
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <small>
        💡 温馨提示：本测试基于SCL-90标准量表，结果仅供参考<br>
        📞 心理援助热线：400-161-9995（24小时）| 如有紧急情况请及时寻求专业帮助
    </small>
</div>
""", unsafe_allow_html=True)
# ===== 侧边栏信息 =====
with st.sidebar:
    st.header("ℹ️ 使用说明")
    st.markdown("""
    **SCL-90量表说明：**
    - 90个题目，10个因子维度
    - 5级评分：0-4分
    - 临床分界：160分
    
    **测试流程：**
    1. 依次回答所有问题
    2. 提交后查看总分
    3. 生成详细报告
    4. 下载保存结果
    
    **注意事项：**
    - 根据最近一周的感受选择
    - 每个问题都要回答
    - 结果仅供参考
    """)
    
    st.markdown("---")
    st.markdown("**开发者：** 雨彤心理测量")
    st.markdown("**版本：** v3.0 完整版")