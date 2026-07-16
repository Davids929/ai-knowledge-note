<script setup lang="ts">
import { withBase } from 'vitepress'
</script>

<template>
  <div class="knowledge-home">
    <div class="home-intro">
      <div class="home-intro__copy">
        <h1>AI 算法工程师知识库</h1>
        <span class="home-rule" aria-hidden="true" />
        <p class="home-summary">
          面向算法工程师的系统化知识与实战指南，覆盖机器学习、深度学习、大模型与工程落地，帮助你建立扎实的理论基础与工程能力。
        </p>
        <div class="home-actions">
          <a class="home-button home-button--primary" :href="withBase('/roadmap')">开始学习&nbsp;&nbsp;→</a>
        </div>
      </div>
      <div class="home-intro__art">
        <img :src="withBase('/illustrations/ai-knowledge-brain.png')" alt="融合数学与神经网络元素的脑部科学插画">
      </div>
    </div>

    <div class="home-map" aria-label="知识库概览">
      <div class="topic-index" aria-label="主题索引">
        <div>
          <h2>主题索引</h2>
          <a :href="withBase('/foundation/')">机器学习基础 <span>→</span></a>
          <a :href="withBase('/foundation/deep-learning/')">深度学习 <span>→</span></a>
          <a :href="withBase('/foundation/llm/')">大模型与预训练 <span>→</span></a>
          <a :href="withBase('/foundation/engineering/')">工程与部署 <span>→</span></a>
          <a :href="withBase('/foundation/data-evaluation/')">数据与评估 <span>→</span></a>
        </div>
        <a class="topic-index__all" :href="withBase('/foundation/')">浏览全部主题 <span>→</span></a>
      </div>

      <div class="home-path" aria-label="推荐学习路径">
        <div class="path-heading">
          <h2>学习路径</h2>
          <a :href="withBase('/roadmap')">查看完整路线 <span>→</span></a>
        </div>
        <ol class="learning-steps">
          <li><i class="step-marker" aria-hidden="true" /><span>01</span><h3>基础准备</h3><p>掌握线性代数、概率统计与 Python 基础。</p></li>
          <li><i class="step-marker" aria-hidden="true" /><span>02</span><h3>机器学习基础</h3><p>理解经典算法与模型选择背后的逻辑。</p></li>
          <li><i class="step-marker" aria-hidden="true" /><span>03</span><h3>深度学习核心</h3><p>系统学习神经网络、反向传播与优化体系。</p></li>
          <li><i class="step-marker" aria-hidden="true" /><span>04</span><h3>大模型与预训练</h3><p>探索 Transformer 架构与预训练能力来源。</p></li>
          <li><i class="step-marker" aria-hidden="true" /><span>05</span><h3>工程实践</h3><p>学习训练、调优、部署与工程化方法。</p></li>
          <li><i class="step-marker" aria-hidden="true" /><span>06</span><h3>前沿探索</h3><p>阅读论文，跟踪领域动态，持续拓展边界。</p></li>
        </ol>
      </div>
    </div>

    <div class="home-principles">
      <blockquote>理论是地图，实践是旅程，工程是桥梁，<br>而好奇心是驱动我们不断前行的引擎。</blockquote>
      <div class="principles-aside">
        <img :src="withBase('/illustrations/academic-books.png')" alt="一摞学术书籍的科学插画">
        <div><h2>近期更新</h2><p>知识体系持续整理与更新中。</p></div>
      </div>
    </div>
  </div>
</template>
