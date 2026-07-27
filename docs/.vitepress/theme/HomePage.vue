<script setup lang="ts">
import { withBase } from 'vitepress'

const parts = [
  {
    number: '第一部分',
    title: '基础理论',
    description: '建立理解模型、训练、数据与评估所需的底层能力。',
    link: '/foundation/',
    chapters: ['数学基础', '机器学习', '深度学习', '工程基础']
  },
  {
    number: '第二部分',
    title: '模型与表示',
    description: '从经典网络结构走向 Transformer、LLM 与向量表示。',
    link: '/models/',
    chapters: ['基础架构', '表示与检索模型', '语言模型', '模型选型']
  },
  {
    number: '第三部分',
    title: '任务与方法',
    description: '围绕视觉、语言、多模态、搜索与生成建立任务视角，并在任务内讨论工程取舍。',
    link: '/tasks/',
    chapters: ['计算机视觉', '自然语言处理', '多模态', 'RAG 与智能体']
  },
  {
    number: '第四部分',
    title: '项目实战',
    description: '把模型能力组织成可评估、可迭代、可上线的完整系统。',
    link: '/projects/',
    chapters: ['知识库与 RAG', '文档智能', '多模态问答', '内容生成']
  },
]
</script>

<template>
  <main class="book-home">
    <section class="book-landing">
      <div class="book-cover" aria-label="AI Knowledge Note 封面">
        <p class="book-cover__edition">ONLINE BOOK · 2026</p>
        <h1>AI<br>Knowledge<br>Note</h1>
        <img :src="withBase('/illustrations/ai-knowledge-brain.png')" alt="脑部与数学图形科学插画">
        <p class="book-cover__subtitle">算法工程师的系统化知识与实践</p>
      </div>

      <div class="book-intro">
        <p class="book-intro__eyebrow">开放、可运行、面向工程实践的 AI 教材</p>
        <h2>AI 算法工程师知识库</h2>
        <p class="book-intro__lead">把原理、代码、实验和工程判断放在同一条学习路径里。</p>
        <p class="book-intro__body">内容覆盖数学基础、模型表示、多模态、RAG 与项目实战。每篇文章都优先回答：为什么这样做、如何实现、失败时怎样排查，以及如何把方法落到真实系统。</p>
        <div class="book-intro__actions">
          <a class="book-button book-button--primary" :href="withBase('/roadmap')">开始阅读</a>
          <a class="book-button" :href="withBase('/foundation/')">浏览目录</a>
        </div>
        <dl class="book-facts">
          <div><dt>120+</dt><dd>知识主题</dd></div>
          <div><dt>6</dt><dd>项目方向</dd></div>
          <div><dt>持续更新</dt><dd>开放知识库</dd></div>
        </dl>
      </div>
    </section>

    <section class="book-toc" aria-labelledby="book-toc-title">
      <header>
        <p>TABLE OF CONTENTS</p>
        <h2 id="book-toc-title">全书目录</h2>
        <a :href="withBase('/roadmap')">查看推荐学习路线 →</a>
      </header>

      <ol>
        <li v-for="part in parts" :key="part.number">
          <a :href="withBase(part.link)">
            <span class="book-part__number">{{ part.number }}</span>
            <span class="book-part__main"><strong>{{ part.title }}</strong><small>{{ part.description }}</small></span>
            <span class="book-part__chapters">{{ part.chapters.join(' · ') }}</span>
            <span class="book-part__arrow" aria-hidden="true">→</span>
          </a>
        </li>
      </ol>
    </section>

    <section class="book-method">
      <div><span>01</span><h2>原理与公式</h2><p>从问题出发推导关键公式，解释方法成立的条件与边界。</p></div>
      <div><span>02</span><h2>代码与实验</h2><p>用可执行思路连接理论和实现，保留训练与评估细节。</p></div>
      <div><span>03</span><h2>系统与实践</h2><p>讨论数据、性能、成本、部署与故障排查中的真实取舍。</p></div>
    </section>
  </main>
</template>
