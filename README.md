# RPSD Review Dashboard

基于提供的 `rpsd_review_data_dashboard.csv` 制作的 Streamlit dashboard，默认加载随项目保存的实际 CSV 副本 `data/reviews.csv`。不使用之前的合成数据，也不重新运行情感或严重程度模型。

## 打开与启动

本次预览地址：<http://127.0.0.1:8502>。

以后可双击本目录的 `start.command`：它优先使用本项目虚拟环境，其次使用桌面旧项目 `clinic-dashboard/.venv`；若两者均不存在，会创建本项目的虚拟环境并安装依赖。若 8502 已有本项目运行，直接打开浏览器中的地址即可。

也可在终端进入本目录运行：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

请保留终端运行。按 Control+C 停止。默认只监听本机地址。

## 功能

当前为单一 **Reviews dashboard**。使用深蓝色页面底色、浅色内容卡片和更大的界面字体。正式 RPSD Logo 以 CSS 反白显示融入深色页头，与简洁的 Reviews Dashboard 标题并列；原图片文件保持不变。筛选区为紧凑的一行，搭配评分卡、情感趋势、严重程度环形图、话题和评论记录卡片。品牌图片保存在 `assets/` 中。

- 顶部提供日期范围、搜索、来源、情感和严重程度筛选；More 中可筛选话题、回复、原始 insurance_period 标签和重复文本标记。
- 四张指标卡：评分、评论数量、正面情感比例、High 严重程度数量。
- 情感趋势：按月/季度/年查看评论数量、情感占比或现有 sentiment_score 的均值。
- 严重程度：环形图和对应分类计数；显示原始 severity_score 均值。
- 话题：多标签话题数量、负面数量、高严重程度数量。
- Review explorer：Cards / Table 两种视图。卡片每页六条，按最新日期排序；展开 Analysis details 查看完整 ID、置信度、回复、分类方法、全部话题和重复标记。
- Export filtered reviews 导出当前过滤后的原始 CSV 字段。
- 页面不显示 Connected CSV、上传入口或数据管理说明。后续更新数据时，替换项目中的 `data/reviews.csv` 并重新运行；文件变化时会自动重置筛选。

## 数据与口径

原始文件共有 **399** 条记录，日期从 **2009-02-12** 到 **2026-10-28**。Google 224 条，Yelp 175 条。默认使用全部数据。

- 直接读取 `sentiment_label`、`sentiment_score`、`severity_level`、`severity_score`；不根据星级推算或重新设置分数阈值。
- 情感：positive 286、neutral 34、negative 50，缺失 29。界面将标签首字母大写，缺失或未知标签显示为 Unclassified。
- 严重程度：none 298、mild 9、moderate 44、high 19，缺失 29。None 是已有分类，不等于缺失。
- 默认平均评分为 4.38。正面情感占比为 **286 / 370 = 77.3%**，分母只含有情感标签的记录；情感趋势里的占比则包括 Unclassified，分母是该时间桶内全部过滤后记录。
- 分数均值忽略缺失值；没有观测的时间桶保留空缺，不补零。severity_score 按原值展示，不把它解释为临床风险概率。
- 星级、情感标签、严重程度互相独立。高星记录可能带有 High 严重程度，dashboard 会保留这样的原始结果。
- `topic_*` 为多标签标记；一条评论可以归入多个话题，所以话题数量之和可能大于评论数。
- `owner_replied` 的缺失值显示为 Unknown，不当成“未回复”。
- 20 条记录带有 `duplicate_review_text` 标记，默认仍包含。勾选排除后剩 379 条；不自动删除或合并记录。
- CSV 没有评论原文、作者或评论链接，因此当前展示单条评论的元数据和分析结果，并提示原文未提供。以后新增 `review_text` 或 `text` 列，即可在详情中显示原文。
- CSV 导出保留原始字段与缺失标签，不导出内部辅助列。数值字段会转换为数字格式。
- CSV 只包含 RPSD；本版本聚焦 reviews，不用虚构数据补出竞品或 AI 排名。

## 验证

在已安装依赖的环境中运行：

```bash
python -m unittest -v test_analytics.py test_app.py
```

数据测试覆盖原始分数保留、缺失分类、日期和组合筛选、趋势总数及分母、多标签话题、重复标记、CSV 导出和无效输入。Streamlit AppTest 覆盖卡片和表格视图、卡片分页、来源与严重程度筛选、空结果、重置、缺失分数趋势和日期范围。

主要文件：`app.py` 为界面，`analytics.py` 为加载与统计，`styles.css` 为蓝灰配色和自适应布局，`.streamlit/config.toml` 为主题。
