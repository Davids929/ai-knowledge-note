<script setup lang="ts">
import { withBase } from 'vitepress'

const stages = [
  { number: '01', title: '基础能力', subtitle: '建立共同语言', description: '先掌握数学、Python、机器学习与深度学习基础，为后续模型和系统学习建立可推导的底层认知。', link: '/foundation/', items: ['线性代数与概率统计', '机器学习基本范式', '神经网络与反向传播', 'PyTorch 与工程基础'] },
  { number: '02', title: '模型与表示', subtitle: '理解能力来源', description: '沿着网络结构、注意力与表示学习，理解现代模型如何训练、表达和迁移知识。', link: '/models/', items: ['CNN、ViT 与 Transformer', 'Embedding 与相似度', '预训练与指令微调', '长上下文与推理优化'] },
  { number: '03', title: '任务与方法', subtitle: '形成任务视角', description: '学习视觉、语言、多模态和检索任务的输入输出、评价指标、主流方案与工程取舍。', link: '/tasks/', items: ['CV 与 NLP 基础任务', '多模态理解与生成', '搜索与排序', 'RAG 与智能体'] },
  { number: '04', title: '项目实践', subtitle: '完成闭环', description: '通过端到端项目练习需求拆解、数据建设、方案选型、离线评测与上线迭代。', link: '/projects/', items: ['搜索与知识系统', '文档智能', '内容理解与生成', '行业智能'] }
]
</script>

<template>
  <main class="reading-roadmap">
    <header class="reading-roadmap__header">
      <p>READING GUIDE</p>
      <h1>学习路线</h1>
      <p>这不是一张必须逐项通关的清单，而是一份阅读指南。建议先建立基础，再围绕真实任务与项目反复回看相关章节。</p>
    </header>

    <nav class="reading-roadmap__index" aria-label="阶段索引">
      <a v-for="stage in stages" :key="stage.number" :href="`#stage-${stage.number}`"><span>{{ stage.number }}</span>{{ stage.title }}</a>
    </nav>

    <ol class="reading-chapters">
      <li v-for="stage in stages" :id="`stage-${stage.number}`" :key="stage.number">
        <div class="reading-chapter__number">{{ stage.number }}</div>
        <div class="reading-chapter__intro">
          <p>{{ stage.subtitle }}</p>
          <h2>{{ stage.title }}</h2>
          <p>{{ stage.description }}</p>
          <a :href="withBase(stage.link)">进入本阶段 →</a>
        </div>
        <ol class="reading-chapter__items">
          <li v-for="(item, index) in stage.items" :key="item"><span>{{ stage.number }}.{{ index + 1 }}</span>{{ item }}</li>
        </ol>
      </li>
    </ol>

    <footer class="reading-roadmap__footer">
      <strong>推荐节奏</strong>
      <p>基础阅读约占 30%，模型、任务与项目实践约占 70%。遇到具体问题时，沿相关知识链接按需回看。</p>
      <a :href="withBase('/foundation/')">从第一部分开始 →</a>
    </footer>
  </main>
</template>
