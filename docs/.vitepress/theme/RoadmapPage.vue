<script setup lang="ts">
import { withBase } from 'vitepress'

const stages = [
  ['01', '基础能力', '数学、机器学习与深度学习', '建立能推导、能验证的理论基础。', '/foundation/'],
  ['02', '模型方法', 'Transformer、LLM 与表示学习', '理解主流架构与训练范式。', '/foundation/llm/'],
  ['03', '核心任务', 'CV、NLP 与多模态', '掌握不同问题的建模与评估。', '/tasks/'],
  ['04', '检索与生成', 'Embedding、RAG 与智能体', '构建可靠、可控的智能应用。', '/tasks/rag/'],
  ['05', '工程实践', '训练、部署与系统设计', '让模型能力稳定地服务真实业务。', '/projects/'],
  ['06', '复盘进阶', '项目表达与面试准备', '通过项目复盘形成自己的方法论。', '/interview/']
]
</script>

<template>
  <div class="roadmap-page">
    <header class="roadmap-hero">
      <p>LEARNING PATH</p>
      <h1>从基础，到落地。</h1>
      <span aria-hidden="true" />
      <div>
        <p>这条路线以“理解原理、完成实践、建立系统能力”为主线，帮助你从零散知识走向可复用的工程判断。</p>
        <a :href="withBase('/foundation/')">从基础能力开始&nbsp;&nbsp;→</a>
      </div>
    </header>

    <section class="roadmap-track" aria-label="学习阶段">
      <ol>
        <li v-for="([number, title, _, __, link]) in stages" :key="number">
          <a :href="withBase(link)"><span>{{ number }}</span><strong>{{ title }}</strong></a>
        </li>
      </ol>
    </section>

    <section class="roadmap-stages" aria-label="阶段说明">
      <article v-for="([number, title, topics, description, link]) in stages" :key="number">
        <p>{{ number }}</p>
        <h2>{{ title }}</h2>
        <h3>{{ topics }}</h3>
        <p>{{ description }}</p>
        <a :href="withBase(link)">进入该阶段 <span>→</span></a>
      </article>
    </section>

    <footer class="roadmap-note">
      <p>学习不是线性的通关，而是在真实问题里反复回到基础、补齐短板、建立判断。</p>
      <a :href="withBase('/projects/')">查看项目实战&nbsp;&nbsp;→</a>
    </footer>
  </div>
</template>
