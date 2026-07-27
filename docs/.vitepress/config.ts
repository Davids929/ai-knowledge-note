import { defineConfig } from 'vitepress'
import { withMermaid } from 'vitepress-plugin-mermaid'
import mathjax3 from 'markdown-it-mathjax3'
import sidebar from './sidebar'

export default withMermaid(defineConfig({
  lang: 'zh-CN',
  title: 'AI 算法工程师知识库',
  description: '覆盖理论、模型、任务与项目实践的 AI 算法知识库',
  appearance: false,
  base: '/ai-knowledge-note/',
  cleanUrls: true,
  lastUpdated: true,
  sitemap: { hostname: 'https://davids929.github.io/ai-knowledge-note/' },
  markdown: { config(md) { md.use(mathjax3) } },
  themeConfig: {
    logo: '/logo.svg',
    siteTitle: 'AI 算法工程师知识库',
    search: { provider: 'local' },
    nav: [
      { text: '学习路线', link: '/roadmap' },
      { text: '基础理论', link: '/foundation/' },
      { text: '模型与表示', link: '/models/' },
      { text: '任务与方法', link: '/tasks/' },
      { text: '项目实战', link: '/projects/' }
    ],
    sidebar,
    socialLinks: [{ icon: 'github', link: 'https://github.com/Davids929/ai-knowledge-note' }],
    editLink: { pattern: 'https://github.com/Davids929/ai-knowledge-note/edit/main/docs/:path', text: '在 GitHub 上编辑此页' },
    lastUpdated: { text: '最后更新' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    outline: { label: '本页目录', level: [2, 3] },
    returnToTopLabel: '返回顶部',
    sidebarMenuLabel: '目录',
    darkModeSwitchLabel: '主题',
    footer: { message: '面向理论与实战持续更新', copyright: 'Copyright © 2026 Davids929' }
  }
}))
