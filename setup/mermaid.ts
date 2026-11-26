import { defineMermaidSetup } from '@slidev/types'

export default defineMermaidSetup(() => {
  return {
    theme: 'base',
    themeVariables: {
      fontFamily: 'Inter, sans-serif',
      fontSize: '12px',
      primaryColor: '#e0f2fe',
      primaryTextColor: '#0f2942',
      primaryBorderColor: '#0284c7',
      lineColor: '#475569',
      secondaryColor: '#ccfbf1',
      secondaryBorderColor: '#0d9488',
      tertiaryColor: '#fef3c7',
      tertiaryBorderColor: '#d97706',
      clusterBkg: '#f1f5f9',
      clusterBorder: '#94a3b8',
    },
    flowchart: {
      curve: 'basis',
      padding: 10,
      nodeSpacing: 26,
      rankSpacing: 34,
      htmlLabels: true,
    },
  }
})
