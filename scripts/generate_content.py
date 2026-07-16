from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'

foundation = {
    '数学基础': ['线性代数', '概率统计', '微积分', '最优化', '信息论'],
    '机器学习': ['监督学习', '无监督学习', '半监督学习', '自监督学习', '迁移学习', '多任务学习', '集成学习', '度量学习', '对比学习', '表示学习'],
    '深度学习': ['神经网络基础', '反向传播', '激活函数', '损失函数', '参数初始化', '归一化', '正则化', '优化器', '学习率策略', '数据增强', '混合精度训练', '分布式训练', '模型压缩'],
    '网络结构': ['CNN', 'RNN', 'LSTM 与 GRU', 'Attention', 'Transformer', 'Vision Transformer', 'Encoder-Decoder', 'Mixture of Experts', '状态空间模型', '多模态融合架构'],
    '表示与检索基础': ['Embedding', '相似度函数', '双塔模型', 'Cross-Encoder', '负样本构造', 'Hard Negative', '向量量化', 'ANN 索引', 'Reranker'],
    'LLM 基础': ['Tokenizer', '自回归生成', '位置编码', 'KV Cache', '长上下文', '指令微调', '参数高效微调', '量化', '推理优化'],
    '工程基础': ['Python', 'PyTorch', 'CUDA', 'Linux', 'Git', 'Docker', 'ONNX', 'TensorRT', 'Triton Inference Server', 'Redis', 'Kafka', 'Kubernetes'],
    '数据与评估': ['数据清洗', '数据标注', '类别不平衡', '长尾分布', '数据泄漏', '离线评估', '消融实验', 'A-B 测试', '模型监控']
}

tasks = {
    '计算机视觉': ['图像分类', '目标检测', '语义分割', '实例分割', '目标跟踪', 'OCR', '图像检索', '图像描述', '视频理解', '图像生成与编辑'],
    '自然语言处理': ['文本分类', '序列标注', '命名实体识别', '关系抽取', '文本匹配', '文本检索', '机器翻译', '文本摘要', '问答系统', '信息抽取', '文本生成'],
    '多模态': ['图文对齐', '图文检索', '视觉问答', '图像描述', '视觉定位', '文档理解', '多模态分类', '多模态信息抽取', '多模态生成', '多模态大模型', '多模态 RAG', '多模态 Agent'],
    '搜索与检索': ['Sparse Retrieval', 'Dense Retrieval', 'Hybrid Search', 'Query Rewrite', 'Query Expansion', '多路召回', '粗排', '精排', '重排', '搜索评估'],
    'RAG': ['文档切分', '父子块检索', '元数据过滤', '混合检索', 'Rerank', '上下文构建', '引用与溯源', '拒答', '幻觉控制', 'RAG 评估'],
    '生成与智能体': ['结构化生成', '长文本生成', '可溯源生成', 'Function Calling', 'Workflow', 'Planning', 'Memory', 'Tool Calling', 'MCP', 'Multi-Agent']
}

projects = {
    '视频概要生成': ['项目总览', '视频解析与抽帧', 'ASR 与字幕处理', '镜头切分与关键帧', 'VLM 视觉理解', '长视频分层摘要', '章节与时间戳生成', '视频问答', '评估与成本优化'],
    '知识库与 RAG': ['项目总览', '多源文档接入', '文档解析与结构化', 'Chunk 策略', '混合检索', 'Reranker', '上下文构建', '引用与拒答', 'RAG 评估', '增量更新与权限控制'],
    '多模态检索与问答': ['项目总览', '多模态 Embedding', '页面与区域索引', '双塔召回', '多模态重排', '图表问答', '多页文档问答', '证据定位', '多模态评估'],
    '文档智能': ['项目总览', 'OCR 流水线', '版面分析', '阅读顺序恢复', '表格识别', '公式识别', '章节结构重建', '文档结构化输出', '质量评估与人工校验'],
    '内容生成': ['项目总览', '任务规划', '大纲生成', '多阶段写作', '结构化输出', '可溯源生成', '事实与引用校验', '自动评测', 'Human in the Loop'],
    '教育与知识工程': ['项目总览', '知识体系构建', '知识点抽取', '术语规范化', '知识关系抽取', '知识图谱', '教学内容生成', '学习路径推荐', '教学问答与评估']
}

extra = {
    '系统设计': ['向量检索系统', 'RAG 系统设计', '多模态搜索系统', '文档智能系统', '视频理解系统', '在线模型服务'],
    '面试宝典': ['算法基础面试题', 'Transformer 面试题', '多模态面试题', 'RAG 面试题', '项目表达', '系统设计题']
}

slug_map = {
    '数学基础':'math','机器学习':'machine-learning','深度学习':'deep-learning','网络结构':'architectures','表示与检索基础':'representation-retrieval','LLM 基础':'llm','工程基础':'engineering','数据与评估':'data-evaluation',
    '计算机视觉':'computer-vision','自然语言处理':'nlp','多模态':'multimodal','搜索与检索':'search-retrieval','RAG':'rag','生成与智能体':'generation-agent',
    '视频概要生成':'video-summarization','知识库与 RAG':'knowledge-rag','多模态检索与问答':'multimodal-search-qa','文档智能':'document-intelligence','内容生成':'content-generation','教育与知识工程':'education-knowledge',
    '系统设计':'system-design','面试宝典':'interview'
}

def slugify(text: str) -> str:
    replacements = {
        ' ':'-', '/':'-', '与':'-and-', '、':'-', 'A-B':'ab', 'LSTM-and-GRU':'lstm-gru',
        '多模态-RAG':'multimodal-rag', '多模态-Agent':'multimodal-agent',
    }
    base = text.lower()
    for a,b in replacements.items(): base = base.replace(a,b)
    ascii_alias = {
        '线性代数':'linear-algebra','概率统计':'probability-statistics','微积分':'calculus','最优化':'optimization','信息论':'information-theory',
        '监督学习':'supervised-learning','无监督学习':'unsupervised-learning','半监督学习':'semi-supervised-learning','自监督学习':'self-supervised-learning','迁移学习':'transfer-learning','多任务学习':'multi-task-learning','集成学习':'ensemble-learning','度量学习':'metric-learning','对比学习':'contrastive-learning','表示学习':'representation-learning',
        '神经网络基础':'neural-network','反向传播':'backpropagation','激活函数':'activation','损失函数':'loss','参数初始化':'initialization','归一化':'normalization','正则化':'regularization','优化器':'optimizer','学习率策略':'learning-rate','数据增强':'augmentation','混合精度训练':'mixed-precision','分布式训练':'distributed-training','模型压缩':'model-compression',
        'CNN':'cnn','RNN':'rnn','LSTM 与 GRU':'lstm-gru','Attention':'attention','Transformer':'transformer','Vision Transformer':'vision-transformer','Encoder-Decoder':'encoder-decoder','Mixture of Experts':'moe','状态空间模型':'state-space-model','多模态融合架构':'multimodal-fusion',
        'Embedding':'embedding','相似度函数':'similarity','双塔模型':'dual-encoder','Cross-Encoder':'cross-encoder','负样本构造':'negative-sampling','Hard Negative':'hard-negative','向量量化':'vector-quantization','ANN 索引':'ann','Reranker':'reranker',
        'Tokenizer':'tokenizer','自回归生成':'autoregressive','位置编码':'position-encoding','KV Cache':'kv-cache','长上下文':'long-context','指令微调':'instruction-tuning','参数高效微调':'peft','量化':'quantization','推理优化':'inference-optimization',
        'Python':'python','PyTorch':'pytorch','CUDA':'cuda','Linux':'linux','Git':'git','Docker':'docker','ONNX':'onnx','TensorRT':'tensorrt','Triton Inference Server':'triton-server','Redis':'redis','Kafka':'kafka','Kubernetes':'kubernetes',
        '数据清洗':'data-cleaning','数据标注':'annotation','类别不平衡':'class-imbalance','长尾分布':'long-tail','数据泄漏':'data-leakage','离线评估':'offline-evaluation','消融实验':'ablation','A-B 测试':'ab-testing','模型监控':'model-monitoring',
        '图像分类':'image-classification','目标检测':'object-detection','语义分割':'semantic-segmentation','实例分割':'instance-segmentation','目标跟踪':'tracking','OCR':'ocr','图像检索':'image-retrieval','图像描述':'image-captioning','视频理解':'video-understanding','图像生成与编辑':'image-generation-editing',
        '文本分类':'text-classification','序列标注':'sequence-labeling','命名实体识别':'ner','关系抽取':'relation-extraction','文本匹配':'text-matching','文本检索':'text-retrieval','机器翻译':'machine-translation','文本摘要':'text-summarization','问答系统':'qa','信息抽取':'information-extraction','文本生成':'text-generation',
        '图文对齐':'vision-language-alignment','图文检索':'vision-language-retrieval','视觉问答':'vqa','视觉定位':'grounding','文档理解':'document-understanding','多模态分类':'multimodal-classification','多模态信息抽取':'multimodal-ie','多模态生成':'multimodal-generation','多模态大模型':'multimodal-llm','多模态 RAG':'multimodal-rag','多模态 Agent':'multimodal-agent',
        'Sparse Retrieval':'sparse-retrieval','Dense Retrieval':'dense-retrieval','Hybrid Search':'hybrid-search','Query Rewrite':'query-rewrite','Query Expansion':'query-expansion','多路召回':'multi-recall','粗排':'pre-ranking','精排':'ranking','重排':'reranking','搜索评估':'search-evaluation',
        '文档切分':'chunking','父子块检索':'parent-child-retrieval','元数据过滤':'metadata-filter','混合检索':'hybrid-retrieval','上下文构建':'context-building','引用与溯源':'citation','拒答':'abstention','幻觉控制':'hallucination-control','RAG 评估':'rag-evaluation',
        '结构化生成':'structured-generation','长文本生成':'long-form-generation','可溯源生成':'grounded-generation','Function Calling':'function-calling','Workflow':'workflow','Planning':'planning','Memory':'memory','Tool Calling':'tool-calling','MCP':'mcp','Multi-Agent':'multi-agent',
        '项目总览':'overview','视频解析与抽帧':'video-decoding','ASR 与字幕处理':'asr-subtitle','镜头切分与关键帧':'shot-keyframe','VLM 视觉理解':'vlm-understanding','长视频分层摘要':'hierarchical-summary','章节与时间戳生成':'chapter-timestamp','视频问答':'video-qa','评估与成本优化':'evaluation-cost',
        '多源文档接入':'data-ingestion','文档解析与结构化':'parsing-structure','Chunk 策略':'chunk-strategy','混合检索':'hybrid-retrieval','上下文构建':'context-building','引用与拒答':'citation-abstention','增量更新与权限控制':'incremental-permission',
        '多模态 Embedding':'multimodal-embedding','页面与区域索引':'page-region-index','双塔召回':'dual-encoder-recall','多模态重排':'multimodal-rerank','图表问答':'chart-qa','多页文档问答':'multi-page-qa','证据定位':'evidence-grounding','多模态评估':'multimodal-evaluation',
        'OCR 流水线':'ocr-pipeline','版面分析':'layout-analysis','阅读顺序恢复':'reading-order','表格识别':'table-recognition','公式识别':'formula-recognition','章节结构重建':'section-reconstruction','文档结构化输出':'structured-output','质量评估与人工校验':'quality-human-review',
        '任务规划':'task-planning','大纲生成':'outline-generation','多阶段写作':'multi-stage-writing','结构化输出':'structured-output','事实与引用校验':'fact-citation-check','自动评测':'auto-evaluation','Human in the Loop':'human-in-loop',
        '知识体系构建':'knowledge-taxonomy','知识点抽取':'knowledge-extraction','术语规范化':'term-normalization','知识关系抽取':'relation-extraction','知识图谱':'knowledge-graph','教学内容生成':'educational-generation','学习路径推荐':'learning-path','教学问答与评估':'education-qa-evaluation',
        '向量检索系统':'vector-search-system','RAG 系统设计':'rag-system','多模态搜索系统':'multimodal-search-system','文档智能系统':'document-intelligence-system','视频理解系统':'video-system','在线模型服务':'online-serving',
        '算法基础面试题':'algorithm-foundation','Transformer 面试题':'transformer','多模态面试题':'multimodal','RAG 面试题':'rag','项目表达':'project-storytelling','系统设计题':'system-design'
    }
    return ascii_alias.get(text, base)

def article(title, category, topic, project=False):
    focus = '项目实战' if project else '面试与实战'
    return dedent(f'''\
    ---
    title: {title}
    category: {category}
    topic: {topic}
    difficulty: 待评估
    status: 待完善
    updated: 2026-07
    tags:
      - {topic}
      - {focus}
    ---

    # {title}

    <div class="article-meta">
      <span>状态：待完善</span><span>难度：待评估</span><span>方向：{topic}</span>
    </div>

    ## 一分钟面试回答

    > 待补充：用 100～200 字说明核心概念、价值、主要局限和典型应用。

    ## 问题定义与应用场景

    - 它解决什么问题？
    - 输入和输出是什么？
    - 当前生产环境通常在哪些场景使用？

    ## 当前主流方案

    重点记录当前仍被广泛采用、具备工程价值的方法。已淘汰方案只作为必要基线简要说明。

    ## 核心原理

    - 整体结构
    - 关键模块
    - 关键公式与张量形状
    - 计算复杂度

    ## 优势、局限与适用边界

    | 维度 | 结论 | 实战影响 |
    |---|---|---|
    | 优势 | 待补充 | 待补充 |
    | 局限 | 待补充 | 待补充 |
    | 适用场景 | 待补充 | 待补充 |
    | 不适用场景 | 待补充 | 待补充 |

    ## 数据与训练实践

    - 数据来源与标注
    - 数据清洗和增强
    - 模型与预训练权重选择
    - 损失函数、优化器和学习率
    - 消融实验和基线对比

    ## 常见问题与排查

    记录真实训练、推理或线上使用中的现象、原因、定位步骤和解决方案。

    ## 工程实现与部署

    - 推理链路
    - 延迟、吞吐和显存
    - ONNX / TensorRT / 服务化
    - 监控、降级和成本优化

    ## 高频面试题与追问链

    1. 待补充。
    2. 待补充。
    3. 待补充。

    ## 项目表达

    按“业务背景 → 个人任务 → 方案选择 → 难点与优化 → 指标结果 → 不足与改进”组织。

    ## 参考资料

    优先使用官方文档、原始论文、权威课程和高质量开源实现。
    ''')

def create_section(base_dir, data, category_name, project=False):
    sidebar = []
    for topic, entries in data.items():
        topic_dir = DOCS / base_dir / slug_map[topic]
        topic_dir.mkdir(parents=True, exist_ok=True)
        topic_links = []
        overview = topic_dir / 'index.md'
        overview.write_text(dedent(f'''\
        ---
        title: {topic}
        ---
        # {topic}

        本专题面向算法工程师面试与实战，内容强调当前主流方法、技术选型、训练与部署问题。

        ## 知识地图

        ''') + '\n'.join([f'- [{x}](./{slugify(x)})' for x in entries]) + '\n', encoding='utf-8')
        topic_links.append({'text': '专题概览', 'link': f'/{base_dir}/{slug_map[topic]}/'})
        for entry in entries:
            slug = slugify(entry)
            (topic_dir / f'{slug}.md').write_text(article(entry, category_name, topic, project), encoding='utf-8')
            topic_links.append({'text': entry, 'link': f'/{base_dir}/{slug_map[topic]}/{slug}'})
        sidebar.append({'text': topic, 'collapsed': True, 'items': topic_links})
    return sidebar

foundation_sidebar = create_section('foundation', foundation, '基础知识')
tasks_sidebar = create_section('tasks', tasks, '核心任务')
projects_sidebar = create_section('projects', projects, '项目实战', True)
system_sidebar = create_section('system-design', {'系统设计': extra['系统设计']}, '系统设计', True)
interview_sidebar = create_section('interview', {'面试宝典': extra['面试宝典']}, '面试宝典')

# Landing pages
landing_data = [
    ('foundation','基础知识','理解模型、训练、数据和工程基础。',foundation),
    ('tasks','核心任务','覆盖 CV、NLP、多模态、搜索、RAG 与生成任务。',tasks),
    ('projects','项目实战','使用当前主流方案构建完整系统，强调工程落地和面试表达。',projects),
]
for dirname, title, desc, data in landing_data:
    lines = [f'# {title}', '', desc, '', '## 专题导航', '']
    for topic, entries in data.items():
        lines.append(f'### [{topic}](./{slug_map[topic]}/)')
        lines.append(' · '.join(entries[:6]) + ('……' if len(entries) > 6 else ''))
        lines.append('')
    (DOCS / dirname / 'index.md').write_text('\n'.join(lines), encoding='utf-8')

(DOCS / 'system-design' / 'index.md').write_text('# 系统设计\n\n面向高级算法工程师面试的 AI 系统设计专题。\n', encoding='utf-8')
(DOCS / 'interview' / 'index.md').write_text('# 面试宝典\n\n汇总高频题、追问链、项目表达和系统设计题。\n', encoding='utf-8')

(DOCS / 'index.md').write_text(dedent('''\
---
layout: home

hero:
  name: AI Knowledge Note
  text: AI 算法工程师知识库
  tagline: 覆盖 CV、NLP、多模态、RAG、文档智能与知识工程，强调主流方法、真实问题和工程落地。
  actions:
    - theme: brand
      text: 开始学习
      link: /roadmap
    - theme: alt
      text: 项目实战
      link: /projects/

features:
  - icon: 🧠
    title: 基础知识
    details: 数学、机器学习、深度学习、Transformer、LLM、表示学习和工程基础。
    link: /foundation/
  - icon: 🎯
    title: 核心任务
    details: CV、NLP、多模态、搜索、RAG 和生成任务，围绕当前主流方案组织。
    link: /tasks/
  - icon: 🚀
    title: 项目实战
    details: 视频概要、知识库 RAG、多模态问答、文档智能、内容生成与教育知识工程。
    link: /projects/
---

## 知识库概览

<div class="dashboard-grid">
  <div class="dashboard-card"><strong>120+</strong>规划知识点</div>
  <div class="dashboard-card"><strong>6</strong>重点项目方向</div>
  <div class="dashboard-card"><strong>CV + NLP</strong>多模态主线</div>
  <div class="dashboard-card"><strong>面试 + 实战</strong>统一写作标准</div>
</div>

## 推荐学习路径

<div class="path-flow">
  <span class="path-node">基础理论</span><span class="path-arrow">→</span>
  <span class="path-node">Transformer</span><span class="path-arrow">→</span>
  <span class="path-node">表示学习</span><span class="path-arrow">→</span>
  <span class="path-node">CV / NLP</span><span class="path-arrow">→</span>
  <span class="path-node">多模态</span><span class="path-arrow">→</span>
  <span class="path-node">RAG</span><span class="path-arrow">→</span>
  <span class="path-node">项目实战</span>
</div>

## 内容原则

每篇文章都围绕五个问题展开：**能否讲清原理、能否比较选型、能否完成训练、能否排查问题、能否落地项目并经受面试追问。**
'''), encoding='utf-8')

(DOCS / 'roadmap.md').write_text(dedent('''\
---
title: 学习路线
---
# 学习路线

## 主线

```mermaid
graph LR
    A[数学与机器学习] --> B[深度学习与 Transformer]
    B --> C[Embedding 与表示学习]
    C --> D[CV 与 NLP 基础任务]
    D --> E[多模态任务]
    E --> F[搜索与 RAG]
    F --> G[项目实战]
    G --> H[系统设计与面试复盘]
```

## 第一阶段：基础能力

- 数学、机器学习与深度学习
- Transformer、ViT、Tokenizer 与 LLM 基础
- PyTorch、CUDA、ONNX 与 TensorRT

## 第二阶段：核心任务

- CV：分类、检测、分割、OCR、检索、视频理解
- NLP：分类、抽取、匹配、检索、摘要、问答和生成
- 多模态：图文对齐、检索、问答、文档理解与多模态 RAG

## 第三阶段：项目实战

1. 视频概要生成
2. 知识库与 RAG
3. 多模态检索与问答
4. 文档智能
5. 内容生成
6. 教育与知识工程
'''), encoding='utf-8')

(DOCS / 'about.md').write_text(dedent('''\
# 关于本站

AI Knowledge Note 是一个面向 AI 算法工程师面试与实战的长期知识库。

内容不按算法发展史堆砌，而是优先回答：当前生产环境怎么做、为什么这样选、失败时如何排查、如何评估与部署，以及面试中如何表达。
'''), encoding='utf-8')

# VitePress config
import json
config = f'''import {{ defineConfig }} from 'vitepress'
import {{ withMermaid }} from 'vitepress-plugin-mermaid'
import mathjax3 from 'markdown-it-mathjax3'

export default withMermaid(defineConfig({{
  lang: 'zh-CN',
  title: 'AI Knowledge Note',
  description: '面向 AI 算法工程师面试与实战的知识库',
  base: '/ai-knowledge-note/',
  cleanUrls: true,
  lastUpdated: true,
  sitemap: {{ hostname: 'https://davids929.github.io/ai-knowledge-note/' }},
  markdown: {{
    config(md) {{ md.use(mathjax3) }}
  }},
  themeConfig: {{
    logo: '/logo.svg',
    siteTitle: 'AI Knowledge Note',
    search: {{ provider: 'local' }},
    nav: [
      {{ text: '首页', link: '/' }},
      {{ text: '学习路线', link: '/roadmap' }},
      {{ text: '基础知识', link: '/foundation/' }},
      {{ text: '核心任务', link: '/tasks/' }},
      {{ text: '项目实战', link: '/projects/' }},
      {{ text: '系统设计', link: '/system-design/' }},
      {{ text: '面试宝典', link: '/interview/' }}
    ],
    sidebar: {{
      '/foundation/': {json.dumps(foundation_sidebar, ensure_ascii=False)},
      '/tasks/': {json.dumps(tasks_sidebar, ensure_ascii=False)},
      '/projects/': {json.dumps(projects_sidebar, ensure_ascii=False)},
      '/system-design/': {json.dumps(system_sidebar, ensure_ascii=False)},
      '/interview/': {json.dumps(interview_sidebar, ensure_ascii=False)}
    }},
    socialLinks: [{{ icon: 'github', link: 'https://github.com/Davids929/ai-knowledge-note' }}],
    editLink: {{ pattern: 'https://github.com/Davids929/ai-knowledge-note/edit/main/docs/:path', text: '在 GitHub 上编辑此页' }},
    lastUpdated: {{ text: '最后更新' }},
    docFooter: {{ prev: '上一篇', next: '下一篇' }},
    outline: {{ label: '本页目录', level: [2, 3] }},
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '目录',
    darkModeSwitchLabel: '主题',
    footer: {{ message: '面向面试与实战持续更新', copyright: 'Copyright © 2026 Davids929' }}
  }}
}}))
'''
(DOCS / '.vitepress' / 'config.ts').write_text(config, encoding='utf-8')

# Logo
(DOCS / 'public' / 'logo.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#2563eb"/><stop offset="1" stop-color="#7c3aed"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#g)"/><path d="M17 43 27 18h10l10 25h-8l-2-6H27l-2 6h-8Zm12-12h6l-3-9-3 9Z" fill="white"/></svg>''', encoding='utf-8')

print('Generated content')
